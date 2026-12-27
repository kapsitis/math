# <lo-sample/> EE.PK.2023TEST.7.1

Aprēķini: $1248 \cdot 12 : 48 =$ 

<small>

* answer:312
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā $12 : 48 = \frac{1}{4}$, tad $1248 \cdot 12 : 48 = \frac{1248}{4} = 312$.


# <lo-sample/> EE.PK.2023TEST.7.2

Atrodi mazāko naturālo skaitli $a$, kura ciparu summa ir 20 un kuram skaitlis $a + 7$ dalās ar skaitli 5.

<small>

* answer:398
* questionType:QTY_FindOptimal
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

*1. atrisinājums.* Skaitlis dalās ar skaitli 5 tieši tad, ja tā pēdējais cipars ir vai nu 0, vai 5. Tātad skaitlis $a$ beidzas vai nu ar ciparu 3, vai ar ciparu 8. Ja pēdējais cipars ir 3, pārējo ciparu summa ir 17, un mazākais šāds skaitlis ir 893. Ja pēdējais cipars ir 8, pārējo ciparu summa ir 12, un mazākais šāds skaitlis būtu 398. Tā kā tas ir mazāks par iepriekš atrasto skaitli, tad 398 arī ir meklējamais.

*2. atrisinājums.* No naturālajiem skaitļiem, kas mazāki par 300, skaitlim 299 ir lielākā ciparu summa, un tā ir 20. Taču skaitlis $299 + 7$ nedalās ar skaitli 5. No skaitļiem no 300 līdz 399 ciparu summa 20 ir skaitļiem 389 un 398, taču skaitlis $389 + 7$ nedalās ar skaitli 5. Bet skaitlis $398 + 7$ dalās ar skaitli 5, tāpēc meklējamais skaitlis ir 398.


# <lo-sample/> EE.PK.2023TEST.7.3

Atrodi skaitli $a + 2b - 3c$, ja skaitlis $a$ ir par 2 mazāks nekā skaitlis $b$ un par 3 mazāks nekā skaitlis $c$.

<small>

* answer:-5
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Pēc nosacījumiem $b = a + 2$ un $c = a + 3$. Tātad

$$
a + 2b - 3c = a + 2(a + 2) - 3(a + 3) = a + 2a + 4 - 3a - 9 = 4 - 9 = -5.
$$


# <lo-sample/> EE.PK.2023TEST.7.4

Rindā ir trīs grozi, kuros kopā ir 50 āboli. Divos kreisajos grozos kopā ir 40 āboli un divos labajos kopā 30 āboli. Cik ābolu kopā ir abos malējos grozos?

<small>

* answer:30
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Pieņemsim, ka abos malējos grozos kopā ir $x$ āboli. Tad $40 + 30 + x = 2 \cdot 50 = 100$ (katra groza āboli ir ieskaitīti divreiz). Tātad $x = 30$.


# <lo-sample/> EE.PK.2023TEST.7.5

Atrodi naturālu skaitli, kura kvadrāts ir simt reizes lielāks par miljonu.

<small>

* answer:10000
* questionType:QTY_FindAll
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Simts ir $10^2$, miljons ir $10^6$. Tātad meklējamā skaitļa kvadrāts ir $10^2 \cdot 10^6$ jeb $10^8$. Pats skaitlis ir $10^4$ jeb 10000.


# <lo-sample/> EE.PK.2023TEST.7.6

Četrstūra $ABCD$ malu $AD$, $DC$ un $CB$ garumi ir vienādi, un leņķu $ADC$ un $DCB$ lielumi ir attiecīgi $100^\circ$ un $110^\circ$. Atrodi šaurā leņķa starp četrstūra $ABCD$ diagonālēm lielumu.

![](EE.PK.2023TEST.7.6.png)

<small>

* answer:75
* answerUnit:°
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

![](EE.PK.2023TEST.7.6A.png)

1. zīmējums

