# <lo-sample/> PL.OMJ.2017TEST.7_8.1

Katrā no trim gadiem — 2018., 2019. un 2020. — Antonija kunga alga būs par $5\%$ lielāka nekā viņa alga iepriekšējā gadā. No tā izriet, ka Antonija kunga alga 2020. gadā būs lielāka nekā viņa alga 2017. gadā par

**(a)** tieši $15\%$;

**(b)** vairāk nekā $15\%$;

**(c)** mazāk nekā $15\%$.

<small>

* answer:N,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Apzīmēsim ar $p_0$ Antonija kunga algas lielumu 2017. gadā. Tad Antonija kunga alga $p_1$ 2018. gadā būs
$$
p_1=p_0+p_0\cdot 5\%=p_0+p_0\cdot 0,05=1,05\cdot p_0.
$$
Analoģiski nosakām Antonija kunga algas $p_2$ un $p_3$ attiecīgi 2019. un 2020. gadā:
$$
p_2=1,05\cdot p_1=(1,05)^2\cdot p_0,
$$
$$
p_3=1,05\cdot p_2=(1,05)^3\cdot p_0.
$$
Tā kā $(1,05)^3=1,157625$, tad $p_3=p_0+p_0\cdot 0,157625=p_0+p_0\cdot 15,7625\%$. Tātad Antonija kunga alga 2020. gadā būs lielāka nekā viņa alga 2017. gadā par $15,7625\%$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.2

Eksistē kvadrāts, kurā diagonāle ir garāka par malu tieši par

**(a)** $1$;

**(b)** $\sqrt{2}$;

**(c)** $\sqrt{2}-1$.

<small>

* answer:T,T,T
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Kvadrātā ar malu $a$ diagonāles garums ir $a\sqrt{2}$, tāpēc starpība starp diagonāles garumu un malas garumu ir $a(\sqrt{2}-1)$. Lai atsevišķajos punktos konstruētu atbilstošu kvadrātu, atrisinām vienādojumus
$$
a(\sqrt{2}-1)=1,\qquad a(\sqrt{2}-1)=\sqrt{2},\qquad a(\sqrt{2}-1)=\sqrt{2}-1,
$$
iegūstot attiecīgi $a=\frac{1}{\sqrt{2}-1}$, $a=\frac{\sqrt{2}}{\sqrt{2}-1}$ un $a=1$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.3

Reālie skaitļi $x$, $y$ ir atšķirīgi no $0$ un apmierina nosacījumu $2x=3y$. No tā izriet, ka

**(a)** $x\leqslant y$;

**(b)** $x\geqslant y$;

**(c)** $x\neq y$.

<small>

* answer:N,N,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Ja $(x,y)=(3,2)$, tad $2x=3y$ un $x>y$.

b) Ja $(x,y)=(-3,-2)$, tad $2x=3y$ un $x<y$.

c) Ja izpildītos vienādība $x=y$, tad $2x=3x$. No tā $x=0$, pretēji pieņēmumam, ka skaitlis $x$ ir atšķirīgs no $0$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.4

Vismaz $5$ taisnstūra paralēlskaldņa $\mathcal{P}$ šķautņu garums ir $1$. No tā izriet, ka

**(a)** vismaz $8$ taisnstūra paralēlskaldņa $\mathcal{P}$ šķautņu garums ir $1$;

**(b)** vismaz viena taisnstūra paralēlskaldņa $\mathcal{P}$ skaldne ir kvadrāts;

**(c)** taisnstūra paralēlskaldnis $\mathcal{P}$ ir kubs.

<small>

* answer:T,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a), b) Taisnstūra paralēlskaldnim ar izmēriem $a\times b\times c$ ir četras šķautnes ar garumu $a$, četras šķautnes ar garumu $b$ un četras ar garumu $c$. Tātad, ja vismaz $5$ taisnstūra paralēlskaldņa šķautņu garums ir $1$, tad vismaz divi no skaitļiem $a$, $b$, $c$ ir vienādi. Savukārt tas nozīmē, ka kādas divas pretējās skaldnes ir kvadrāti ar malas garumu $1$.

