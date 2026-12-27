# <lo-sample/> PL.OMJ.2014TEST.7_8.1

Eksistē piramīda, kurai ir tieši $15^{14}$

**(a)** virsotņu;

**(b)** šķautņu;

**(c)** skaldņu.

<small>

* answer:T,N,T
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a), c) Piramīdai ar $n$-stūra pamatu ir $n+1$ virsotne un $n+1$ skaldne. Tātad, ja $n=15^{14}-1$, iegūstam piramīdu ar $15^{14}$ virsotnēm un $15^{14}$ skaldnēm.

b) Piramīdai ar $n$-stūra pamatu ir $2n$ šķautnes. Tātad jebkurā piramīdā šķautņu skaits ir pāra skaitlis, turpretī $15^{14}$ nav pāra skaitlis.


# <lo-sample/> PL.OMJ.2014TEST.7_8.2

Sajaucot atbilstošās proporcijās vārāmās sāls ūdens šķīdumus ar koncentrāciju $10\%$ un $30\%$, var iegūt šķīdumu ar koncentrāciju

**(a)** $20\%$;

**(b)** $27\%$;

**(c)** $40\%$.

<small>

* answer:T,T,N
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

$a$ vienībās šķīduma ar koncentrāciju $p\%$ ir $\frac{a\cdot p}{100}$ vienības sāls. Tātad, sajaucot $a_1$ vienības šķīduma ar koncentrāciju $p_1\%$ un $a_2$ vienības šķīduma ar koncentrāciju $p_2\%$, iegūstam $a_1+a_2$ vienības šķīduma, kurā sāls vienību skaits ir
$$
\frac{a_1\cdot p_1}{100}+\frac{a_2\cdot p_2}{100}.
$$
Tas nozīmē, ka pēc sajaukšanas iegūstam šķīdumu ar koncentrāciju
$$
\frac{a_1\cdot p_1+a_2\cdot p_2}{100\cdot(a_1+a_2)}\cdot 100\%=\left(\frac{a_1\cdot p_1+a_2\cdot p_2}{a_1+a_2}\right)\%.
$$

a) Sajaucot vienu vienību šķīduma ar koncentrāciju $10\%$ ar vienu vienību šķīduma ar koncentrāciju $30\%$, iegūsim šķīdumu ar koncentrāciju
$$
\left(\frac{1\cdot 10+1\cdot 30}{2}\right)\%=20\%.
$$

b) Sajaucot trīs vienības šķīduma ar koncentrāciju $10\%$ ar septiņpadsmit vienībām šķīduma ar koncentrāciju $30\%$, iegūsim šķīdumu ar koncentrāciju
$$
\left(\frac{3\cdot 10+17\cdot 30}{20}\right)\%=27\%.
$$

c) Sajaucot dotos šķīdumus, iegūsim šķīdumu ar koncentrāciju, kas mazāka par $30\%$. Patiešām, sajaucot $a_1$ vienības šķīduma ar koncentrāciju $10\%$ ar $a_2$ vienībām šķīduma ar koncentrāciju $30\%$, iegūstam šķīdumu ar koncentrāciju
$$
\left(\frac{a_1\cdot 10+a_2\cdot 30}{a_1+a_2}\right)\%<\left(\frac{a_1\cdot 30+a_2\cdot 30}{a_1+a_2}\right)\%=30\%.
$$
Tāpēc nevar iegūt šķīdumu ar koncentrāciju $40\%$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.3

Nevienādība $(x-4)(x-9)>0$ ir patiesa, ja

**(a)** $x=\sqrt{3}$;

**(b)** $x=\sqrt{7}$;

**(c)** $x=\sqrt{17}$.

<small>

* answer:T,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Dotā nevienādība ir patiesa, ja abi skaitļi $x-4$, $x-9$ ir negatīvi vai ja abi ir pozitīvi. Pirmais nosacījums nozīmē, ka $x<4$, bet otrais izpildās tikai tad, ja $x>9$. Tātad dotā nevienādība izpildās tad un tikai tad, ja $x<4$ vai $x>9$.