Tā kā $|AD| = |DC|$, tad $\angle DAC = \angle DCA = \frac{180^\circ - \angle ADC}{2} = 40^\circ$. Tā kā $|DC| = |CB|$, tad $\angle CDB = \angle CBD = \frac{180^\circ - \angle DCB}{2} = 35^\circ$.

Pieņemsim, ka četrstūra $ABCD$ diagonāļu krustpunkts ir $P$ (1. zīmējums). No iepriekšējā $\angle DCP = 40^\circ$ un $\angle CDP = 35^\circ$, tāpēc $\angle DPA = 40^\circ + 35^\circ = 75^\circ$. Tā kā $75^\circ < 90^\circ$, tad $\angle DPA$ arī ir šaurais leņķis starp četrstūra $ABCD$ diagonālēm.


# <lo-sample/> EE.PK.2023TEST.7.7

Punktu $E$ uz taisnstūra $ABCD$ malas $BC$ izvēlas tā, ka četrstūra $ABED$ laukums ir 7 reizes lielāks nekā trijstūra $ECD$ laukums. Cik reizes nogriežņa $BE$ garums ir lielāks par nogriežņa $EC$ garumu?

![](EE.PK.2023TEST.7.7.png)

<small>

* answer:3
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Pieņemsim, ka $F$ ir tāds punkts uz malas $AD$, ka $EF \parallel CD$ (2. zīmējums). Tad arī $EFDC$ ir taisnstūris. Tātad $|EC| = |FD|$ un $|EF| = |CD|$, tāpēc trijstūriem $EFD$ un $ECD$ ir vienādi laukumi. Ievērosim, ka trijstūru $EFD$ un $ECD$ laukumu summa ir vienāda ar taisnstūra $EFDC$ laukumu.

Apzīmēsim figūras $K$ laukumu ar $S_K$. Saskaņā ar pieņēmumu $S_{ABED} = 7 \cdot S_{ECD}$, no kā izriet

$$
\begin{aligned}
S_{ABEF} &= S_{ABED} - S_{EFD} = 7 \cdot S_{ECD} - S_{ECD} = 6 \cdot S_{ECD} = 3 \cdot 2 \cdot S_{ECD} \\
&= 3 \cdot (S_{ECD} + S_{EFD}) = 3 \cdot S_{EFDC}.
\end{aligned}
$$

Tā kā $ABEF$ un $EFDC$ ir taisnstūri, kuru augstumi ir vienādi, to laukumi attiecas kā pamatu garumi jeb $BE$ un $EC$. Tātad no iepriekšējā $|BE| = 3 \cdot |EC|$.

![](EE.PK.2023TEST.7.7A.png)

2. zīmējums


# <lo-sample/> EE.PK.2023TEST.7.8

Cik ir dažādu iespēju skaitlī 2023 aizstāt vienu ciparu ar kādu citu ciparu tā, lai iegūtais skaitlis dalītos ar skaitli 3?

<small>

* answer:12
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Skaitlis dalās ar 3 tieši tad, ja tā ciparu summa dalās ar 3. Skaitļa 2023 ciparu summa ir 7. Mainot vienu skaitļa ciparu, ciparu summa mainās par tikpat tajā pašā virzienā. Lai 7 vietā iegūtu ar 3 dalāmu skaitli, tas jāsamazina par 1, 4 vai 7 vai jāpalielina par 2 vai 5 vai 8 utt. Ņemot vērā esošos ciparus, iespējas ir šādas:

* tūkstošu ciparu samazināt par 1 vai palielināt par 2 vai 5;
* simtu ciparu palielināt par 2, 5 vai 8;
* desmitu ciparu samazināt par 1 vai palielināt par 2 vai 5;
* vienu ciparu samazināt par 1 vai palielināt par 2 vai 5.

Kopā ir 12 iespējas.


# <lo-sample/> EE.PK.2023TEST.7.9

Ir divu garumu sērkociņi: īsi un gari. No sešiem īsiem un trim gariem sērkociņiem izveido zīmējumā redzamo paralelogramu. Atrodi paralelograma perimetru, ja garā sērkociņa garums ir 7 cm.

![](EE.PK.2023TEST.7.9.png)