c) Taisnstūra paralēlskaldnis ar izmēriem $1\times 1\times 2$ apmierina uzdevuma nosacījumus un nav kubs.


# <lo-sample/> PL.OMJ.2017TEST.7_8.5

Pozitīvo nepāra skaitļu, kas mazāki nekā $2^{2018}$, skaits ir

**(a)** $2^{1009}$;

**(b)** $2^{2017}$;

**(c)** $(-\sqrt{2})^{4034}$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a), b) Tā kā skaitlis $2^{2018}$ ir pāra, tad starp skaitļiem $1,2,3,\ldots,2^{2018}$ ir tieši tikpat daudz pāra skaitļu, cik nepāra skaitļu. Tātad pozitīvo nepāra skaitļu, kas mazāki nekā $2^{2018}$, ir $\frac12\cdot 2^{2018}=2^{2017}$.

c) Mums ir $(-\sqrt{2})^{4034}=(-1)^{4034}\cdot(\sqrt{2})^{4034}=2^{2017}$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.6

Eksistē trijstūris, kurā kādu divu iekšējo leņķu lielumu starpība ir

**(a)** $90^\circ$;

**(b)** $100^\circ$;

**(c)** $200^\circ$.

<small>

* answer:T,T,N
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Trijstūrim ar leņķiem $30^\circ,30^\circ,120^\circ$ piemīt prasītā īpašība, jo $120^\circ-30^\circ=90^\circ$.

b) Trijstūrim ar leņķiem $20^\circ,40^\circ,120^\circ$ piemīt prasītā īpašība, jo $120^\circ-20^\circ=100^\circ$.

c) Ja eksistētu trijstūris ar aprakstīto īpašību, tad vismaz viena tā iekšējā leņķa lielums būtu lielāks nekā $200^\circ$. Taču tas nav iespējams, jo katra trijstūra iekšējā leņķa lielums ir mazāks nekā $180^\circ$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.7

Naturāls skaitlis $a$ ir divciparu, bet naturāls skaitlis $b$ ir trīsciparu. No tā izriet, ka

**(a)** summa $a+b$ ir trīsciparu skaitlis;

**(b)** reizinājums $a\cdot b$ ir četrciparu skaitlis;

**(c)** summai $a+b$ ir mazāk ciparu nekā reizinājumam $a\cdot b$.

<small>

* answer:N,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a), b) Ja $a=20$ un $b=990$, tad $a+b=1010$ ir četrciparu skaitlis, bet $a\cdot b=19800$ ir piecciparu skaitlis.

c) Ja $a=10$ un $b=990$, tad abi skaitļi $a+b=1000$ un $a\cdot b=9900$ ir četrciparu.


# <lo-sample/> PL.OMJ.2017TEST.7_8.8

Eksistē pirmskaitlis $p>13$ ar īpašību, ka katrs skaitļa $p$ cipars ir

**(a)** $0$ vai $7$;

**(b)** $1$ vai $3$;

**(c)** $2$ vai $5$.

<small>

* answer:N,T,N
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Katrs naturāls skaitlis, kura pierakstā ir tikai cipari $0$, $7$, dalās ar $7$. Tātad katrs skaitlis ar šo īpašību, kas lielāks par $7$, ir salikts.

c) Katrs naturāls skaitlis, kas beidzas ar ciparu $2$, ir pāra, bet katrs skaitlis, kas beidzas ar ciparu $5$, dalās ar $5$. Tātad skaitlis $p$, kas sastāv tikai no cipariem $2$, $5$, dalās ar $2$ vai ar $5$. Tā kā $p>13$, tad skaitlis $p$ ir salikts.

b) Skaitlis $p=31$ ir pirmskaitlis un lielāks par $13$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.9

Skaitļi $a$, $b$, $c$ ir kāda trijstūra malu garumi. No tā izriet, ka eksistē trijstūris ar malu garumiem

**(a)** $a+1$, $b+1$, $c+1$;

**(b)** $a^2$, $b^2$, $c^2$;

**(c)** $\sqrt{a}$, $\sqrt{b}$, $\sqrt{c}$.

<small>