a) Ja $x=\sqrt{3}$, tad $x<\sqrt{16}=4$.

b) Ja $x=\sqrt{7}$, tad $x<\sqrt{16}=4$.

c) Ja $x=\sqrt{17}$, tad $x>\sqrt{16}=4$ un $x<\sqrt{81}=9$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.4

Ciparus $1$, $2$, $3$, $4$, $5$, $6$ var sakārtot tādā secībā, lai iegūtu sešciparu skaitli, kas

**(a)** dalās ar $5$;

**(b)** dalās ar $9$;

**(c)** ir pirmskaitlis.

<small>

* answer:T,N,N
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Skaitļa $123465$ pēdējais cipars ir $5$, tātad šis skaitlis dalās ar $5$.

b) Jebkura skaitļa $n$, kura cipari ir $1$, $2$, $3$, $4$, $5$, $6$ kādā secībā, ciparu summa ir $1+2+3+4+5+6=21$. Skaitlis $21$ nedalās ar $9$, tāpēc, izmantojot dalāmības ar $9$ pazīmi, secinām, ka arī skaitlis $n$ nevar dalīties ar $9$.

c) Katra sešciparu skaitļa, kas sastāv no cipariem $1$, $2$, $3$, $4$, $5$, $6$, ciparu summa ir $21$. Skaitlis $21$ dalās ar $3$, tāpēc arī sešciparu skaitlis ar ciparu summu $21$ dalās ar $3$. Šāds skaitlis, būdams lielāks par $3$, nevar būt pirmskaitlis.


# <lo-sample/> PL.OMJ.2014TEST.7_8.5

Izliekts četrstūris $ABCD$ ir apvilkts ap riņķa līniju, un $AB=BC$. No tā izriet, ka

**(a)** $\angle ABC=\angle ADC$;

**(b)** $CD=DA$;

**(c)** četrstūris $ABCD$ ir rombs.

<small>

* answer:N,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

b) Tā kā četrstūris $ABCD$ ir apvilkts ap riņķa līniju, tad $AB+CD=BC+DA$. No tā izriet, ka, ja $AB=BC$, tad $CD=DA$.

a) Aplūkosim trijstūri $ABD$, kurā $AB<AD$. Pieņemsim, ka $C$ ir punktam $A$ simetrisks punkts attiecībā pret taisni $BD$ (1. zīm.). Tad $AB+CD=BC+DA$, tātad četrstūris $ABCD$ ir apvilkts ap riņķa līniju. Turklāt, tā kā $AB<AD$, tad $\angle ABD>\angle ADB$. Reizinot šīs nevienādības abas puses ar $2$, iegūstam $\angle ABC>\angle ADC$.

![](PL.OMJ.2014TEST.7_8.5.png)

1. zīm.

c) a) daļā konstruētais četrstūris $ABCD$ apmierina uzdevuma nosacījumus, bet nav rombs.


# <lo-sample/> PL.OMJ.2014TEST.7_8.6

Veselo skaitļu $a$, $b$ reizinājums $a\cdot b$ dalās ar $400$. No tā izriet, ka vismaz viens no skaitļiem $a$, $b$ dalās ar

**(a)** $5$;

**(b)** $8$;

**(c)** $10$.

<small>

* answer:T,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Ja neviens no skaitļiem $a$, $b$ nedalītos ar $5$, tad arī šo skaitļu reizinājums $a\cdot b$ nevarētu dalīties ar $5$, un jo vairāk ar $400$.

b) Ja $a=4$, $b=100$, tad $a\cdot b=400$ ir skaitlis, kas dalās ar $400$, bet neviens no skaitļiem $a$, $b$ nedalās ar $8$.

c) Ja $a=16$, $b=25$, tad $a\cdot b=400$ ir skaitlis, kas dalās ar $400$, bet neviens no skaitļiem $a$, $b$ nedalās ar $10$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.7