<small>

* answer:31.5
* answerUnit:cm
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

No augšējās un apakšējās malas redzam, ka garā sērkociņa garums ir vienāds ar 4 īso sērkociņu garumu. Tātad paralelograma perimetrs ir vienāds ar $6 \cdot 1 + 3 \cdot 4$ jeb 18 īso sērkociņu garumu. Tā kā garā sērkociņa garums ir 7 cm, īsā sērkociņa garums ir $\frac{7}{4}$ cm. Kopumā paralelograma perimetrs ir $18 \cdot \frac{7}{4}$ cm jeb $\frac{63}{2}$ cm jeb 31,5 cm.


# <lo-sample/> EE.PK.2023TEST.7.10

Zīmējumā dots no pilnīgi pelēkiem un baltiem kubiņiem izveidotas figūras skats no augšas.

![](EE.PK.2023TEST.7.10.png)

Vienu kubiņu no figūras var noņemt, ja vismaz 3 tā skaldnes ir redzamas. Visu kubiņu apakšējās skaldnes atrodas vienā un tajā pašā plaknē un nav redzamas. Kāds ir mazākais balto kubiņu skaits, kas jānoņem, lai varētu noņemt visus pelēkos kubiņus?

<small>

* answer:2
* questionType:QTY_FindOptimal
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Stūros esošos melnos kubiņus var noņemt uzreiz. Ja pēc tam noņem attēla apakšējās rindas kreiso un augšējās rindas labo balto kubiņu (3. zīmējumā atzīmēti ar punktu), tad var noņemt arī visus pārējos melnos kubiņus. Tātad pietiek noņemt 2 baltos kubiņus.

Parādīsim, ka ar viena baltā kubiņa noņemšanu nepietiek. Stūra baltā kubiņa noņemšana atbrīvotu tikai vienu no četriem melnajiem kubiņiem, ko sākumstāvoklī noņemt nevar, un otrajā kolonnā no kreisās vai labās puses esošā baltā kubiņa noņemšana atbrīvotu divus šādus melnos kubiņus. Jebkurā gadījumā vismaz divi melnie kubiņi paliktu nenoņemti.

![](EE.PK.2023TEST.7.10A.png)

3. zīmējums


# <lo-sample/> EE.PK.2023TEST.8.1

Uzraksti kā nesaīsināmu daļu: $\dfrac{7\cdot 88+8\cdot 77}{77\cdot 88}=$

<small>

* answer:2/11
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

$\dfrac{7\cdot 88+8\cdot 77}{77\cdot 88}=\dfrac{7\cdot 8\cdot 11+8\cdot 7\cdot 11}{7\cdot 11\cdot 8\cdot 11}=\dfrac{7\cdot 8\cdot 11\cdot 2}{7\cdot 8\cdot 11\cdot 11}=\dfrac{2}{11}$.


# <lo-sample/> EE.PK.2023TEST.8.2

Atrodi naturālu skaitli, kas mazāks par 80, ar kuru skaitlis 80 dalās, bet skaitlis 120 nedalās.

<small>

* answer:16
* questionType:QTY_FindAll
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Doto skaitļu sadalījumi pirmreizinātājos ir $80=2^4\cdot 5$ un $120=2^3\cdot 3\cdot 5$. Lai skaitļa 80 dalītājs nebūtu skaitļa 120 dalītājs, tam jāsatur reizinātājs $2^4$. Šādi skaitļa 80 dalītāji ir $2^4$ un $2^4\cdot 5$, taču $2^4\cdot 5=80$. Tātad vienīgais uzdevuma nosacījumus apmierinošais skaitlis ir $2^4$ jeb 16.


# <lo-sample/> EE.PK.2023TEST.8.3

Atrodi skaitli $x$, ja skaitļi $a$ un $b$ ir dažādi un ir spēkā $ax-8b=bx-8a$.

<small>

* answer:-8
* questionType:QTY_FindAll
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Dotā vienādība ir ekvivalenta vienādībai $(a-b)(8+x)=0$. Tā kā $a\ne b$, tad $a-b\ne 0$. Tātad $8+x=0$, no kurienes $x=-8$.