* answer:T,N,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Trijstūris ar malām $x$, $y$, $z$ eksistē tad un tikai tad, ja
$$
x+y>z,\qquad y+z>x,\qquad z+x>y.
$$

a) Tā kā $a$, $b$, $c$ ir kāda trijstūra malu garumi, tad $a+b>c$. Tātad
$$
(a+1)+(b+1)=a+b+2>c+2>c+1.
$$
Pilnīgi analoģiski pierādām pārējās divas nevienādības. Secinām, ka eksistē trijstūris ar malu garumiem $a+1$, $b+1$, $c+1$.

c) Tā kā $a$, $b$, $c$ ir kāda trijstūra malu garumi, tad $a+b>c$. Tātad
$$
a+b+2\sqrt{ab}>a+b>c,\qquad \text{no kurienes}\qquad (\sqrt{a}+\sqrt{b})^2>(\sqrt{c})^2.
$$
Tātad $\sqrt{a}+\sqrt{b}>\sqrt{c}$. Pārējās divas nevienādības pierādām analoģiski.

b) Trijstūris ar malām $2$, $2$, $3$ eksistē, bet trijstūris ar malām $2^2$, $2^2$, $3^2$ neeksistē, jo $2^2+2^2<3^2$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.10

Katra no diviem kāda trijstūra augstumiem garums ir lielāks nekā $1$. No tā izriet, ka

**(a)** arī šī trijstūra trešā augstuma garums ir lielāks nekā $1$;

**(b)** katras šī trijstūra malas garums ir lielāks nekā $1$;

**(c)** šī trijstūra laukums ir lielāks nekā $\frac12$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Aplūkosim vienādmalu trijstūri $ABC$ ar malas garumu $2\sqrt{3}$ un apzīmēsim ar $O$ šī trijstūra augstumu krustpunktu, bet ar $K$, $L$, $M$ — attiecīgi malu $BC$, $CA$, $AB$ viduspunktus (1. zīm.).

![](PL.OMJ.2017TEST.7_8.10.png)

1. zīm.

![](PL.OMJ.2017TEST.7_8.10A.png)

2. zīm.

Trijstūrī $ABO$ nogriežņi $AL$, $BK$, $OM$ ir augstumi, turklāt
$$
AL=BK=\sqrt{3}\qquad \text{un}\qquad OM=\frac{CM}{3}=1.
$$
Tas nozīmē, ka divu trijstūra $ABO$ augstumu garums ir lielāks nekā $1$, bet šī trijstūra trešā augstuma garums ir vienāds ar $1$ (t.i., nav lielāks nekā $1$).

b) Aplūkosim jebkuru trijstūri $ABC$, kas apmierina uzdevuma nosacījumus, un apzīmēsim no virsotnēm $A$, $B$, $C$ novilkto augstumu pamatus attiecīgi ar $K$, $L$, $M$ (2. zīm.). Pieņemsim, ka $BL>1$ un $CM>1$. Tad, izmantojot Pitagora teorēmu, iegūstam
$$
AB^2=AL^2+BL^2\geqslant BL^2,\qquad \text{no kurienes}\qquad AB\geqslant BL>1.
$$
Līdzīgi pamatojam, ka
$$
BC^2=BL^2+CL^2\geqslant BL^2\qquad \text{un}\qquad CA^2=CM^2+AM^2\geqslant CM^2,
$$
no kurienes $BC\geqslant BL>1$ un $CA\geqslant CM>1$. Tātad katras trijstūra $ABC$ malas garums ir lielāks nekā $1$.

c) Izmantojot iepriekšējā punkta atrisinājuma apzīmējumus un nevienādības $AB>1$ un $CM>1$, iegūstam
$$
[ABC]=\frac12\cdot AB\cdot CM>\frac12\cdot 1\cdot 1=\frac12,
$$
kur $[ABC]$ apzīmē trijstūra $ABC$ laukumu.


# <lo-sample/> PL.OMJ.2017TEST.7_8.11

Skaitlis $x$ ir racionāls, bet skaitlis $y$ ir iracionāls. No tā izriet, ka

**(a)** skaitlis $x+y$ ir iracionāls;