Trijstūrī $ABC$ punkts $M$ ir malas $AB$ viduspunkts, bet punkts $D$ ir no virsotnes $C$ novilktā augstuma pamats. No tā izriet, ka

**(a)** $2\cdot DM<AB$;

**(b)** $CD\leq AC$ un $CD\leq BC$;

**(c)** $CM<AC$ un $CM<BC$.

<small>

* answer:N,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

b) Ja punkti $A$ un $D$ sakrīt, tad $CD=CA$. Pretējā gadījumā nogrieznis $CD$ ir taisnleņķa trijstūra $CDA$ katete, tāpēc šī nogriežņa garums ir mazāks par šī trijstūra hipotenūzas $CA$ garumu, t.i., $CD<CA$ (2. zīm.). Tātad $CD\leq AC$. Analoģiski pamatojam, ka $CD\leq CB$.

![](PL.OMJ.2014TEST.7_8.7.png)

2. zīm.

![](PL.OMJ.2014TEST.7_8.7A.png)

3. zīm.

a), c) Pieņemsim, ka $ABC$ ir vienādsānu taisnleņķa trijstūris ar taisno leņķi pie virsotnes $A$ (3. zīm.). Tad punkti $A$ un $D$ sakrīt, tāpēc $2DM=2AM=AB$. Nogrieznis $CA$ ir taisnleņķa trijstūra $CAM$ katete, tāpēc tā garums ir mazāks par šī trijstūra hipotenūzas garumu, t.i., $CM>AC$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.8

Punkts $P$ atrodas taisnstūra $ABCD$ ar laukumu $1$ iekšpusē, turklāt $AB>BC$. No tā izriet, ka

**(a)** vismaz viena no trijstūriem $ABP$, $BCP$, $CDP$, $DAP$ laukums ir mazāks nekā $0,26$;

**(b)** trijstūru $ABP$ un $CDP$ laukumu summa ir lielāka nekā $0,5$;

**(c)** trijstūru $ABP$ un $BCP$ laukumu summa ir lielāka nekā $0,5$.

<small>

* answer:T,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Ja katra no aplūkotajiem četriem trijstūriem laukums būtu vismaz $0,26$, tad šo trijstūru laukumu summa nebūtu mazāka kā $4\cdot 0,26=1,04$. Taču šo trijstūru laukumu summa ir vienāda ar taisnstūra $ABCD$ laukumu, tātad ir vienāda ar $1$.

b) Pierādīsim, ka neatkarīgi no punkta $P$ izvēles trijstūru $ABP$ un $CDP$ laukumu summa ir $0,5$.

Sadalīsim taisnstūri $ABCD$ četros mazākos taisnstūros ar taisnēm, kas iet caur punktu $P$ (4. zīm.). Katru no iegūtajiem mazākajiem taisnstūriem varam ar diagonāli sadalīt divos vienādos trijstūros, t.i., trijstūros ar vienādiem laukumiem, no kuriem vienu iekrāsojam pelēku, bet otru — baltu. Tātad trijstūru $ABP$ un $CDP$ laukumu summa, t.i., pelēkais laukums, ir puse no taisnstūra $ABCD$ laukuma.

![](PL.OMJ.2014TEST.7_8.8.png)

4. zīm.

![](PL.OMJ.2014TEST.7_8.8A.png)

5. zīm.

c) Ja punkts $P$ pieder trijstūra $ABC$ iekšpusei (5. zīm.), tad trijstūru $ABP$ un $BCP$ laukumu summa ir mazāka par trijstūra $ABC$ laukumu, kas ir $0,5$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.9

Uz tāfeles uzrakstīti septiņi dažādi veseli skaitļi. No tā izriet, ka

**(a)** kādu trīs no tiem summa dalās ar $2$;

**(b)** kādu četru no tiem summa dalās ar $2$;