# <lo-sample/> EE.PK.2023TEST.8.4

Anni ir 3 reizes vairāk konfekšu nekā Benno. Benno ir par 8 konfektēm mazāk nekā Anni. Cik konfekšu Anni un Benno ir kopā?

<small>

* answer:16
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Pieņemsim, ka Anni un Benno konfekšu skaits ir attiecīgi $a$ un $b$. Saskaņā ar uzdevuma nosacījumiem $a=3b$ un $a-b=8$. Tātad $3b-b=8$ jeb $2b=8$, no kurienes $b=4$ un $a=12$. Līdz ar to $a+b=16$ jeb Anni un Benno kopā ir 16 konfektes.


# <lo-sample/> EE.PK.2023TEST.8.5

No trim pēc kārtas sekojošiem naturāliem skaitļiem vidējais, dalot ar skaitli 9, dod atlikumu 2. Kādu atlikumu dod šo trīs skaitļu reizinājums, dalot ar skaitli 9?

<small>

* answer:6
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā no trim pēc kārtas sekojošiem skaitļiem vidējais, dalot ar 9, dod atlikumu 2, tad pirmais skaitlis dod atlikumu 1 un trešais – atlikumu 3. Tātad šo trīs skaitļu reizinājums, dalot ar 9, dod tādu pašu atlikumu kā skaitlis $1\cdot 2\cdot 3$ jeb 6.


# <lo-sample/> EE.PK.2023TEST.8.6

Platleņķa trijstūra šaurā leņķa bisektrise sadala šo trijstūri divos mazākos platleņķa trijstūros, kuru plato leņķu lielumi ir attiecīgi $130^\circ$ un $150^\circ$. Atrodi sākotnējā platleņķa trijstūra mazākā leņķa lielumu.

<small>

* answer:10
* answerUnit:°
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā dala uz pusēm šauro leņķi, tad sākotnējā trijstūra platais leņķis ir arī vienā no abiem iegūtajiem trijstūriem (4. zīmējums). Otrā iegūtajā trijstūrī platais leņķis ir lielāks, jo tā blakusleņķis ir viens no šaurajiem leņķiem pirmajā iegūtajā trijstūrī. Tātad pirmajā iegūtajā trijstūrī platais leņķis ir $130^\circ$, viens šaurais leņķis ir $180^\circ-150^\circ$ jeb $30^\circ$ un otrs šaurais leņķis ir $180^\circ-130^\circ-30^\circ$ jeb $20^\circ$. Tā kā pēdējais ir puse no sākotnējā trijstūra šaurā leņķa, tad sākotnējā trijstūra viens šaurais leņķis ir $2\cdot 20^\circ$ jeb $40^\circ$ un otrs šaurais leņķis ir $180^\circ-130^\circ-40^\circ$ jeb $10^\circ$. Pēdējais arī ir sākotnējā trijstūra mazākais leņķis.

![](EE.PK.2023TEST.8.6.png)

4. zīmējums


# <lo-sample/> EE.PK.2023TEST.8.7

Kvadrāts ar malas garumu 6 cm ar malām paralēliem nogriežņiem sadalīts 3 vienādās daļās, kuras ar abām kvadrāta diagonālēm savukārt sadalītas daļās. Atrodi pelēki iekrāsotās daļas laukumu.

![](EE.PK.2023TEST.8.7.png)

<small>

* answer:5
* answerUnit:cm^2
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

*1. atrisinājums.* Tā kā kvadrātu ar malas garumu 6 cm sadala 3 vienādos taisnstūros, katra taisnstūra īsākās malas garums ir 2 cm. Kvadrāta diagonāle ar malām veido $45^\circ$ leņķi, tāpēc no malējiem taisnstūriem atdala vienādsānu taisnleņķa trijstūri.