**(b)** skaitlis $x\cdot y$ ir iracionāls;

**(c)** skaitlis $x+y+x\cdot y$ ir iracionāls.

<small>

* answer:T,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Ja skaitlis $x+y$ būtu racionāls, tad arī skaitlis $y=(x+y)-x$ būtu racionāls kā racionālu skaitļu starpība — pretruna. Tātad skaitlis $x+y$ ir iracionāls.

b) Pieņemot $x=0$ un $y=\sqrt{2}$, iegūstam $x\cdot y=0$, kas ir racionāls skaitlis.

c) Pieņemot $x=-1$ un $y=\sqrt{2}$, iegūstam $x+y+x\cdot y=-1+\sqrt{2}-\sqrt{2}=-1$, kas ir racionāls skaitlis.


# <lo-sample/> PL.OMJ.2017TEST.7_8.12

Pozitīvs vesels skaitlis $n$ dalās ar katru no šiem deviņiem skaitļiem: $1,2,3,\ldots,9$. No tā izriet, ka skaitlis $n$

**(a)** dalās ar $10$;

**(b)** dalās ar $27$;

**(c)** ir lielāks vai vienāds ar $1\cdot 2\cdot 3\cdot\ldots\cdot 9$.

<small>

* answer:T,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

b), c) Ievērosim, ka skaitlis $n=5\cdot 7\cdot 8\cdot 9$ dalās ar katru no skaitļiem $1,2,3,\ldots,9$. Tomēr šis skaitlis nedalās ar $27$, jo skaitlis $\frac{n}{27}=\frac{280}{3}$ nav vesels. Skaitlis $n$ ir arī mazāks par $1\cdot 2\cdot 3\cdot\ldots\cdot 9$.

a) Skaitlis $n$ dalās ar $2$ un ar $5$, tāpēc tas dalās arī ar skaitļu $2$ un $5$ mazāko kopīgo dalāmo, t.i., ar $10$.


# <lo-sample/> PL.OMJ.2017TEST.7_8.13

Regulāru sešstūri sadalīja sešos vienādos izliektos daudzstūros. No tā izriet, ka katram no šiem daudzstūriem ir vismaz

**(a)** viens iekšējais leņķis ar lielumu $60^\circ$;

**(b)** viens iekšējais leņķis ar lielumu $120^\circ$;

**(c)** divi šauri iekšējie leņķi.

<small>

* answer:N,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Regulāru sešstūri var sadalīt sešos vienādos trijstūros ar leņķiem $30^\circ,30^\circ,120^\circ$ (3. zīm.).

b) Regulāru sešstūri var sadalīt sešos vienādos vienādmalu trijstūros (4. zīm.).

c) Regulāru sešstūri var sadalīt sešos vienādos četrstūros ar leņķiem $60^\circ,90^\circ,90^\circ,120^\circ$ (5. zīm. vai 6. zīm.).

![](PL.OMJ.2017TEST.7_8.13.png)

3. zīm.

![](PL.OMJ.2017TEST.7_8.13A.png)

4. zīm.

![](PL.OMJ.2017TEST.7_8.13B.png)

5. zīm.

![](PL.OMJ.2017TEST.7_8.13C.png)

6. zīm.


# <lo-sample/> PL.OMJ.2017TEST.7_8.14

Katru taisnes punktu nokrāsoja sarkanā vai zilā krāsā tā, ka katram šajā taisnē ietilpstošam nogrieznim ar garumu $2$ galapunkti ir dažādās krāsās. No tā izriet, ka uz šīs taisnes eksistē nogrieznis ar dažādu krāsu galapunktiem, kura garums ir

**(a)** $4$;

**(b)** $5$;

**(c)** $6$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Apzīmēsim ar $AB$ jebkuru dotajā taisnē ietilpstošu nogriezni ar garumu $4$, bet ar $M$ — šī nogriežņa viduspunktu. Tad nogriežņu $AM$ un $BM$ garums ir $2$, tāpēc no uzdevuma nosacījumiem izriet, ka gan $A$, gan $B$ ir citā krāsā nekā $M$. Tas nozīmē, ka punkti $A$ un $B$ ir vienā krāsā. No nogriežņa $AB$ izvēles patvaļības izriet, ka katram nogrieznim ar garumu $4$ galapunkti ir vienā krāsā.