**(c)** kādu trīs no tiem summa dalās ar $3$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) Ja uz tāfeles ir septiņi nepāra skaitļi, tad jebkuru trīs no tiem summa ir nepāra skaitlis.

b) Starp jebkuriem septiņiem veseliem skaitļiem ir vismaz četri pāra skaitļi vai vismaz četri nepāra skaitļi. Patiešām, ja gan pāra, gan nepāra skaitļu būtu ne vairāk kā trīs, tad kopā uz tāfeles varētu būt uzrakstīti ne vairāk kā seši skaitļi, turpretī to ir septiņi. Atliek ievērot, ka četru pāra skaitļu summa un četru nepāra skaitļu summa ir pāra skaitļi.

c) Starp jebkuriem septiņiem veseliem skaitļiem ir vismaz trīs skaitļi, kas, dalot ar $3$, dod vienādu atlikumu. Patiešām, ja katru no trim iespējamajiem atlikumiem dotu ne vairāk kā divi skaitļi, tad kopā uz tāfeles varētu būt uzrakstīti ne vairāk kā seši skaitļi, turpretī to ir septiņi. Atliek ievērot, ka trīs skaitļu, kas, dalot ar $3$, dod vienādu atlikumu, summa dalās ar $3$.


# <lo-sample/> PL.OMJ.2014TEST.7_8.10

Skaitlis $\sqrt{(1-\sqrt{2})^2}+\sqrt{2}$ ir

**(a)** vesels;

**(b)** iracionāls;

**(c)** lielāks nekā $1,8$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Apzīmēsim doto skaitli ar $a$. Tā kā $1-\sqrt{2}<0$, tad $|1-\sqrt{2}|=\sqrt{2}-1$. Tātad
$$
a=\sqrt{(1-\sqrt{2})^2}+\sqrt{2}=|1-\sqrt{2}|+\sqrt{2}=\sqrt{2}-1+\sqrt{2}=2\sqrt{2}-1.
$$

a), b) Ja skaitlis $a$ būtu racionāls, tad arī skaitlim $\frac{a+1}{2}=\sqrt{2}$ būtu jābūt racionālam. Taču skaitlis $\sqrt{2}$ ir iracionāls, tāpēc arī skaitlim $a$ jābūt iracionālam.

c) Ir patiesa nevienādība $\sqrt{2}>\sqrt{1,96}=1,4$. No tā izriet, ka
$$
a=2\sqrt{2}-1>2\cdot 1,4-1=1,8.
$$


# <lo-sample/> PL.OMJ.2014TEST.7_8.11

Vienādsānu trijstūrī $ABC$ ar pamatu $AB$ punkts $M$ ir sānu malas $BC$ viduspunkts. No tā izriet, ka

**(a)** $2\cdot AM<3\cdot BC$;

**(b)** trijstūru $ABM$ un $ACM$ laukumi ir vienādi;

**(c)** $\angle CAM=\frac12\angle CAB$.

<small>

* answer:T,T,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

a) No trijstūra nevienādības trijstūrim $CAM$ izriet, ka
$$
AM<AC+CM=BC+\frac12BC=\frac32BC,\quad\text{no kurienes}\quad 2\cdot AM<3\cdot BC.
$$

b) Trijstūriem $ABM$ un $ACM$ ir vienādi pamati $MB=MC$ un viens un tas pats augstums, kas novilkts pret šiem pamatiem (6. zīm.). Secinām, ka šiem trijstūriem ir vienādi laukumi.

c) Pieņemsim, ka $ABC$ ir vienādsānu trijstūris ar pamatu $AB$, kurā pamats $AB$ ir īsāks par sānu malu $AC$. Pierādīsim, ka tad $\angle CAM<\frac12\angle CAB$.

Pieņemsim, ka $D$ ir tāds punkts, ka četrstūris $ABDC$ ir paralelograms (7. zīm.). Tad $DC<AC$, tātad $\angle CAM<\angle CDA=\angle MAB$. Līdz ar to
$$
2\angle CAM<\angle CAM+\angle MAB=\angle CAB.
$$