Pelēki iekrāsoto daļu iegūstam, ja no abu diagonāļu atdalītās augšējās ceturtdaļkvadrāta noņem no katra malējā taisnstūra gala nogriezto trijstūri. Ceturtdaļkvadrāta laukums ir $\dfrac14\cdot 6^2\ \mathrm{cm}^2$ jeb $9\ \mathrm{cm}^2$, bet katra trijstūra laukums ir $\dfrac12\cdot 2^2\ \mathrm{cm}^2$ jeb $2\ \mathrm{cm}^2$. Tātad iekrāsotās daļas laukums ir $5\ \mathrm{cm}^2$.

*2. atrisinājums.* Sadalām kvadrātu arī ar horizontālām līnijām trīs vienādos taisnstūros (5. zīmējums). Tā kvadrāts sadalās 9 vienādos kvadrātos ar malas garumu 2 cm. Katra šāda kvadrāta laukums ir $4\ \mathrm{cm}^2$. Pelēki iekrāsotā daļa satur vienu šādu kvadrātu pilnībā un ceturtdaļu no otra kvadrāta. Tātad pelēki iekrāsotās daļas laukums ir $5\ \mathrm{cm}^2$.

![](EE.PK.2023TEST.8.7A.png)

5. zīmējums


# <lo-sample/> EE.PK.2023TEST.8.8

Cik var izveidot tādu četrciparu naturālu skaitļu, kuru cipari ir 2, 0, 2 un 3 kaut kādā secībā?

<small>

* answer:9
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Cipars 0 var būt trīs dažādās vietās (tūkstošu vietā nevar). Pēc cipara 0 vietas izvēles cipars 3 var atrasties 3 dažādās vietās (visās vietās, izņemot to, kur ir 0). Ar šīm izvēlēm arī ciparu 2 vietas ir noteiktas. Tātad kopā no cipariem 2, 0, 2, 3 var izveidot $3\cdot 3$ jeb 9 skaitļus.


# <lo-sample/> EE.PK.2023TEST.8.9

Stiepli, kuras garums ir 12 cm, sagrieza 12 gabalos. No tiem izveidoja lielu taisnstūri, kas sadalīts četros mazākos taisnstūros. Atrodi lielā taisnstūra perimetru.

![](EE.PK.2023TEST.8.9.png)

<small>

* answer:8
* answerUnit:cm
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Vidējā vertikālā līnija ir tikpat gara kā taisnstūra vertikālā mala, un vidējā horizontālā līnija ir tikpat gara kā taisnstūra horizontālā mala.

Tātad taisnstūra vertikālo malu garumu summa veido $\dfrac23$ no visu vertikālo stieples gabalu garumu summas, un horizontālo malu garumu summa veido $\dfrac23$ no visu horizontālo stieples gabalu garumu summas. Kopumā taisnstūra visu četru malu garumu summa veido $\dfrac23$ no visu stieples gabalu garumu summas 12 cm. Tātad taisnstūra perimetrs ir 8 cm.


# <lo-sample/> EE.PK.2023TEST.8.10

Zīmējumā dots no pilnīgi pelēkiem un baltiem kubiņiem izveidotas figūras skats no augšas.

![](EE.PK.2023TEST.8.10.png)

Vienu kubiņu no figūras var noņemt, ja vismaz 3 tā skaldnes ir redzamas. Visu kubiņu apakšējās skaldnes atrodas vienā un tajā pašā plaknē un nav redzamas. Kāds ir mazākais balto kubiņu skaits, kas jānoņem, lai varētu noņemt visus pelēkos kubiņus?

<small>

* answer:5
* questionType:QTY_FindOptimal
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Ja noņem vienu stūra kubiņu, blakus tam esošo īsākās malas vidējo kubiņu un garākās malas pusē trīs pēc kārtas esošus kubiņus (6. zīmējumā noņemamie kubiņi atzīmēti ar kārtas numuriem), var noņemt visus pelēkos kubiņus. Tātad pietiek noņemt 5 baltos kubiņus.

