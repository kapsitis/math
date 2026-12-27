# <lo-sample/> LV.TST.2012.12.1

Ar $S(x)$ apzīmēsim skaitļa $x$ ciparu summu. 
Aprēķināt $S(S(S(2012^{2012})))$.

<small>

* topic:DivisibilityRulesForRemainders
* topic:NumTheoryInequalityMethod
* questionType:QTY_FindValue
* responseFormat:RSP_SolutionFull
* _questionType: QTY_FindValue
* _questionTypeSource: questionTypes2-v2/prompt-v1
* _questionTypeModel: gpt-5.5
* _domain: NT
* _domainSource: domains/prompt-v1
* _domainModel: gpt-6.1-terra

</small>


## Atrisinājums-1
**Apgalvojums 1 (Vispārināta dalāmības pazīme ar 9):**  
Katram naturālam $n$ ir spēkā sakarība
$$n \equiv S(n)\;(\operatorname{mod} 9)$$
($n$ ir kongruents ar savu ciparu summu $(\operatorname{mod} 9)$.)

Noskaidrosim, kādai kongruences klasei pieder $2012^{2012}$, jeb
kāds ir šī skaitļa atlikums, to dalot ar $9$. Iegūstam:  
$$2012^{2012} \equiv 5^{2012} \equiv 5^2 5^{2010} \equiv 25 \cdot (5^6)^{335} \equiv 25 \equiv 7 \pmod {9}$$
Izmantojām Eilera teorēmu: ja $\operatorname{gcd}(a,9) = 1$, tad $a^{\varphi(9)} \equiv 1\ \pmod {9}$,
kur $\varphi(9) = 6$ ir Eilera funkcijas vērtība.

Tā kā $2012^{2012} \equiv 7 \pmod 9$, tad arī $s_1 = S(2012^{2012})$, $s_2 = S(S(2012^{2012}))$
un $s_3 = S(S(S(2012^{2012})))$ ir kongruenti ar $7$ -- . Citiem vārdiem,
skaitlis $s_3 = S(S(S(2012^{2012})))$ dod atlikumu $7$, dalot ar $9$ jeb
$s_3$ ciparu summa dod atlikumu $7$, dalot ar $9$.
Pamatosim, ka $s_3 = S(S(S(2012^{2012})))$ vienāds ar $7$.

Lai par to pārliecinātos, izrakstīsim virkni apgalvojumu:

**Apgalvojums 2:**  
Mazākais naturālais skaitlis $n \equiv 7\ \pmod 9$, kam
$S(n) > 7$, ir $79$.  
*Pierādījums:* Izrakstām dažus mazākos naturālos skaitļus, kuri dod atlikumu $7$,
dalot ar $9$:  
$$7, 16, 25, 34, 43, 52, 61, 70, 79, \ldots$$
Viegli redzēt, ka $79$ ir pirmais skaitlis šajā virknē, kuram ciparu summa ir nevis $7$,
bet $16$. $\square$

**Apgalvojums 3:**  
Mazākais naturālais skaitlis $n \equiv 7\ \pmod 9$, kam
$S(S(n)) > 7$ ir $799999999$.  
*Pierādījums:* Jāatrod mazākais $n$, kuram $S(n) \equiv 7 \pmod 9$,
bet $S(n) > 7$. Saskaņā ar iepriekšējo apgalvojumu, mazākā ciparu summa $S(n)$ ar šādu
īpašību ir $79$. Mazākais ciparu skaits skaitlī, kura ciparu summa ir $79$ ir deviņi cipari.
Summu $79$ var iegūt divos veidos:
$79 = 9+9+9+9+9+9+9+9+7$ vai arī $79 = 9+9+9+9+9+9+9+8+8$. 
Mazākais deviņciparu skaitlis ir tas, kura pirmais cipars ir mazākais iespējamais,
t.i. "7".

Tā kā, skaitlim pieaugot par $1$, tā ciparu summa var palielināties ne vairāk kā par $1$,
nevarēs gadīties tā, ka mazākais naturālais skaitlis $n$
(kam $n \equiv 7\;(\operatorname{mod} 9)$ un $S(S(n)) > 7$)
būs ar ciparu summu, kas lielāka par $79$, jo ciparu summa $79$ tiks sasniegta pirms
lielākas ciparu summas. $\square$

**Apgalvojums 4:**   
Ir spēkā nevienādība $S(2012^{2012}) < 8 \cdot 10^8 - 1$.  
*Pierādījums:* Novērtēsim skaitli $2012^{2012}$ no augšas:
$$\begin{array}{l}
2012^{2012} < 2100^{2012} = 2100^2 2100^{2010} = 2100^2 (2100^3)^{670} = \\
= 441 \cdot 100^2 \cdot (9261 \cdot 10^6)^{670} < 441 \cdot 10^4 \cdot (10^{10})^{670} = \\
= 441 \cdot 10^4 \cdot 10^{6700} < 1000 \cdot 10^{6704} = 10^{6707}.\\
\end{array}$$
Esam ieguvuši, ka skaitļa $2012^{2012}$ decimālpierakstā ir ne vairāk kā $6707$ cipari,
jo šis skaitlis ir mazāks par $10^{6707}$. Tādēļ šī skaitļa ciparu summa
nevar pārsniegt $9 	\cdot 6707 = 60363$, jo neviens cipars nav lielāks par $9$.
Šis ciparu summas novērtējums ir daudz mazāks nekā $8 \cdot 10^8 - 1$. $\square$

* Saskaņā ar Apgalvojumu 3, $S(2012^{2012}) < 799999999$.
* Saskaņā ar Apgalvojumu 2, $S(S(2012^{2012})) < 79$.
* Saskaņā ar Apgalvojumu 1, $S(S(S(2012^{2012}))) = 7$.

*Atbilde.* $S(S(S(2012^{2012}))) = 7$.