![](PL.OMJ.2014TEST.7_8.11.png)

6. zīm.

![](PL.OMJ.2014TEST.7_8.11A.png)

7. zīm.


# <lo-sample/> PL.OMJ.2014TEST.7_8.12

Eksistē izliekts $n$-stūris $(n\geq 4)$, kurā diagonāļu skaits

**(a)** ir skaitļa $4$ pakāpe ar pozitīvu veselu kāpinātāju;

**(b)** ir vienāds ar virsotņu skaitu;

**(c)** ir mazāks par pusi no virsotņu skaita.

<small>

* answer:N,T,N
* questionType:QTY_DecideExistence
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Pierādīsim, ka izliekta $n$-stūra diagonāļu skaits ir $\frac12n(n-3)$.

Katra izliekta $n$-stūra virsotne ir galapunkts tieši $n-3$ šī daudzstūra diagonālēm. Secinām, ka visām diagonālēm kopā ir tieši $n(n-3)$ galapunkti. Tā kā katrai diagonālei ir divi galapunkti, tad diagonāļu ir $\frac12n(n-3)$.

a) Pieņemsim, ka kādam pozitīvam veselam skaitlim $k$ izpildās vienādība
$$
\frac12n(n-3)=4^k,\quad\text{t.i.,}\quad n(n-3)=2^{2k+1}.
$$
Pozitīvie veselie skaitļi $n$, $n-3$ atšķiras par $3$, tāpēc viens no šiem skaitļiem ir pāra, bet otrs — nepāra skaitlis. Vienīgais skaitļa $2^{2k+1}$ nepāra dalītājs ir skaitlis $1$, no kā secinām, ka $n-3=1$, t.i., $n=4$. Taču izliekta četrstūra diagonāļu skaits ir $2$, un $2$ nav skaitļa $4$ pakāpe ar veselu kāpinātāju. Iegūtā pretruna nozīmē, ka neeksistē skaitlis $k$ ar meklētajām īpašībām.

b) Katram izliektam piecstūrim ir tieši $5$ diagonāles.

c) Tā kā $n\geq 4$, tad $n-3\geq 1$, tātad $\frac12n\cdot(n-3)\geq \frac12n$. Tas nozīmē, ka diagonāļu skaits nav mazāks par pusi no virsotņu skaita.


# <lo-sample/> PL.OMJ.2014TEST.7_8.13

Pozitīvam veselam skaitlim $n$ piemīt īpašība, ka skaitlis $\sqrt{2+\sqrt{4+n}}$ ir naturāls. No tā izriet, ka skaitlis $n$

**(a)** dalās ar $2$;

**(b)** dalās ar $3$;

**(c)** ir lielāks nekā $\sqrt{2014}$.

<small>

* answer:N,T,T
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Apzīmēsim $k=\sqrt{2+\sqrt{4+n}}$. Pārveidojot šo vienādību, iegūstam pēc kārtas:
$$
k^2=2+\sqrt{4+n},
$$
$$
k^2-2=\sqrt{4+n},
$$
$$
k^4-4k^2+4=4+n,
$$
$$
k^2(k^2-4)=n,
$$
$$
k^2(k-2)(k+2)=n.
$$

b) Ja $k$ ir naturāls skaitlis, tad viens no skaitļiem $k-2$, $k$, $k+2$ dalās ar $3$. Patiešām, ja $k$, dalot ar $3$, dod atlikumu $1$, tad skaitlis $k+2$ dalās ar $3$, bet, ja $k$, dalot ar $3$, dod atlikumu $2$, tad skaitlis $k-2$ dalās ar $3$. Secinām, ka reizinājums $k^2(k-2)(k+2)$ ir skaitlis, kas dalās ar $3$, jebkuram naturālam skaitlim $k$.