Parādīsim, ka ar mazāka skaita balto kubiņu noņemšanu nepietiek. Lai no pelēkajiem kubiņiem pirmo noņemtu vidējo, vispirms no abām tā pusēm būtu jānoņem balts kubiņš, bet katra no tiem noņemšanai jānoņem vēl divi balti kubiņi. Tas kopā ir 6 balti kubiņi. Tātad, rīkojoties optimāli, no pelēkajiem kubiņiem pirmo noņemtu malējo. Lai noņemtu šādu kubiņu, vispirms jānoņem balts kubiņš no divām pusēm, kas savukārt prasa viena stūra kubiņa noņemšanu. Tātad pirmā pelēkā kubiņa noņemšanai jānoņem vismaz 3 balti kubiņi. Katra no pārējiem pelēkajiem kubiņiem noņemšanai jānoņem vēl viens balts kubiņš. Tātad kopā jānoņem 5 balti kubiņi.

![](EE.PK.2023TEST.8.10A.png)

6. zīmējums


# <lo-sample/> EE.PK.2023TEST.9.1

Aprēķini: $1236 : (12 + 36) \cdot (12 - 36) =$.

<small>

* answer:-618
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā $12 + 36 = 48 = 2 \cdot 24$ un $12 - 36 = -24$, tad

$$
1236 : (12 + 36) \cdot (12 - 36) = 1236 : (-2) = -618.
$$


# <lo-sample/> EE.PK.2023TEST.9.2

Atrodi mazāko naturālo skaitli $n$, kuram skaitlis $97n + 8$ dalās ar skaitli 10.

<small>

* answer:6
* questionType:QTY_FindOptimal
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Lai skaitlis dalītos ar 10, tam jābeidzas ar ciparu 0. Tātad skaitļa $97n$ beigās jābūt ciparam 2. Lai tā notiktu, skaitļa $n$ beigās jābūt ciparam 6. Mazākais šāds naturālais skaitlis ir 6.


# <lo-sample/> EE.PK.2023TEST.9.3

Zināms, ka $a = 2b$ un $3b = 4c$, kur $a$, $b$ un $c$ ir no nulles atšķirīgi skaitļi. Atrodi skaitli $\frac{a + b}{c}$.

<small>

* answer:4
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā $a = 2b$, tad $a + b = 2b + b = 3b$. Tagad, tā kā $3b = 4c$, tad

$$
\frac{a + b}{c} = \frac{4c}{c} = 4.
$$


# <lo-sample/> EE.PK.2023TEST.9.4

Par trīs galda spēļu A, B un C cenām zināms, ka spēles B un C kopā maksā par 50 eiro vairāk nekā spēle A, un spēles A un B kopā maksā par 60 eiro vairāk nekā spēle C. Cik maksā spēle B?

<small>

* answer:55
* answerUnit:€
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Pieņemsim, ka spēļu A, B un C cenas ir attiecīgi $a$, $b$ un $c$ eiro. No uzdevuma nosacījumiem iegūstam $b + c - a = 50$ un $a + b - c = 60$. Saskaitot šo divu vienādību atbilstošās puses, iegūstam $2b = 110$. Tātad $b = 55$ jeb spēle B maksā 55 eiro.


# <lo-sample/> EE.PK.2023TEST.9.5

Trīs dažādi naturāli skaitļi $a$, $b$ un $c$, dalot ar skaitli 9, visi dod atlikumu 4. Kādu atlikumu dod reizinājums $abc$, dalot ar skaitli 9?

<small>

* answer:1
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Reizinājums $abc$, dalot ar 9, dod tādu pašu atlikumu kā atbilstošo atlikumu reizinājums jeb $4 \cdot 4 \cdot 4$ jeb skaitlis 64. Tā kā $64 = 7 \cdot 9 + 1$, tad meklējamais atlikums ir 1.


# <lo-sample/> EE.PK.2023TEST.9.6

Cik ir par skaitli 2023 lielāku četrciparu skaitļu, kuru ciparu summa ir 7 un kuros ir tieši divi cipari 2?

<small>

