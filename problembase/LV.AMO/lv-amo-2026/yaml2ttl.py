"""Pārveido priekšzināšanu YAML failu par RDF (Turtle) un izpilda pārbaudes vaicājumus.

Lietošana: python3 yaml2ttl.py ievade.yaml izvade.ttl
"""
import sys
import yaml
from rdflib import Graph, Namespace, Literal, RDF, RDFS, URIRef
from rdflib.namespace import SKOS, XSD, DCTERMS

# Nosaukumtelpas ir pagaidu - saskaņot ar eliozo datu modeli.
ELIOZO = Namespace("http://www.dudajevagatve.lv/eliozo#")
OLP = Namespace("http://www.dudajevagatve.lv/eliozo/prereq#")
KN = Namespace("http://www.dudajevagatve.lv/eliozo/knowledge/")

ROLES = {
    "tiesas_skolas": (OLP.DirectSchool, "Tieši izmantota skolas zināšana"),
    "netiesas_skolas": (OLP.IndirectSchool, "Netieši izmantota skolas zināšana"),
    "olimpiazu": (OLP.OlympiadSpecific, "Olimpiādēm specifiska zināšana"),
}
KINDS = {
    "psk": OLP.CurriculumOutcome, "vsk1": OLP.CurriculumOutcome,
    "std": OLP.StandardCode, "topic": OLP.OlympiadTopic, "method": OLP.Method,
    "concept": OLP.Concept, "model": OLP.Model, "jauns": OLP.CandidateTopic,
}


def kn_iri(ref):
    return KN[ref.replace("/", "_")]


def main(src, dst):
    data = yaml.safe_load(open(src, encoding="utf-8"))
    progs = data["programmas"]
    voc = data["vardnica"]
    g = Graph()
    for p, ns in (("eliozo", ELIOZO), ("olp", OLP), ("kn", KN), ("skos", SKOS), ("dct", DCTERMS)):
        g.bind(p, ns)

    for iri, label in ROLES.values():
        g.add((iri, RDF.type, OLP.Role))
        g.add((iri, SKOS.prefLabel, Literal(label, lang="lv")))

    for sid, text in voc["prasmes"].items():
        g.add((OLP[sid], RDF.type, OLP.Skill))
        g.add((OLP[sid], SKOS.prefLabel, Literal(text, lang="lv")))

    known = set()
    for ref, info in voc["skolas"].items():
        kind, local = ref.split("/", 1)
        k = kn_iri(ref)
        known.add(ref)
        whole_topic = kind in progs and "." not in local
        g.add((k, RDF.type, OLP.CurriculumTopic if whole_topic else KINDS[kind]))
        g.add((k, SKOS.definition, Literal(info["teksts"], lang="lv")))
        if kind in progs:
            g.add((k, DCTERMS.identifier, Literal(f"{progs[kind]}#{local}")))
            g.add((k, DCTERMS.source, Literal("prog-validate")))
        else:
            g.add((k, DCTERMS.identifier, Literal(local + ".")))
        if "temats" in info:
            g.add((k, OLP.topicLabel, Literal(info["temats"], lang="lv")))
        if info.get("klase") is not None:
            g.add((k, OLP.grade, Literal(info["klase"], datatype=XSD.integer)))
        if "klasu_grupa" in info:
            g.add((k, OLP.gradeBand, Literal(info["klasu_grupa"])))
    for ref, label in voc["olimpiazu"].items():
        kind, local = ref.split("/", 1)
        k = kn_iri(ref)
        known.add(ref)
        g.add((k, RDF.type, KINDS[kind]))
        g.add((k, SKOS.prefLabel, Literal(label, lang="lv")))
        g.add((k, DCTERMS.identifier, Literal(local)))

    for u in data["uzdevumi"]:
        prob = ELIOZO[u["id"]]
        g.add((prob, RDF.type, ELIOZO.Problem))
        g.add((prob, RDFS.label, Literal(u["nosaukums"], lang="lv")))
        if u.get("klase") is not None:
            g.add((prob, OLP.problemGrade, Literal(u["klase"], datatype=XSD.integer)))
        for other in u.get("sk_ari", []):
            g.add((prob, RDFS.seeAlso, ELIOZO[other]))
        if "lidziba" in u:
            g.add((prob, OLP.similarityNote, Literal(u["lidziba"], lang="lv")))
        steps = {}
        for n, (sid, text) in enumerate(u["soli"].items(), 1):
            s = URIRef(f"{prob}/{sid}")
            steps[sid] = s
            g.add((prob, OLP.hasStep, s))
            g.add((s, RDF.type, OLP.SolutionStep))
            g.add((s, OLP.stepOrder, Literal(n, datatype=XSD.integer)))
            g.add((s, RDFS.comment, Literal(text, lang="lv")))
        n = 0
        for group, items in u["prieksszinasanas"].items():
            role = ROLES[group][0]
            for it in items:
                n += 1
                assert it["zina"] in known, f"{u['id']}: nav vārdnīcā {it['zina']}"
                assert it["prasme"] in voc["prasmes"], f"{u['id']}: nezināma prasme {it['prasme']}"
                pr = URIRef(f"{prob}/P{n}")
                g.add((prob, OLP.hasPrerequisite, pr))
                g.add((pr, RDF.type, OLP.Prerequisite))
                g.add((pr, OLP.knowledge, kn_iri(it["zina"])))
                g.add((pr, OLP.role, role))
                g.add((pr, OLP.supportsSkill, OLP[it["prasme"]]))
                g.add((pr, OLP.rationale, Literal(it["kapec"], lang="lv")))
                for sid in it["soli"]:
                    g.add((pr, OLP.usedInStep, steps[sid]))
    g.serialize(dst, format="turtle")
    print(f"{len(data['uzdevumi'])} uzdevumi, {len(g)} trijnieki -> {dst}")

    base = ELIOZO["LOCAL.WGH.001"]
    q1 = """
    SELECT ?other (COUNT(DISTINCT ?sk) AS ?kopigas) (GROUP_CONCAT(DISTINCT STRAFTER(STR(?sk), "#"); separator=", ") AS ?prasmes)
    WHERE { ?base olp:hasPrerequisite/olp:supportsSkill ?sk .
            ?other olp:hasPrerequisite/olp:supportsSkill ?sk . FILTER(?other != ?base) }
    GROUP BY ?other ORDER BY DESC(?kopigas)"""
    print("\nQ1: kopīgās prasmes ar bāzes uzdevumu")
    for r in g.query(q1, initBindings={"base": base}, initNs={"olp": OLP}):
        print(f"  {r.other.split('#')[1]}: {r.kopigas} ({r.prasmes})")

    q2 = """
    SELECT ?p (MAX(?gr) AS ?klase) WHERE {
      ?p olp:hasPrerequisite ?pr . ?pr olp:role olp:DirectSchool ; olp:knowledge/olp:grade ?gr }
    GROUP BY ?p ORDER BY ?p"""
    print("\nQ2: klase, kurā programmā apgūta pēdējā tiešā skolas zināšana")
    for r in g.query(q2, initNs={"olp": OLP}):
        print(f"  {r.p.split('#')[1]}: {r.klase}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