c) Skaitlis $n=k^2(k-2)(k+2)$ ir pozitīvs, no kā izriet, ka $k\geq 3$. Tātad
$$
n=k^2(k-2)(k+2)\geq 3^2\cdot(3-2)(3+2)=45=\sqrt{2025}>\sqrt{2014}.
$$

a) Nepāra skaitlim $n=45$ skaitlis
$$
\sqrt{2+\sqrt{4+45}}=\sqrt{2+\sqrt{49}}=\sqrt{2+7}=\sqrt{9}=3
$$
ir naturāls.


# <lo-sample/> PL.OMJ.2014TEST.7_8.14

Skaitlis $\frac{2+\sqrt{6}}{3+\sqrt{6}}\cdot\frac{3+\sqrt{15}}{5+\sqrt{15}}\cdot\frac{5+\sqrt{10}}{2+\sqrt{10}}$ ir

**(a)** racionāls;

**(b)** lielāks nekā $1$;

**(c)** vienāds ar $\sqrt{30}$.

<small>

* answer:T,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

$$
\frac{2+\sqrt{6}}{3+\sqrt{6}}\cdot\frac{3+\sqrt{15}}{5+\sqrt{15}}\cdot\frac{5+\sqrt{10}}{2+\sqrt{10}}
=
\frac{\sqrt{2}(\sqrt{2}+\sqrt{3})}{\sqrt{3}(\sqrt{3}+\sqrt{2})}\cdot
\frac{\sqrt{3}(\sqrt{3}+\sqrt{5})}{\sqrt{5}(\sqrt{5}+\sqrt{3})}\cdot
\frac{\sqrt{5}(\sqrt{5}+\sqrt{2})}{\sqrt{2}(\sqrt{2}+\sqrt{5})}=1.
$$


# <lo-sample/> PL.OMJ.2014TEST.7_8.15

Piramīdu, kuras pamats ir izliekts $10$-stūris, šķēla ar plakni, šķēlumā iegūstot kādu daudzstūri. No tā izriet, ka

**(a)** šim daudzstūrim ir ne vairāk kā $10$ virsotņu;

**(b)** vismaz vienam no daudzskaldņiem, kuros sagriezta dotā piramīda, ir vairāk nekā $7$ virsotnes;

**(c)** vismaz viens no daudzskaldņiem, kuros sagriezta dotā piramīda, ir piramīda.

<small>

* answer:N,N,N
* questionType:QTY_DecideUniversal
* responseFormat:RSP_AnswerYesNo,RSP_AnswerYesNo,RSP_AnswerYesNo

</small>

## Atrisinājums

Aplūkosim regulāru piramīdu ar pamatu — regulāru desmitstūri $A_1A_2\ldots A_{10}$ — un virsotni $S$.

a) Šķelsim piramīdu ar plakni, kas iet caur šķautņu $A_1A_{10}$, $A_1A_2$ un $A_6S$ viduspunktiem (8. zīm.). Šī plakne krusto $11$ sākotnējās piramīdas šķautnes, tāpēc šķēlumā iegūstam kādu izliektu $11$-stūri.

c) Neviens no ķermeņiem, kas iegūti iepriekšējā punktā aprakstītajā šķēlumā, nav piramīda. Vienam no šiem ķermeņiem ir divas $11$-stūra skaldnes, bet jebkurai piramīdai ir ne vairāk kā viena skaldne, kas nav trijstūris. Otram no iegūtajiem ķermeņiem ir divas četrstūra skaldnes un viena vienpadsmitstūra skaldne, tāpēc arī tas nevar būt piramīda.

b) Šķelsim piramīdu ar plakni, kas iet caur virsotnēm $A_1$, $A_6$ un $S$ (9. zīm.). Tad katram no iegūtajiem ķermeņiem ir tieši $7$ virsotnes.

![](PL.OMJ.2014TEST.7_8.15.png)

8. zīm.

![](PL.OMJ.2014TEST.7_8.15A.png)

9. zīm.