* answer:8
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā četru ciparu summa ir 7 un tostarp divu ciparu 2 summa ir 4, pārējo divu ciparu summai jābūt 3. Neizmantojot ciparu 2, tas iespējams tikai tad, ja viens cipars ir 0 un otrs 3. Cipars 0 var atrasties visās vietās, izņemot tūkstošu vietu. Pēc cipara 0 izvietošanas ciparu 3 var izvietot 3 dažādās vietās. Ar to viss skaitlis ir noteikts. Tātad skaitļa sastādīšanai no šiem cipariem ir $3 \cdot 3$ jeb 9 iespējas, taču mazākais no iegūtajiem skaitļiem, 2023, neder, jo jautāts par skaitļiem, kas lielāki par 2023. Tātad meklējamo skaitļu ir 8.


# <lo-sample/> EE.PK.2023TEST.9.7

Taisnes $a$ un $b$ ir paralēlas, nogriežņi $CB$ un $AB$ ir vienāda garuma. Zīmējumā atzīmēto leņķu lielumu $\alpha$, $\beta$ un $\gamma$ summa ir $150^\circ$. Atrodi $\alpha$.

![](EE.PK.2023TEST.9.7.png)

<small>

* answer:40
* answerUnit:°
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā $|CB| = |AB|$, tad $\angle BCA = \angle CAB = \beta$. Tātad $2\beta + \gamma = 180^\circ$. Taišņu $a$ un $b$ paralelitātes dēļ savukārt $\alpha = \gamma$, tātad saskaņā ar uzdevuma nosacījumu $\beta + 2\gamma = 150^\circ$. Reizinot vienādojumu sistēmas

$$
\begin{cases}
2\beta + \gamma = 180^\circ,\\
\beta + 2\gamma = 150^\circ
\end{cases}
$$

otrā vienādojuma abas puses ar 2 un atņemot pirmā vienādojuma atbilstošās puses, iegūstam $3\gamma = 120^\circ$, no kurienes $\gamma = 40^\circ$. Tātad arī $\alpha = 40^\circ$.


# <lo-sample/> EE.PK.2023TEST.9.8

Trijstūra $ABC$ laukums ir $16\ \text{cm}^2$. Atrodi pelēki iekrāsotā apgabala laukumu, ja $AK$ ir trijstūra $ABC$ mediāna un $LM$ ir trijstūra $ABC$ viduslīnija.

![](EE.PK.2023TEST.9.8.png)

<small>

* answer:6
* answerUnit:cm^2
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Tā kā mediāna dala trijstūra malu uz pusēm, bet pret attiecīgās malas taisni novilktais augstums sākotnējā un sadalot iegūtajā trijstūrī ir vienāds, tad mediāna dala uz pusēm arī trijstūra laukumu. Tātad trijstūra $ABK$ laukums ir $\frac{1}{2} \cdot 16\ \text{cm}^2$ jeb $8\ \text{cm}^2$. Pēc Talesa teorēmas viduslīnija $ML$ dala uz pusēm arī mediānu $AK$; pieņemsim, ka taišņu $ML$ un $AK$ krustpunkts ir $P$ (7. zīmējums).

![](EE.PK.2023TEST.9.8A.png)

Tad trijstūris $AMP$ ir līdzīgs trijstūrim $ABK$ ar koeficientu $\frac{1}{2}$. Tātad trijstūra $AMP$ laukums ir $\frac{1}{4}$ no trijstūra $ABK$ laukuma jeb $\frac{1}{4} \cdot 8\ \text{cm}^2$ jeb $2\ \text{cm}^2$. Līdz ar to četrstūra $MBKP$ laukums ir $6\ \text{cm}^2$.


# <lo-sample/> EE.PK.2023TEST.9.9

No riņķa ar diametriem $AB$ un $CD$ un centru $O$ izgriezts sektors $BOD$. No riņķa atlikušās daļas pelēki iekrāsotais sektors $COA$ veido vienu piektdaļu. Kādu daļu no sākotnējā riņķa veido sektors $COA$?

![](EE.PK.2023TEST.9.9.png)

<small>

* answer:1/6
* questionType:QTY_FindValue
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

