# <lo-sample/> WW.EGMO.2026.1

Lenta, kurios dydis yra $2026 \times 2026$ vadinama *bordiška*, jei bent vienas iš jos $2026^2$ vienetinių langelių yra nuspalvintas raudonai. Stačiakampis regionas, sudarytas iš lentos langelių, vadinamas *nelygiškai-stačiakampiu*, jei jo viduje yra nelyginis skaičius raudonų langelių. Raskite tokį didžiausią teigiamą sveiką skaičių $M$, kad, bet kokioje $2026 \times 2026$ bordiškoje lentoje, egzistuoja nelygiškai-stačiakampis regionas, kurį sudaro bent $M$ langelių.

*Pastaba:* Stačiakampio regiono kraštinės lygiagrečios lentos kraštinėms ir jam priklauso visi langeliai, esantys jo viduje.



# <lo-sample/> WW.EGMO.2026.2

Duotas teigiamas sveikasis skaičius $n$. Marija žaidžia žaidimą, kurio pradžioje ant lentos užrašytas skaičius $1$. Ji gali atlikti ėjimus kiek nori kartų. Vieno ėjimo metu, ji pasirenka tokį sveikąjį skaičių $j$, kad $1 \leq j \leq n$ ir pakeičia ant lentos parašytą skaičių $V$ į skaičių $j \cdot R\left(\frac{V}{j}\right)$. Čia $R(x)$ žymi artimiausią $x$ sveikąjį skaičių, o jei $x$ yra vienodai nutolęs nuo dviejų sveikųjų skaičių, apvalinama į didesniąją pusę. Pavyzdžiui, $R(1.3)=1$ ir $R(1.5)=R(1.8)=2$.

**(A)** Įrodykite, kad, bet kokiam duotam $n$, egzistuoja toks teigiamas sveikasis skaičius $B$, kad Marija niekada negali gauti skaičiaus, didesnio nei $B$, parašyto ant lentos.

**(B)** Bet kokiam duotam $n$, tegu $f(n)$ žymi didžiausią skaičių, kurį galima parašyti ant lentos po baigtinio skaičiaus ėjimų. Įrodykite, kad egzistuoja toks teigiamas sveikasis skaičius $N$, kad visiems $n \geq N$, skaičius $2026$ dalo $f(n)$.



# <lo-sample/> WW.EGMO.2026.3

Tegu $\mathbb{R}$ žymi visų realiųjų skaičių aibę. Raskite visas tokias funkcijas $f:\mathbb{R}\to\mathbb{R}$, kad visiems realiesiems skaičiams $x$, $y$ teisinga ši lygybė:

$$f((f(x)+f(y))^2)=(x+y)f(x+y).$$



# <lo-sample/> WW.EGMO.2026.4

Duota, kad $1 = a_1 \geq a_2 \geq a_3 \geq \cdots$ yra tokia begalinė realiųjų skaičių seka, kad $a_n = a_{2n} + a_{2n+1}$ visiems teigiamiems sveikiesiems $n$. Jei $r = 2026^{2026}$, įrodykite, kad

$$\frac{1}{r} \leq a_r \leq \frac{2}{r+1}.$$



# <lo-sample/> WW.EGMO.2026.5

Duotas smailusis trikampis $ABC$, kuriame $AC > AB$. Tegu $\omega$ yra apie jį apibrėžtas apskritimas, $O$ - to apskritimo centras. Taškas $K$ yra $\omega$ liestinių taškuose $B$ ir $C$ susikirtimo taškas. Apskritimas, apibrėžtas apie $ABK$, dar kartą kerta tiesę $BC$ taške $Z \ne B$. Taškas $L$ yra $KZ$ vidurio taškas. Taškas $X$ yra tiesių $KZ$ ir $AB$ susikirtimo taškas. Taškas $V$ yra ant apie $ABL$ apibrėžto apskritimo, toje pačioje $BC$ pusėje, kaip $A$ ir tiesė $OV$ statmena tiesei $KZ$. Įrodykite, kad tiesė $LV$ yra statmena tiesei $CX$.



# <lo-sample/> WW.EGMO.2026.6

Žinoma, kad $p$ yra pirminis skaičius, o $n$ yra teigiamas sveikasis, kuris nesidalina iš $p$. Skaičius $k$ yra $n$ teigiamų daliklių skaičius, o $1 = d_1 < d_2 < \cdots < d_k = n$ yra teigiami $n$ dalikliai. Kiekvienam $i = 1, 2, \ldots, k$, skaičius $c_i$ yra tokių teigiamų skaičiaus $d_i^2$ daliklių $\ell$, kad $d_i - \ell$ nesidalina iš $p$, skaičius. Įrodykite, kad

$$(p-1)(c_1+c_2+\cdots+c_k) \geq k^2.$$