c) Apzīmēsim ar $AB$ jebkuru dotajā taisnē ietilpstošu nogriezni ar garumu $6$, bet ar $K$ un $L$ — tādus punktus, ka $AK=KL=LB=2$. Tad punkti $A$ un $K$ ir dažādās krāsās, bet punkti $K$ un $B$ ir vienā krāsā (kas izriet no pirmā punkta atrisinājuma). Tātad punkti $A$ un $B$ ir dažādās krāsās.

b) Apzīmēsim ar $AB$ jebkuru dotajā taisnē ietilpstošu nogriezni ar garumu $10$, ar $M$ — šī nogriežņa viduspunktu, bet ar $N$ — tādu punktu, ka $AN=4$ un $NB=6$. No a) punkta atrisinājuma secinām, ka $A$ un $N$ ir vienā krāsā, bet no c) punkta atrisinājuma iegūstam, ka $N$ un $B$ ir dažādās krāsās. Tas nozīmē, ka punkti $A$ un $B$ ir dažādās krāsās. Tādā gadījumā vienam no nogriežņiem $AM$, $BM$ ar garumu $5$ galapunkti ir dažādās krāsās.

**Piezīme.**

Ievērosim, ka c) punktā pierādījām daudz vispārīgāku īpašību nekā uzdevumā formulētā, proti, katram nogrieznim ar garumu $6$ galapunkti ir dažādās krāsās.


# <lo-sample/> PL.OMJ.2017TEST.7_8.15

Kubu ar šķautni $1$ var tā šķelt ar plakni, lai šķēlumā iegūtu taisnstūri, kura laukums ir

**(a)** lielāks nekā $1$;

**(b)** vienāds ar $1$;

**(c)** mazāks nekā $1$.

<small>

* answer:T,T,T
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Pieņemsim, ka $ABCDA'B'C'D'$ ir kubs ar šķautni $1$, kura virsotnes apzīmētas tā, ka kvadrāti $ABCD$, $ABB'A'$ un $A'B'C'D'$ ir tā skaldnes. Apzīmēsim ar $K$, $L$, $K'$, $L'$ tādus punktus, kas atrodas attiecīgi uz šķautnēm $AB$, $BC$, $A'B'$, $B'C'$, ka
$$
BK=BL=B'K'=B'L'=a,
$$
turklāt $0<a<1$ (7. zīm.). Tad četrstūri $BKK'B'$ un $BLL'B'$ ir taisnstūri, tāpēc daudzskaldnis $BKLB'K'L'$ ir taisna prizma. Tātad četrstūris $KLL'K'$ ir taisnstūris, kura laukums ir $KL\cdot KK'=a\sqrt{2}$.

![](PL.OMJ.2017TEST.7_8.15.png)

7. zīm.

![](PL.OMJ.2017TEST.7_8.15A.png)

8. zīm.

![](PL.OMJ.2017TEST.7_8.15B.png)

9. zīm.

![](PL.OMJ.2017TEST.7_8.15C.png)

10. zīm.

a) Ja $a>\frac{1}{\sqrt{2}}$ (8. zīm.), tad $KLL'K'$ ir taisnstūris ar laukumu, kas lielāks nekā $1$.

b) Ja $a=\frac{1}{\sqrt{2}}$ (9. zīm.), tad $KLL'K'$ ir taisnstūris ar laukumu, kas vienāds ar $1$.

c) Ja $a<\frac{1}{\sqrt{2}}$ (10. zīm.), tad $KLL'K'$ ir taisnstūris ar laukumu, kas mazāks nekā $1$.

**Piezīme.**

b) punktā atbilstošo šķēlumu var realizēt arī ar plakni, kas ir paralēla kādam kuba pretējo skaldņu pārim. Savukārt a) punktā var, piemēram, aplūkot arī šķēlumu caur kuba pretējo šķautņu pāri (piem., ar plakni $ACC'A'$, kas atbilst $a=1$ atrisinājumā aprakstītajā konstrukcijā).