No riņķa izgrieztais sektors ir tikpat liels kā pelēki iekrāsotais sektors $COA$. Tātad atlikusī daļa ir 5 reizes lielāka nekā izgrieztā daļa, no kā izriet, ka izgrieztā daļa ir $\frac{1}{6}$ no visa riņķa. Līdz ar to arī sektors $COA$ veido $\frac{1}{6}$ no sākotnējā riņķa.


# <lo-sample/> EE.PK.2023TEST.9.10

Zīmējumā dots no pilnīgi pelēkiem un baltiem kubiņiem izveidotas figūras skats no augšas. Vienu kubiņu no figūras var noņemt, ja vismaz 3 tā skaldnes ir redzamas. Visu kubiņu apakšējās skaldnes atrodas vienā un tajā pašā plaknē un nav redzamas. Kāds ir mazākais balto kubiņu skaits, kas jānoņem, lai varētu noņemt visus pelēkos kubiņus?

![](EE.PK.2023TEST.9.10.png)

<small>

* answer:4
* questionType:QTY_FindOptimal
* responseFormat:RSP_AnswerNumeric

</small>

## Atrisinājums

Sākumā noņemot divus stūra pelēkos kubiņus, pēc tam var noņemt noņemto kubiņu 4 baltos kaimiņkubiņus. Pēc tam var noņemt visus pārējos pelēkos kubiņus. Tātad pietiek noņemt 4 baltos kubiņus. Parādīsim, ka ar mazāka skaita balto kubiņu noņemšanu nepietiek. Aplūkosim divus gadījumus.

* Pieņemsim, ka noņem abus vidējos baltos kubiņus. Lai noņemtu pirmo no tiem, jānoņem divi pelēkie kaimiņkubiņi, kas savukārt prasa vēl vismaz viena baltā kubiņa noņemšanu. Tikai viena papildu baltā kubiņa noņemšana būtu iespējama tikai tad, ja tas būtu stūra kubiņš. Taču tad nav iespējams noņemt otro vidējo balto kubiņu, nenoņemot vēl vienu balto kubiņu.

* Pieņemsim, ka vismaz viens no abiem vidējiem baltajiem kubiņiem paliek vietā. Nezaudējot vispārīgumu, lai tas ir kubiņš dienvidaustrumu virzienā attiecībā pret centru. No katra no abu vidējo pelēko kubiņu pārējiem trim baltajiem kaimiņkubiņiem jānoņem divi. Lai iztiktu ar mazāk nekā 4 balto kubiņu noņemšanu, vienam no šiem vidējo pelēko kubiņu baltajiem kaimiņkubiņiem jābūt kopīgam. Vienīgais šāds kubiņš ir ziemeļrietumu vidējais baltais kubiņš. Tātad šis kubiņš jānoņem, turklāt viens no kreisās apakšējās ceturtdaļas diviem baltajiem kubiņiem un viens no labās augšējās ceturtdaļas diviem baltajiem kubiņiem. Taču, lai varētu noņemt labās apakšējās ceturtdaļas pelēkos kubiņus, jānoņem viens no apakšējās rindas baltajiem kubiņiem un viens no labās kolonnas baltajiem kubiņiem. To visu kopā var panākt ar 3 balto kubiņu noņemšanu tikai tad, ja noņem baltos kubiņus otrajā kolonnā no kreisās un otrajā rindā no augšas. Taču, lai noņemtu ziemeļrietumu vidējo balto kubiņu, jānoņem vismaz viens augšējās rindas vai kreisās kolonnas kubiņš. Tātad, noņemot mazāk nekā 4 baltos kubiņus, nav iespējams noņemt visus pelēkos kubiņus.

*Piezīme.* Dažādu atrisinājumu ar 4 balto kubiņu noņemšanu ir vairāk. Piemēram, var noņemt stūra baltos kubiņus, pēc tam blakus tiem esošos pelēkos kubiņus, un tad no katras puses var noņemt vienu no vidējiem baltajiem kubiņiem. Pēc tam var noņemt visus pārējos pelēkos kubiņus.
