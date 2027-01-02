# <lo-sample/> WW.IMOSHL.2018.A1

Let $\mathbb{Q}_{>0}$ denote the set of all positive rational numbers. Determine all functions $f:\mathbb{Q}_{>0}\to\mathbb{Q}_{>0}$ satisfying

$$f\left(x^2f(y)^2\right)=f(x)^2f(y) \tag{*}$$

for all $x,y\in\mathbb{Q}_{>0}$.

<small>

* domain:Alg
* source:Switzerland
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=1$ for all $x\in\mathbb{Q}_{>0}$.

</small>

## Solution-1

**Answer:** $f(x)=1$ for all $x\in\mathbb{Q}_{>0}$.

Take any $a,b\in\mathbb{Q}_{>0}$. By substituting $x=f(a)$, $y=b$ and $x=f(b)$, $y=a$ into $(*)$ we get

$$f\bigl(f(a)\bigr)^2f(b)=f\bigl(f(a)^2f(b)^2\bigr)=f\bigl(f(b)\bigr)^2f(a),$$

which yields

$$\frac{f\bigl(f(a)\bigr)^2}{f(a)}=\frac{f\bigl(f(b)\bigr)^2}{f(b)}\qquad\text{for all }a,b\in\mathbb{Q}_{>0}.$$

In other words, this shows that there exists a constant $C\in\mathbb{Q}_{>0}$ such that $f\bigl(f(a)\bigr)^2=Cf(a)$, or

$$\left(\frac{f\bigl(f(a)\bigr)}{C}\right)^2=\frac{f(a)}{C}\qquad\text{for all }a\in\mathbb{Q}_{>0}. \tag{1}$$

Denote by $f^n(x)=\underbrace{f(f(\ldots f}_{n}(x))\ldots))$ the $n^{\text{th}}$ iteration of $f$. Equality $(1)$ yields

$$\frac{f(a)}{C}=\left(\frac{f^2(a)}{C}\right)^2=\left(\frac{f^3(a)}{C}\right)^4=\cdots=\left(\frac{f^{n+1}(a)}{C}\right)^{2^n}$$

for all positive integer $n$. So, $f(a)/C$ is the $2^n$-th power of a rational number for all positive integer $n$. This is impossible unless $f(a)/C=1$, since otherwise the exponent of some prime in the prime decomposition of $f(a)/C$ is not divisible by sufficiently large powers of $2$. Therefore, $f(a)=C$ for all $a\in\mathbb{Q}_{>0}$.

Finally, after substituting $f\equiv C$ into $(*)$ we get $C=C^3$, whence $C=1$. So $f(x)\equiv 1$ is the unique function satisfying $(*)$.

### Comment 1

There are several variations of the solution above. For instance, one may start with finding $f(1)=1$. To do this, let $d=f(1)$. By substituting $x=y=1$ and $x=d^2$, $y=1$ into $(*)$ we get $f(d^2)=d^3$ and $f(d^6)=f(d^2)^2\cdot d=d^7$. By substituting now $x=1$, $y=d^2$ we obtain $f(d^6)=d^2\cdot d^3=d^5$. Therefore, $d^7=f(d^6)=d^5$, whence $d=1$.

After that, the rest of the solution simplifies a bit, since we already know that $C=\frac{f(f(1))^2}{f(1)}=1$. Hence equation $(1)$ becomes merely $f(f(a))^2=f(a)$, which yields $f(a)=1$ in a similar manner.

### Comment 2

There exist nonconstant functions $f:\mathbb{R}^+\to\mathbb{R}^+$ satisfying $(*)$ for all real $x,y>0$ — e.g., $f(x)=\sqrt{x}$.



# <lo-sample/> WW.IMOSHL.2018.A2

Find all positive integers $n \geqslant 3$ for which there exist real numbers $a_1,a_2,\ldots,a_n$, $a_{n+1}=a_1$, $a_{n+2}=a_2$ such that

$$a_i a_{i+1}+1=a_{i+2}$$

for all $i=1,2,\ldots,n$.

<small>

* domain:Alg
* source:Slovakia
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$n$ can be any multiple of $3$.

</small>

## Solution-1

**Answer:** $n$ can be any multiple of $3$.

For the sake of convenience, extend the sequence $a_1,\ldots,a_{n+2}$ to an infinite periodic sequence with period $n$. ($n$ is not necessarily the shortest period.)

If $n$ is divisible by $3$, then $(a_1,a_2,\ldots)=(-1,-1,2,-1,-1,2,\ldots)$ is an obvious solution.

We will show that in every periodic sequence satisfying the recurrence, each positive term is followed by two negative values, and after them the next number is positive again. From this, it follows that $n$ is divisible by $3$.

If the sequence contains two consecutive positive numbers $a_i,a_{i+1}$, then $a_{i+2}=a_i a_{i+1}+1>1$, so the next value is positive as well; by induction, all numbers are positive and greater than $1$. But then $a_{i+2}=a_i a_{i+1}+1\geqslant 1\cdot a_{i+1}+1>a_{i+1}$ for every index $i$, which is impossible: our sequence is periodic, so it cannot increase everywhere.

If the number $0$ occurs in the sequence, $a_i=0$ for some index $i$, then it follows that $a_{i+1}=a_{i-1}a_i+1$ and $a_{i+2}=a_i a_{i+1}+1$ are two consecutive positive elements in the sequences and we get the same contradiction again.

Notice that after any two consecutive negative numbers the next one must be positive: if $a_i<0$ and $a_{i+1}<0$, then $a_{i+2}=a_1a_{i+1}+1>1>0$. Hence, the positive and negative numbers follow each other in such a way that each positive term is followed by one or two negative values and then comes the next positive term.

Consider the case when the positive and negative values alternate. So, if $a_i$ is a negative value then $a_{i+1}$ is positive, $a_{i+2}$ is negative and $a_{i+3}$ is positive again.

Notice that $a_i a_{i+1}+1=a_{i+2}<0<a_{i+3}=a_{i+1}a_{i+2}+1$; by $a_{i+1}>0$ we conclude $a_i<a_{i+2}$. Hence, the negative values form an infinite increasing subsequence, $a_i<a_{i+2}<a_{i+4}<\ldots$, which is not possible, because the sequence is periodic.

The only case left is when there are consecutive negative numbers in the sequence. Suppose that $a_i$ and $a_{i+1}$ are negative; then $a_{i+2}=a_i a_{i+1}+1>1$. The number $a_{i+3}$ must be negative. We show that $a_{i+4}$ also must be negative.

Notice that $a_{i+3}$ is negative and $a_{i+4}=a_{i+2}a_{i+3}+1<1<a_i a_{i+1}+1=a_{i+2}$, so

$$a_{i+5}-a_{i+4}=(a_{i+3}a_{i+4}+1)-(a_{i+2}a_{i+3}+1)=a_{i+3}(a_{i+4}-a_{i+2})>0,$$

therefore $a_{i+5}>a_{i+4}$. Since at most one of $a_{i+4}$ and $a_{i+5}$ can be positive, that means that $a_{i+4}$ must be negative.

Now $a_{i+3}$ and $a_{i+4}$ are negative and $a_{i+5}$ is positive; so after two negative and a positive terms, the next three terms repeat the same pattern. That completes the solution.


## Solution-2

**Answer:** $n$ can be any multiple of $3$.

We prove that the shortest period of the sequence must be $3$. Then it follows that $n$ must be divisible by $3$.

Notice that the equation $x^2+1=x$ has no real root, so the numbers $a_1,\ldots,a_n$ cannot be all equal, hence the shortest period of the sequence cannot be $1$.

By applying the recurrence relation for $i$ and $i+1$,

$$\begin{aligned}
(a_{i+2}-1)a_{i+2}&=a_i a_{i+1}a_{i+2}=a_i(a_{i+3}-1),\quad\text{so}\\
a_{i+2}^2-a_i a_{i+3}&=a_{i+2}-a_i.
\end{aligned}$$

By summing over $i=1,2,\ldots,n$, we get

$$\sum_{i=1}^{n}(a_i-a_{i+3})^2=0.$$

That proves that $a_i=a_{i+3}$ for every index $i$, so the sequence $a_1,a_2,\ldots$ is indeed periodic with period $3$. The shortest period cannot be $1$, so it must be $3$; therefore, $n$ is divisible by $3$.

### Comment

By solving the system of equations $ab+1=c$, $bc+1=a$, $ca+1=b$, it can be seen that the pattern $(-1,-1,2)$ is repeated in all sequences satisfying the problem conditions.



# <lo-sample/> WW.IMOSHL.2018.A3

Given any set $S$ of positive integers, show that at least one of the following two assertions holds:

(1) There exist distinct finite subsets $F$ and $G$ of $S$ such that $\sum_{x\in F}1/x=\sum_{x\in G}1/x$;

(2) There exists a positive rational number $r<1$ such that $\sum_{x\in F}1/x\ne r$ for all finite subsets $F$ of $S$.

<small>

* domain:Alg
* source:Luxembourg
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Argue indirectly. Agree, as usual, that the empty sum is $0$ to consider rationals in $[0,1)$; adjoining $0$ causes no harm, since $\sum_{x\in F}1/x=0$ for no nonempty finite subset $F$ of $S$. For every rational $r$ in $[0,1)$, let $F_r$ be the unique finite subset of $S$ such that $\sum_{x\in F_r}1/x=r$. The argument hinges on the lemma below.

*Lemma.* If $x$ is a member of $S$ and $q$ and $r$ are rationals in $[0,1)$ such that $q-r=1/x$, then $x$ is a member of $F_q$ if and only if it is not one of $F_r$.

*Proof.* If $x$ is a member of $F_q$, then

$$\sum_{y\in F_q\setminus\{x\}}\frac1y=\sum_{y\in F_q}\frac1y-\frac1x=q-\frac1x=r=\sum_{y\in F_r}\frac1y,$$

so $F_r=F_q\setminus\{x\}$, and $x$ is not a member of $F_r$. Conversely, if $x$ is not a member of $F_r$, then

$$\sum_{y\in F_r\cup\{x\}}\frac1y=\sum_{y\in F_r}\frac1y+\frac1x=r+\frac1x=q=\sum_{y\in F_q}\frac1y,$$

so $F_q=F_r\cup\{x\}$, and $x$ is a member of $F_q$.

Consider now an element $x$ of $S$ and a positive rational $r<1$. Let $n=\lfloor rx\rfloor$ and consider the sets $F_{r-k/x}$, $k=0,\ldots,n$. Since $0\leqslant r-n/x<1/x$, the set $F_{r-n/x}$ does not contain $x$, and a repeated application of the lemma shows that the $F_{r-(n-2k)/x}$ do not contain $x$, whereas the $F_{r-(n-2k-1)/x}$ do. Consequently, $x$ is a member of $F_r$ if and only if $n$ is odd.

Finally, consider $F_{2/3}$. By the preceding, $\lfloor 2x/3\rfloor$ is odd for each $x$ in $F_{2/3}$, so $2x/3$ is not integral. Since $F_{2/3}$ is finite, there exists a positive rational $\varepsilon$ such that $\lfloor(2/3-\varepsilon)x\rfloor=\lfloor 2x/3\rfloor$ for all $x$ in $F_{2/3}$. This implies that $F_{2/3}$ is a subset of $F_{2/3-\varepsilon}$ which is impossible.

### Comment

The solution above can be adapted to show that the problem statement still holds, if the condition $r<1$ in **(2)** is replaced with $r<\delta$, for an arbitrary positive $\delta$. This yields that, if $S$ does not satisfy **(1)**, then there exist *infinitely many* positive rational numbers $r<1$ such that $\sum_{x\in F}1/x\ne r$ for all finite subsets $F$ of $S$.


## Solution-2

A finite $S$ clearly satisfies **(2)**, so let $S$ be infinite. If $S$ fails both conditions, so does $S\setminus\{1\}$. We may and will therefore assume that $S$ consists of integers greater than $1$. Label the elements of $S$ increasingly $x_1<x_2<\cdots$, where $x_1\geqslant 2$.

We first show that $S$ satisfies **(2)** if $x_{n+1}\geqslant 2x_n$ for all $n$. In this case, $x_n\geqslant 2^{n-1}x_1$ for all $n$, so

$$s=\sum_{n\geqslant 1}\frac1{x_n}\leqslant\sum_{n\geqslant 1}\frac1{2^{n-1}x_1}=\frac2{x_1}.$$

If $x_1\geqslant 3$, or $x_1=2$ and $x_{n+1}>2x_n$ for some $n$, then $\sum_{x\in F}1/x<s<1$ for every finite subset $F$ of $S$, so $S$ satisfies **(2)**; and if $x_1=2$ and $x_{n+1}=2x_n$ for all $n$, that is, $x_n=2^n$ for all $n$, then every finite subset $F$ of $S$ consists of powers of $2$, so $\sum_{x\in F}1/x\ne 1/3$ and again $S$ satisfies **(2)**.

Finally, we deal with the case where $x_{n+1}<2x_n$ for some $n$. Consider the positive rational $r=1/x_n-1/x_{n+1}<1/x_{n+1}$. If $r=\sum_{x\in F}1/x$ for no finite subset $F$ of $S$, then $S$ satisfies **(2)**.

We now assume that $r=\sum_{x\in F_0}1/x$ for some finite subset $F_0$ of $S$, and show that $S$ satisfies $(1)$. Since $\sum_{x\in F_0}1/x=r<1/x_{n+1}$, it follows that $x_{n+1}$ is not a member of $F_0$, so

$$\sum_{x\in F_0\cup\{x_{n+1}\}}\frac{1}{x}=\sum_{x\in F_0}\frac{1}{x}+\frac{1}{x_{n+1}}=r+\frac{1}{x_{n+1}}=\frac{1}{x_n}.$$

Consequently, $F=F_0\cup\{x_{n+1}\}$ and $G=\{x_n\}$ are distinct finite subsets of $S$ such that $\sum_{x\in F}1/x=\sum_{x\in G}1/x$, and $S$ satisfies $(1)$.



# <lo-sample/> WW.IMOSHL.2018.A4

Let $a_0,a_1,a_2,\ldots$ be a sequence of real numbers such that $a_0=0$, $a_1=1$, and for every $n\geqslant 2$ there exists $1\leqslant k\leqslant n$ satisfying

$$a_n=\frac{a_{n-1}+\cdots+a_{n-k}}{k}.$$

Find the maximal possible value of $a_{2018}-a_{2017}$.

<small>

* domain:Alg
* source:Belgium
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:The maximal value is $\frac{2016}{2017^2}$.

</small>

## Solution-1

**Answer:** The maximal value is $\frac{2016}{2017^2}$.

The claimed maximal value is achieved at

$$\begin{aligned}
a_1=a_2=\cdots=a_{2016}&=1,\quad a_{2017}=\frac{a_{2016}+\cdots+a_0}{2017}=1-\frac{1}{2017},\\
a_{2018}&=\frac{a_{2017}+\cdots+a_1}{2017}=1-\frac{1}{2017^2}.
\end{aligned}$$

Now we need to show that this value is optimal. For brevity, we use the notation

$$S(n,k)=a_{n-1}+a_{n-2}+\cdots+a_{n-k}\quad\text{for nonnegative integers }k\leqslant n.$$

In particular, $S(n,0)=0$ and $S(n,1)=a_{n-1}$. In these terms, for every integer $n\geqslant 2$ there exists a positive integer $k\leqslant n$ such that $a_n=S(n,k)/k$.

For every integer $n\geqslant 1$ we define

$$M_n=\max_{1\leqslant k\leqslant n}\frac{S(n,k)}{k},\qquad m_n=\min_{1\leqslant k\leqslant n}\frac{S(n,k)}{k},\quad\text{and}\quad\Delta_n=M_n-m_n\geqslant 0.$$

By definition, $a_n\in[m_n,M_n]$ for all $n\geqslant 2$; on the other hand, $a_{n-1}=S(n,1)/1\in[m_n,M_n]$. Therefore,

$$a_{2018}-a_{2017}\leqslant M_{2018}-m_{2018}=\Delta_{2018},$$

and we are interested in an upper bound for $\Delta_{2018}$.

Also by definition, for any $0<k\leqslant n$ we have $km_n\leqslant S(n,k)\leqslant kM_n$; notice that these inequalities are also valid for $k=0$.

**Claim 1.** For every $n>2$, we have $\Delta_n\leqslant\frac{n-1}{n}\Delta_{n-1}$.

*Proof.* Choose positive integers $k,\ell\leqslant n$ such that $M_n=S(n,k)/k$ and $m_n=S(n,\ell)/\ell$. We have $S(n,k)=a_{n-1}+S(n-1,k-1)$, so

$$k(M_n-a_{n-1})=S(n,k)-ka_{n-1}=S(n-1,k-1)-(k-1)a_{n-1}\leqslant(k-1)(M_{n-1}-a_{n-1}),$$

since $S(n-1,k-1)\leqslant(k-1)M_{n-1}$. Similarly, we get

$$\ell(a_{n-1}-m_n)=(\ell-1)a_{n-1}-S(n-1,\ell-1)\leqslant(\ell-1)(a_{n-1}-m_{n-1}).$$

Since $m_{n-1}\leqslant a_{n-1}\leqslant M_{n-1}$ and $k,\ell\leqslant n$, the obtained inequalities yield

$$\begin{aligned}
M_n-a_{n-1}&\leqslant\frac{k-1}{k}(M_{n-1}-a_{n-1})\leqslant\frac{n-1}{n}(M_{n-1}-a_{n-1})\quad\text{and}\\
a_{n-1}-m_n&\leqslant\frac{\ell-1}{\ell}(a_{n-1}-m_{n-1})\leqslant\frac{n-1}{n}(a_{n-1}-m_{n-1}).
\end{aligned}$$

Therefore,

$$\Delta_n=(M_n-a_{n-1})+(a_{n-1}-m_n)\leqslant\frac{n-1}{n}\bigl((M_{n-1}-a_{n-1})+(a_{n-1}-m_{n-1})\bigr)=\frac{n-1}{n}\Delta_{n-1}.$$

Back to the problem, if $a_n=1$ for all $n\leqslant 2017$, then $a_{2018}\leqslant 1$ and hence $a_{2018}-a_{2017}\leqslant 0$. Otherwise, let $2\leqslant q\leqslant 2017$ be the minimal index with $a_q<1$. We have $S(q,i)=i$ for all $i=1,2,\ldots,q-1$, while $S(q,q)=q-1$. Therefore, $a_q<1$ yields $a_q=S(q,q)/q=1-\frac1q$.

Now we have $S(q+1,i)=i-\frac1q$ for $i=1,2,\ldots,q$, and $S(q+1,q+1)=q-\frac1q$. This gives us

$$m_{q+1}=\frac{S(q+1,1)}1=\frac{S(q+1,q+1)}{q+1}=\frac{q-1}{q}\quad\text{and}\quad M_{q+1}=\frac{S(q+1,q)}q=\frac{q^2-1}{q^2},$$

so $\Delta_{q+1}=M_{q+1}-m_{q+1}=(q-1)/q^2$. Denoting $N=2017\geqslant q$ and using Claim 1 for $n=q+2,q+3,\ldots,N+1$ we finally obtain

$$\Delta_{N+1}\leqslant\frac{q-1}{q^2}\cdot\frac{q+1}{q+2}\cdot\frac{q+2}{q+3}\cdots\frac{N}{N+1}=\frac1{N+1}\left(1-\frac1{q^2}\right)\leqslant\frac1{N+1}\left(1-\frac1{N^2}\right)=\frac{N-1}{N^2},$$

as required.

### Comment 1

One may check that the maximal value of $a_{2018}-a_{2017}$ is attained at the unique sequence, which is presented in the solution above.

### Comment 2

An easier question would be to determine the maximal value of $|a_{2018}-a_{2017}|$. In this version, the answer $\frac1{2018}$ is achieved at

$$a_1=a_2=\cdots=a_{2017}=1,\quad a_{2018}=\frac{a_{2017}+\cdots+a_0}{2018}=1-\frac1{2018}.$$

To prove that this value is optimal, it suffices to notice that $\Delta_2=\frac12$ and to apply Claim 1 obtaining

$$|a_{2018}-a_{2017}|\leqslant\Delta_{2018}\leqslant\frac12\cdot\frac23\cdots\frac{2017}{2018}=\frac1{2018}.$$


## Solution-2

**Answer:** The maximal value is $\frac{2016}{2017^2}$.

We present a different proof of the estimate $a_{2018}-a_{2017}\leqslant\frac{2016}{2017^2}$. We keep the same notations of $S(n,k)$, $m_n$ and $M_n$ from the previous solution.

Notice that $S(n,n)=S(n,n-1)$, as $a_0=0$. Also notice that for $0\leqslant k\leqslant\ell\leqslant n$ we have $S(n,\ell)=S(n,k)+S(n-k,\ell-k)$.

*Claim 2.* For every positive integer $n$, we have $m_n\leqslant m_{n+1}$ and $M_{n+1}\leqslant M_n$, so the segment $[m_{n+1},M_{n+1}]$ is contained in $[m_n,M_n]$.

*Proof.* Choose a positive integer $k\leqslant n+1$ such that $m_{n+1}=S(n+1,k)/k$. Then we have

$$km_{n+1}=S(n+1,k)=a_n+S(n,k-1)\geqslant m_n+(k-1)m_n=km_n,$$

which establishes the first inequality in the Claim. The proof of the second inequality is similar.

*Claim 3.* For every positive integers $k\geqslant n$, we have $m_n\leqslant a_k\leqslant M_n$.

*Proof.* By Claim 2, we have $[m_k,M_k]\subseteq[m_{k-1},M_{k-1}]\subseteq\cdots\subseteq[m_n,M_n]$. Since $a_k\in[m_k,M_k]$, the claim follows.

**Claim 4.** For every integer $n\geqslant 2$, we have $M_n=S(n,n-1)/(n-1)$ and $m_n=S(n,n)/n$.

*Proof.* We use induction on $n$. The base case $n=2$ is routine. To perform the induction step, we need to prove the inequalities

$$\frac{S(n,n)}{n}\leqslant\frac{S(n,k)}{k}\qquad\text{and}\qquad\frac{S(n,k)}{k}\leqslant\frac{S(n,n-1)}{n-1}\tag{1}$$

for every positive integer $k\leqslant n$. Clearly, these inequalities hold for $k=n$ and $k=n-1$, as $S(n,n)=S(n,n-1)>0$. In the sequel, we assume that $k<n-1$.

Now the first inequality in $(1)$ rewrites as $nS(n,k)\geqslant kS(n,n)=k\bigl(S(n,k)+S(n-k,n-k)\bigr)$, or, cancelling the terms occurring on both parts, as

$$(n-k)S(n,k)\geqslant kS(n-k,n-k)\iff S(n,k)\geqslant k\cdot\frac{S(n-k,n-k)}{n-k}.$$

By the induction hypothesis, we have $S(n-k,n-k)/(n-k)=m_{n-k}$. By Claim $3$, we get $a_{n-i}\geqslant m_{n-k}$ for all $i=1,2,\ldots,k$. Summing these $k$ inequalities we obtain

$$S(n,k)\geqslant km_{n-k}=k\cdot\frac{S(n-k,n-k)}{n-k},$$

as required.

The second inequality in $(1)$ is proved similarly. Indeed, this inequality is equivalent to

$$\begin{aligned}
(n-1)S(n,k)\leqslant kS(n,n-1)&\iff (n-k-1)S(n,k)\leqslant kS(n-k,n-k-1)\\
&\iff S(n,k)\leqslant k\cdot\frac{S(n-k,n-k-1)}{n-k-1}=kM_{n-k};
\end{aligned}$$

the last inequality follows again from Claim $3$, as each term in $S(n,k)$ is at most $M_{n-k}$.

Now we can prove the required estimate for $a_{2018}-a_{2017}$. Set $N=2017$. By Claim $4$,

$$\begin{aligned}
a_{N+1}-a_N&\leqslant M_{N+1}-a_N=\frac{S(N+1,N)}{N}-a_N=\frac{a_N+S(N,N-1)}{N}-a_N\\
&=\frac{S(N,N-1)}{N}-\frac{N-1}{N}\cdot a_N.
\end{aligned}$$

On the other hand, the same Claim yields

$$a_N\geqslant m_N=\frac{S(N,N)}{N}=\frac{S(N,N-1)}{N}.$$

Noticing that each term in $S(N,N-1)$ is at most $1$, so $S(N,N-1)\leqslant N-1$, we finally obtain

$$a_{N+1}-a_N\leqslant\frac{S(N,N-1)}{N}-\frac{N-1}{N}\cdot\frac{S(N,N-1)}{N}=\frac{S(N,N-1)}{N^2}\leqslant\frac{N-1}{N^2}.$$

### Comment 1

Claim $1$ in Solution $1$ can be deduced from Claims $2$ and $4$ in Solution $2$.

By Claim $4$ we have $M_n=\frac{S(n,n-1)}{n-1}$ and $m_n=\frac{S(n,n)}{n}=\frac{S(n,n-1)}{n}$. It follows that $\Delta_n=M_n-m_n=\frac{S(n,n-1)}{(n-1)n}$ and so $M_n=n\Delta_n$ and $m_n=(n-1)\Delta_n$.

Similarly, $M_{n-1}=(n-1)\Delta_{n-1}$ and $m_{n-1}=(n-2)\Delta_{n-1}$. Then the inequalities $m_{n-1}\leqslant m_n$ and $M_n\leqslant M_{n-1}$ from Claim $2$ write as $(n-2)\Delta_{n-1}\leqslant(n-1)\Delta_n$ and $n\Delta_n\leqslant(n-1)\Delta_{n-1}$. Hence we have the double inequality

$$\frac{n-2}{n-1}\Delta_{n-1}\leqslant\Delta_n\leqslant\frac{n-1}{n}\Delta_{n-1}.$$

### Comment 2

Both solutions above discuss the properties of an arbitrary sequence satisfying the problem conditions. Instead, one may investigate only an *optimal* sequence which maximises the value of $a_{2018}-a_{2017}$. Here we present an observation which allows to simplify such investigation — for instance, the proofs of Claim 1 in Solution 1 and Claim 4 in Solution 2.

The sequence $(a_n)$ is uniquely determined by choosing, for every $n\geqslant 2$, a positive integer $k(n)\leqslant n$ such that $a_n=S(n,k(n))/k(n)$. Take an arbitrary $2\leqslant n_0\leqslant 2018$, and assume that all such integers $k(n)$, for $n\ne n_0$, are fixed. Then, for every $n$, the value of $a_n$ is a linear function in $a_{n_0}$ (whose possible values constitute some discrete subset of $[m_{n_0},M_{n_0}]$ containing both endpoints). Hence, $a_{2018}-a_{2017}$ is also a linear function in $a_{n_0}$, so it attains its maximal value at one of the endpoints of the segment $[m_{n_0},M_{n_0}]$.

This shows that, while dealing with an optimal sequence, we may assume $a_n\in\{m_n,M_n\}$ for all $2\leqslant n\leqslant 2018$. Now one can easily see that, if $a_n=m_n$, then $m_{n+1}=m_n$ and $M_{n+1}\leqslant\frac{m_n+nM_n}{n+1}$; similar estimates hold in the case $a_n=M_n$. This already establishes Claim 1, and simplifies the inductive proof of Claim 4, both applied to an optimal sequence.



# <lo-sample/> WW.IMOSHL.2018.A5

Determine all functions $f:(0,\infty)\to\mathbb R$ satisfying

$$\left(x+\frac1x\right)f(y)=f(xy)+f\left(\frac yx\right) \tag{1}$$

for all $x,y>0$.

<small>

* domain:Alg
* source:South Korea
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$f(x)=C_1x+\dfrac{C_2}{x}$ with arbitrary constants $C_1$ and $C_2$.

</small>

## Solution-1

**Answer:** $f(x)=C_1x+\dfrac{C_2}{x}$ with arbitrary constants $C_1$ and $C_2$.

Fix a real number $a>1$, and take a new variable $t$. For the values $f(t)$, $f(t^2)$, $f(at)$ and $f(a^2t^2)$, the relation $(1)$ provides a system of linear equations:

$$x=y=t:\qquad \left(t+\frac1t\right)f(t)=f(t^2)+f(1) \tag{2a}$$

$$x=\frac ta,\ y=at:\qquad \left(\frac ta+\frac at\right)f(at)=f(t^2)+f(a^2) \tag{2b}$$

$$x=a^2t,\ y=t:\qquad \left(a^2t+\frac1{a^2t}\right)f(t)=f(a^2t^2)+f\left(\frac1{a^2}\right) \tag{2c}$$

$$x=y=at:\qquad \left(at+\frac1{at}\right)f(at)=f(a^2t^2)+f(1) \tag{2d}$$

In order to eliminate $f(t^2)$, take the difference of $(2a)$ and $(2b)$; from $(2c)$ and $(2d)$ eliminate $f(a^2t^2)$; then by taking a linear combination, eliminate $f(at)$ as well:

$$\begin{aligned}
\left(t+\frac1t\right)f(t)-\left(\frac ta+\frac at\right)f(at)&=f(1)-f(a^2)\quad\text{and}\\
\left(a^2t+\frac1{a^2t}\right)f(t)-\left(at+\frac1{at}\right)f(at)&=f(1/a^2)-f(1),\quad\text{so}
\end{aligned}$$

$$\begin{aligned}
&\left(\left(at+\frac1{at}\right)\left(t+\frac1t\right)-\left(\frac ta+\frac at\right)\left(a^2t+\frac1{a^2t}\right)\right)f(t)\\
&\qquad=\left(at+\frac1{at}\right)(f(1)-f(a^2))-\left(\frac ta+\frac at\right)(f(1/a^2)-f(1)).
\end{aligned}$$

Notice that on the left-hand side, the coefficient of $f(t)$ is nonzero and does not depend on $t$:

$$\left(at+\frac1{at}\right)\left(t+\frac1t\right)-\left(\frac ta+\frac at\right)\left(a^2t+\frac1{a^2t}\right)=a+\frac1a-\left(a^3+\frac1{a^3}\right)<0.$$

After dividing by this fixed number, we get

$$f(t)=C_1t+\frac{C_2}{t} \tag{3}$$

where the numbers $C_1$ and $C_2$ are expressed in terms of $a$, $f(1)$, $f(a^2)$ and $f(1/a^2)$, and they do not depend on $t$.

The functions of the form $(3)$ satisfy the equation:

$$\left(x+\frac1x\right)f(y)=\left(x+\frac1x\right)\left(C_1y+\frac{C_2}{y}\right)=\left(C_1xy+\frac{C_2}{xy}\right)+\left(C_1\frac yx+C_2\frac xy\right)=f(xy)+f\left(\frac yx\right).$$


## Solution-2

**Answer:** $f(x)=C_1x+\dfrac{C_2}{x}$ with arbitrary constants $C_1$ and $C_2$.

We start with an observation. If we substitute $x=a\ne 1$ and $y=a^n$ in (1), we obtain

$$f(a^{n+1})-\left(a+\frac1a\right)f(a^n)+f(a^{n-1})=0.$$

For the sequence $z_n=a^n$, this is a homogeneous linear recurrence of the second order, and its characteristic polynomial is $t^2-\left(a+\frac1a\right)t+1=(t-a)(t-\frac1a)$ with two distinct nonzero roots, namely $a$ and $1/a$. As is well-known, the general solution is $z_n=C_1a^n+C_2(1/a)^n$ where the index $n$ can be as well positive as negative. Of course, the numbers $C_1$ and $C_2$ may depend of the choice of $a$, so in fact we have two functions, $C_1$ and $C_2$, such that

$$f(a^n)=C_1(a)\cdot a^n+\frac{C_2(a)}{a^n}\quad\text{for every }a\ne 1\text{ and every integer }n. \tag{4}$$

The relation (4) can be easily extended to rational values of $n$, so we may conjecture that $C_1$ and $C_2$ are constants, and whence $f(t)=C_1t+\frac{C_2}{t}$. As it was seen in the previous solution, such functions indeed satisfy (1).

The equation (1) is linear in $f$; so if some functions $f_1$ and $f_2$ satisfy (1) and $c_1,c_2$ are real numbers, then $c_1f_1(x)+c_2f_2(x)$ is also a solution of (1). In order to make our formulas simpler, define

$$f_0(x)=f(x)-f(1)\cdot x.$$

This function is another one satisfying (1) and the extra constraint $f_0(1)=0$. Repeating the same argument on linear recurrences, we can write $f_0(a)=K(a)a^n+\frac{L(a)}{a^n}$ with some functions $K$ and $L$. By substituting $n=0$, we can see that $K(a)+L(a)=f_0(1)=0$ for every $a$. Hence,

$$f_0(a^n)=K(a)\left(a^n-\frac1{a^n}\right).$$

Now take two numbers $a>b>1$ arbitrarily and substitute $x=(a/b)^n$ and $y=(ab)^n$ in (1):

$$\left(\frac{a^n}{b^n}+\frac{b^n}{a^n}\right)f_0((ab)^n)=f_0(a^{2n})+f_0(b^{2n}),\quad\text{so}$$

$$\left(\frac{a^n}{b^n}+\frac{b^n}{a^n}\right)K(ab)\left((ab)^n-\frac1{(ab)^n}\right)=K(a)\left(a^{2n}-\frac1{a^{2n}}\right)+K(b)\left(b^{2n}-\frac1{b^{2n}}\right),\quad\text{or equivalently}$$

$$K(ab)\left(a^{2n}-\frac1{a^{2n}}+b^{2n}-\frac1{b^{2n}}\right)=K(a)\left(a^{2n}-\frac1{a^{2n}}\right)+K(b)\left(b^{2n}-\frac1{b^{2n}}\right). \tag{5}$$

By dividing (5) by $a^{2n}$ and then taking limit with $n\to+\infty$ we get $K(ab)=K(a)$. Then (5) reduces to $K(a)=K(b)$. Hence, $K(a)=K(b)$ for all $a>b>1$.

Fix $a>1$. For every $x>0$ there is some $b$ and an integer $n$ such that $1<b<a$ and $x=b^n$. Then

$$f_0(x)=f_0(b^n)=K(b)\left(b^n-\frac1{b^n}\right)=K(a)\left(x-\frac1x\right).$$

Hence, we have $f(x)=f_0(x)+f(1)x=C_1x+\frac{C_2}{x}$ with $C_1=K(a)+f(1)$ and $C_2=-K(a)$.

### Comment

After establishing (5), there are several variants of finishing the solution. For example, instead of taking a limit, we can obtain a system of linear equations for $K(a)$, $K(b)$ and $K(ab)$ by substituting two positive integers $n$ in (5), say $n=1$ and $n=2$. This approach leads to a similar ending as in the first solution.

Optionally, we define another function $f_1(x)=f_0(x)-C\left(x-\frac1x\right)$ and prescribe $K(c)=0$ for another fixed $c$. Then we can choose $ab=c$ and decrease the number of terms in (5).



# <lo-sample/> WW.IMOSHL.2018.A6

Let $m,n \geqslant 2$ be integers. Let $f(x_1,\ldots,x_n)$ be a polynomial with real coefficients such that

$$f(x_1,\ldots,x_n)=\left\lfloor\frac{x_1+\ldots+x_n}{m}\right\rfloor \quad \text{for every } x_1,\ldots,x_n\in\{0,1,\ldots,m-1\}.$$

Prove that the total degree of $f$ is at least $n$.

<small>

* domain:Alg
* source:Brazil
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We transform the problem to a single variable question by the following

*Lemma.* Let $a_1,\ldots,a_n$ be nonnegative integers and let $G(x)$ be a nonzero polynomial with $\deg G\leqslant a_1+\ldots+a_n$. Suppose that some polynomial $F(x_1,\ldots,x_n)$ satisfies

$$F(x_1,\ldots,x_n)=G(x_1+\ldots+x_n)\quad\text{for }(x_1,\ldots,x_n)\in\{0,1,\ldots,a_1\}\times\ldots\times\{0,1,\ldots,a_n\}.$$

Then $F$ cannot be the zero polynomial, and $\deg F\geqslant\deg G$.

For proving the lemma, we will use *forward differences* of polynomials. If $p(x)$ is a polynomial with a single variable, then define $(\Delta p)(x)=p(x+1)-p(x)$. It is well-known that if $p$ is a nonconstant polynomial then $\deg\Delta p=\deg p-1$.

If $p(x_1,\ldots,x_n)$ is a polynomial with $n$ variables and $1\leqslant k\leqslant n$ then let

$$(\Delta_k p)(x_1,\ldots,x_n)=p(x_1,\ldots,x_{k-1},x_k+1,x_{k+1},\ldots,x_n)-p(x_1,\ldots,x_n).$$

It is also well-known that either $\Delta_k p$ is the zero polynomial or $\deg(\Delta_k p)\leqslant\deg p-1$.

*Proof of the lemma.* We apply induction on the degree of $G$. If $G$ is a constant polynomial then we have $F(0,\ldots,0)=G(0)\ne 0$, so $F$ cannot be the zero polynomial.

Suppose that $\deg G\geqslant 1$ and the lemma holds true for lower degrees. Since $a_1+\ldots+a_n\geqslant\deg G>0$, at least one of $a_1,\ldots,a_n$ is positive; without loss of generality suppose $a_1\geqslant 1$.

Consider the polynomials $F_1=\Delta_1F$ and $G_1=\Delta G$. On the grid $\{0,\ldots,a_1-1\}\times\{0,\ldots,a_2\}\times\ldots\times\{0,\ldots,a_n\}$ we have

$$\begin{aligned}
F_1(x_1,\ldots,x_n)&=F(x_1+1,x_2,\ldots,x_n)-F(x_1,x_2,\ldots,x_n)=\\
&=G(x_1+\ldots+x_n+1)-G(x_1+\ldots+x_n)=G_1(x_1+\ldots+x_n).
\end{aligned}$$

Since $G$ is nonconstant, we have $\deg G_1=\deg G-1\leqslant(a_1-1)+a_2+\ldots+a_n$. Therefore we can apply the induction hypothesis to $F_1$ and $G_1$ and conclude that $F_1$ is not the zero polynomial and $\deg F_1\geqslant\deg G_1$. Hence, $\deg F\geqslant\deg F_1+1\geqslant\deg G_1+1=\deg G$. That finishes the proof.

To prove the problem statement, take the unique polynomial $g(x)$ so that $g(x)=\lfloor\frac{x}{m}\rfloor$ for $x\in\{0,1,\ldots,n(m-1)\}$ and $\deg g\leqslant n(m-1)$. Notice that precisely $n(m-1)+1$ values of $g$ are prescribed, so $g(x)$ indeed exists and is unique. Notice further that the constraints $g(0)=g(1)=0$ and $g(m)=1$ together enforce $\deg g\geqslant 2$.

By applying the lemma to $a_1=\ldots=a_n=m-1$ and the polynomials $f$ and $g$, we achieve $\deg f\geqslant\deg g$. Hence we just need a suitable lower bound on $\deg g$.

Consider the polynomial $h(x)=g(x+m)-g(x)-1$. The degree of $g(x+m)-g(x)$ is $\deg g-1\geqslant 1$, so $\deg h=\deg g-1\geqslant 1$, and therefore $h$ cannot be the zero polynomial. On the other hand, $h$ vanishes at the points $0,1,\ldots,n(m-1)-m$, so $h$ has at least $(n-1)(m-1)$ roots. Hence,

$$\deg f\geqslant\deg g=\deg h+1\geqslant(n-1)(m-1)+1\geqslant n.$$

### Comment 1

In the lemma we have equality for the choice $F(x_1,\ldots,x_n)=G(x_1+\ldots+x_n)$, so it indeed transforms the problem to an equivalent single-variable question.

### Comment 2

If $m\geqslant 3$, the polynomial $h(x)$ can be replaced by $\Delta g$. Notice that

$$(\Delta g)(x)=\begin{cases}1&\text{if }x\equiv -1\pmod m\\0&\text{otherwise}\end{cases}\qquad\text{for }x=0,1,\ldots,n(m-1)-1.$$

Hence, $\Delta g$ vanishes at all integers $x$ with $0\leqslant x<n(m-1)$ and $x\not\equiv -1\pmod m$. This leads to $\deg g\geqslant \frac{(m-1)^2n}{m}+1$.

If $m$ is even then this lower bound can be improved to $n(m-1)$. For $0\leqslant N<n(m-1)$, the $(N+1)^{\text{st}}$ forward difference at $x=0$ is

$$(\Delta^{N+1})g(0)=\sum_{k=0}^{N}(-1)^{N-k}\binom Nk(\Delta g)(k)=\sum_{\substack{0\leqslant k\leqslant N\\k\equiv -1\pmod m}}(-1)^{N-k}\binom Nk. \tag{*}$$

Since $m$ is even, all signs in the last sum are equal; with $N=n(m-1)-1$ this proves $\Delta^{n(m-1)}g(0)\ne 0$, indicating that $\deg g\geqslant n(m-1)$.

However, there are infinitely many cases when all terms in $(*)$ cancel out, for example if $m$ is an odd divisor of $n+1$. In such cases, $\deg f$ can be less than $n(m-1)$.

### Comment 3

The lemma is closely related to the so-called

**Alon–Füredi bound.** *Let $S_1,\ldots,S_n$ be nonempty finite sets in a field and suppose that the polynomial $P(x_1,\ldots,x_n)$ vanishes at the points of the grid $S_1\times\ldots\times S_n$, except for a single point. Then $\deg P\geqslant\sum_{i=1}^{n}(|S_i|-1)$.*

(A well-known application of the Alon–Füredi bound was the former IMO problem $2007/6$. Since then, this result became popular among the students and is part of the IMO training for many IMO teams.)

The proof of the lemma can be replaced by an application of the Alon–Füredi bound as follows. Let $d=\deg G$, and let $G_0$ be the unique polynomial such that $G_0(x)=G(x)$ for $x\in\{0,1,\ldots,d-1\}$ but $\deg G_0<d$. The polynomials $G_0$ and $G$ are different because they have different degrees, and they attain the same values at $0,1,\ldots,d-1$; that enforces $G_0(d)\ne G(d)$.

Choose some nonnegative integers $b_1,\ldots,b_n$ so that $b_1\leqslant a_1$, $\ldots$, $b_n\leqslant a_n$, and $b_1+\ldots+b_n=d$, and consider the polynomial

$$H(x_1,\ldots,x_n)=F(x_1,\ldots,x_n)-G_0(x_1+\ldots+x_n)$$

on the grid $\{0,1,\ldots,b_1\}\times\ldots\times\{0,1,\ldots,b_n\}$.

At the point $(b_1,\ldots,b_n)$ we have $H(b_1,\ldots,b_n)=G(d)-G_0(d)\ne 0$. At all other points of the grid we have $F=G$ and therefore $H=G-G_0=0$. So, by the Alon–Füredi bound, $\deg H\geqslant b_1+\ldots+b_n=d$. Since $\deg G_0<d$, this implies $\deg F=\deg(H+G_0)=\deg H\geqslant d=\deg G$.



# <lo-sample/> WW.IMOSHL.2018.A7

Find the maximal value of

$$S=\sqrt[3]{\frac{a}{b+7}}+\sqrt[3]{\frac{b}{c+7}}+\sqrt[3]{\frac{c}{d+7}}+\sqrt[3]{\frac{d}{a+7}},$$

where $a,b,c,d$ are nonnegative real numbers which satisfy $a+b+c+d=100$.

<small>

* domain:Alg
* source:Taiwan
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$\dfrac{8}{\sqrt[3]{7}}$, reached when $(a,b,c,d)$ is a cyclic permutation of $(1,49,1,49)$.

</small>

## Solution-1

**Answer:** $\dfrac{8}{\sqrt[3]{7}}$, reached when $(a,b,c,d)$ is a cyclic permutation of $(1,49,1,49)$.

Since the value $8/\sqrt[3]{7}$ is reached, it suffices to prove that $S\leqslant 8/\sqrt[3]{7}$.

Assume that $x,y,z,t$ is a permutation of the variables, with $x\leqslant y\leqslant z\leqslant t$. Then, by the rearrangement inequality,

$$S\leqslant \left(\sqrt[3]{\frac{x}{t+7}}+\sqrt[3]{\frac{t}{x+7}}\right)+\left(\sqrt[3]{\frac{y}{z+7}}+\sqrt[3]{\frac{z}{y+7}}\right).$$

*Claim.* The first bracket above does not exceed $\sqrt[3]{\dfrac{x+t+14}{7}}$.

*Proof.* Since

$$X^3+Y^3+3XYZ-Z^3=\frac12(X+Y-Z)\left((X-Y)^2+(X+Z)^2+(Y+Z)^2\right),$$

the inequality $X+Y\leqslant Z$ is equivalent (when $X,Y,Z\geqslant 0$) to $X^3+Y^3+3XYZ\leqslant Z^3$. Therefore, the claim is equivalent to

$$\frac{x}{t+7}+\frac{t}{x+7}+3\sqrt[3]{\frac{xt(x+t+14)}{7(x+7)(t+7)}}\leqslant\frac{x+t+14}{7}.$$

Notice that

$$\begin{aligned}
3\sqrt[3]{\frac{xt(x+t+14)}{7(x+7)(t+7)}}&=3\sqrt[3]{\frac{t(x+7)}{7(t+7)}\cdot\frac{x(t+7)}{7(x+7)}\cdot\frac{7(x+t+14)}{(t+7)(x+7)}}\\
&\leqslant\frac{t(x+7)}{7(t+7)}+\frac{x(t+7)}{7(x+7)}+\frac{7(x+t+14)}{(t+7)(x+7)}
\end{aligned}$$

by the AM–GM inequality, so it suffices to prove

$$\frac{x}{t+7}+\frac{t}{x+7}+\frac{t(x+7)}{7(t+7)}+\frac{x(t+7)}{7(x+7)}+\frac{7(x+t+14)}{(t+7)(x+7)}\leqslant\frac{x+t+14}{7}.$$

A straightforward check verifies that the last inequality is in fact an equality.

The claim leads now to

$$S\leqslant\sqrt[3]{\frac{x+t+14}{7}}+\sqrt[3]{\frac{y+z+14}{7}}\leqslant 2\sqrt[3]{\frac{x+y+z+t+28}{14}}=\frac{8}{\sqrt[3]{7}},$$

the last inequality being due to the AM–GM inequality (or to the fact that $\sqrt[3]{\phantom{x}}$ is concave on $[0,\infty)$).


## Solution-2

**Answer:** $\dfrac{8}{\sqrt[3]{7}}$, reached when $(a,b,c,d)$ is a cyclic permutation of $(1,49,1,49)$.

We present a different proof for the estimate $S\leqslant 8/\sqrt[3]{7}$.

Start by using Hölder’s inequality:

$$S^3=\left(\sum_{\mathrm{cyc}}\frac{\sqrt[6]{a}\cdot\sqrt[6]{a}}{\sqrt[3]{b+7}}\right)^3\leqslant\sum_{\mathrm{cyc}}(\sqrt[6]{a})^3\cdot\sum_{\mathrm{cyc}}(\sqrt[6]{a})^3\cdot\sum_{\mathrm{cyc}}\left(\frac{1}{\sqrt[3]{b+7}}\right)^3=\left(\sum_{\mathrm{cyc}}\sqrt{a}\right)^2\sum_{\mathrm{cyc}}\frac{1}{b+7}.$$

Notice that

$$\frac{(x-1)^2(x-7)^2}{x^2+7}\geqslant 0\iff x^2-16x+71\geqslant\frac{448}{x^2+7}$$

yields

$$\sum\frac{1}{b+7}\leqslant\frac{1}{448}\sum(b-16\sqrt{b}+71)=\frac{1}{448}\left(384-16\sum\sqrt{b}\right)=\frac{48-2\sum\sqrt{b}}{56}.$$

Finally,

$$S^3\leqslant\frac{1}{56}\left(\sum\sqrt{a}\right)^2\left(48-2\sum\sqrt{a}\right)\leqslant\frac{1}{56}\left(\frac{\sum\sqrt{a}+\sum\sqrt{a}+(48-2\sum\sqrt{a})}{3}\right)^3=\frac{512}{7}$$

by the AM–GM inequality. The conclusion follows.

### Comment

All the above works if we replace $7$ and $100$ with $k>0$ and $2(k^2+1)$, respectively; in this case, the answer becomes

$$2\sqrt[3]{\frac{(k+1)^2}{k}}.$$

Even further, a linear substitution allows to extend the solutions to a version with $7$ and $100$ being replaced with arbitrary positive real numbers $p$ and $q$ satisfying $q\geqslant 4p$.



# <lo-sample/> WW.IMOSHL.2018.C1

Let $n \geqslant 3$ be an integer. Prove that there exists a set $S$ of $2n$ positive integers satisfying the following property: For every $m=2,3,\ldots,n$ the set $S$ can be partitioned into two subsets with equal sums of elements, with one of subsets of cardinality $m$.

<small>

* domain:Comb
* source:Iceland
* questionType:QTY_ProveExistence
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We show that one of possible examples is the set

$$S=\{1\cdot 3^k,\ 2\cdot 3^k:k=1,2,\ldots,n-1\}\cup\left\{1,\ \frac{3^n+9}{2}-1\right\}.$$

It is readily verified that all the numbers listed above are distinct (notice that the last two are not divisible by $3$).

The sum of elements in $S$ is

$$\Sigma=1+\left(\frac{3^n+9}{2}-1\right)+\sum_{k=1}^{n-1}(1\cdot 3^k+2\cdot 3^k)=\frac{3^n+9}{2}+\sum_{k=1}^{n-1}3^{k+1}=\frac{3^n+9}{2}+\frac{3^{n+1}-9}{2}=2\cdot 3^n.$$

Hence, in order to show that this set satisfies the problem requirements, it suffices to present, for every $m=2,3,\ldots,n$, an $m$-element subset $A_m\subset S$ whose sum of elements equals $3^n$.

Such a subset is

$$A_m=\{2\cdot 3^k:k=n-m+1,n-m+2,\ldots,n-1\}\cup\{1\cdot 3^{n-m+1}\}.$$

Clearly, $|A_m|=m$. The sum of elements in $A_m$ is

$$3^{n-m+1}+\sum_{k=n-m+1}^{n-1}2\cdot 3^k=3^{n-m+1}+\frac{2\cdot 3^n-2\cdot 3^{n-m+1}}{2}=3^n,$$

as required.

### Comment

Let us present a more general construction. Let $s_1,s_2,\ldots,s_{2n-1}$ be a sequence of pairwise distinct positive integers satisfying $s_{2i+1}=s_{2i}+s_{2i-1}$ for all $i=2,3,\ldots,n-1$. Set $s_{2n}=s_1+s_2+\cdots+s_{2n-4}$.

Assume that $s_{2n}$ is distinct from the other terms of the sequence. Then the set $S=\{s_1,s_2,\ldots,s_{2n}\}$ satisfies the problem requirements. Indeed, the sum of its elements is

$$\Sigma=\sum_{i=1}^{2n-4}s_i+(s_{2n-3}+s_{2n-2})+s_{2n-1}+s_{2n}=s_{2n}+s_{2n-1}+s_{2n-1}+s_{2n}=2s_{2n}+2s_{2n-1}.$$

Therefore, we have

$$\frac{\Sigma}{2}=s_{2n}+s_{2n-1}=s_{2n}+s_{2n-2}+s_{2n-3}=s_{2n}+s_{2n-2}+s_{2n-4}+s_{2n-5}=\ldots,$$

which shows that the required sets $A_m$ can be chosen as

$$A_m=\{s_{2n},s_{2n-2},\ldots,s_{2n-2m+4},s_{2n-2m+3}\}.$$

So, the only condition to be satisfied is $s_{2n}\notin\{s_1,s_2,\ldots,s_{2n-1}\}$, which can be achieved in many different ways (e.g., by choosing properly the number $s_1$ after specifying $s_2,s_3,\ldots,s_{2n-1}$).

The solution above is an instance of this general construction. Another instance, for $n>3$, is the set

$$\{F_1,F_2,\ldots,F_{2n-1},F_1+\cdots+F_{2n-4}\},$$

where $F_1=1$, $F_2=2$, $F_{n+1}=F_n+F_{n-1}$ is the usual Fibonacci sequence.



# <lo-sample/> WW.IMOSHL.2018.C2

Queenie and Horst play a game on a $20 \times 20$ chessboard. In the beginning the board is empty. In every turn, Horst places a black knight on an empty square in such a way that his new knight does not attack any previous knights. Then Queenie places a white queen on an empty square. The game gets finished when somebody cannot move.

Find the maximal positive $K$ such that, regardless of the strategy of Queenie, Horst can put at least $K$ knights on the board.

<small>

* domain:Comb
* source:Armenia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:$K=20^2/4=100$. In case of a $4N \times 4M$ board, the answer is $K=4NM$.

</small>

## Solution-1

**Answer:** $K=20^2/4=100$. In case of a $4N \times 4M$ board, the answer is $K=4NM$.

We show two strategies, one for Horst to place at least $100$ knights, and another strategy for Queenie that prevents Horst from putting more than $100$ knights on the board.

**A strategy for Horst:** *Put knights only on black squares, until all black squares get occupied.*

Colour the squares of the board black and white in the usual way, such that the white and black squares alternate, and let Horst put his knights on black squares as long as it is possible. Two knights on squares of the same colour never attack each other. The number of black squares is $20^2/2=200$. The two players occupy the squares in turn, so Horst will surely find empty black squares in his first $100$ steps.

**A strategy for Queenie:** *Group the squares into cycles of length $4$, and after each step of Horst, occupy the opposite square in the same cycle.*

Consider the squares of the board as vertices of a graph; let two squares be connected if two knights on those squares would attack each other. Notice that in a $4 \times 4$ board the squares can be grouped into $4$ cycles of length $4$, as shown in Figure 1. Divide the board into parts of size $4 \times 4$, and perform the same grouping in every part; this way we arrange the $400$ squares of the board into $100$ cycles (Figure 2).

![](WW.IMOSHL.2018.C2A.png)

Figure 1

![](WW.IMOSHL.2018.C2B.png)

Figure 2

![](WW.IMOSHL.2018.C2C.png)

Figure 3

The strategy of Queenie can be as follows: Whenever Horst puts a new knight to a certain square $A$, which is part of some cycle $A-B-C-D-A$, let Queenie put her queen on the opposite square $C$ in that cycle (Figure 3). From this point, Horst cannot put any knight on $A$ or $C$ because those squares are already occupied, neither on $B$ or $D$ because those squares are attacked by the knight standing on $A$. Hence, Horst can put at most one knight on each cycle, that is at most $100$ knights in total.

### Comment 1

Queenie’s strategy can be prescribed by a simple rule: divide the board into $4 \times 4$ parts; whenever Horst puts a knight in a part $P$, Queenie reflects that square about the centre of $P$ and puts her queen on the reflected square.

### Comment 2

The result remains the same if Queenie moves first. In the first turn, she may put her first queen arbitrarily. Later, if she has to put her next queen on a square that already contains a queen, she may move arbitrarily again.



# <lo-sample/> WW.IMOSHL.2018.C3

Let $n$ be a given positive integer. Sisyphus performs a sequence of turns on a board consisting of $n+1$ squares in a row, numbered $0$ to $n$ from left to right. Initially, $n$ stones are put into square $0$, and the other squares are empty. At every turn, Sisyphus chooses any nonempty square, say with $k$ stones, takes one of those stones and moves it to the right by at most $k$ squares (the stone should stay within the board). Sisyphus’ aim is to move all $n$ stones to square $n$.

Prove that Sisyphus cannot reach the aim in less than

$$\left\lceil\frac{n}{1}\right\rceil+\left\lceil\frac{n}{2}\right\rceil+\left\lceil\frac{n}{3}\right\rceil+\cdots+\left\lceil\frac{n}{n}\right\rceil$$

turns. (As usual, $\lceil x\rceil$ stands for the least integer not smaller than $x$.)

<small>

* domain:Comb
* source:Netherlands
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The stones are indistinguishable, and all have the same origin and the same final position. So, at any turn we can prescribe which stone from the chosen square to move. We do it in the following manner. Number the stones from $1$ to $n$. At any turn, after choosing a square, Sisyphus moves the stone with the largest number from this square.

This way, when stone $k$ is moved from some square, that square contains not more than $k$ stones (since all their numbers are at most $k$). Therefore, stone $k$ is moved by at most $k$ squares at each turn. Since the total shift of the stone is exactly $n$, at least $\lceil n/k\rceil$ moves of stone $k$ should have been made, for every $k=1,2,\ldots,n$.

By summing up over all $k=1,2,\ldots,n$, we get the required estimate.

### Comment

The original submission contained the second part, asking for which values of $n$ the equality can be achieved. The answer is $n=1,2,3,4,5,7$. The Problem Selection Committee considered this part to be less suitable for the competition, due to technicalities.



# <lo-sample/> WW.IMOSHL.2018.C4

An *anti-Pascal pyramid* is a finite set of numbers, placed in a triangle-shaped array so that the first row of the array contains one number, the second row contains two numbers, the third row contains three numbers and so on; and, except for the numbers in the bottom row, each number equals the absolute value of the difference of the two numbers below it. For instance, the triangle below is an anti-Pascal pyramid with four rows, in which every integer from $1$ to $1+2+3+4=10$ occurs exactly once:

$$\begin{array}{ccccccc}
&&&4\\
&&2&&6\\
&5&&7&&1\\
8&&3&&10&&9
\end{array}.$$

Is it possible to form an anti-Pascal pyramid with $2018$ rows, using every integer from $1$ to $1+2+\cdots+2018$ exactly once?

<small>

* domain:Comb
* source:Iran
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No, it is not possible.

</small>

## Solution-1

**Answer:** No, it is not possible.

Let $T$ be an anti-Pascal pyramid with $n$ rows, containing every integer from $1$ to $1+2+\cdots+n$, and let $a_1$ be the topmost number in $T$ (Figure 1). The two numbers below $a_1$ are some $a_2$ and $b_2=a_1+a_2$, the two numbers below $b_2$ are some $a_3$ and $b_3=a_1+a_2+a_3$, and so on and so forth all the way down to the bottom row, where some $a_n$ and $b_n=a_1+a_2+\cdots+a_n$ are the two neighbours below $b_{n-1}=a_1+a_2+\cdots+a_{n-1}$. Since the $a_k$ are $n$ pairwise distinct positive integers whose sum does not exceed the largest number in $T$, which is $1+2+\cdots+n$, it follows that they form a permutation of $1,2,\ldots,n$.

![](WW.IMOSHL.2018.C4A.png)

Figure 1

![](WW.IMOSHL.2018.C4B.png)

Figure 2

Consider now (Figure 2) the two ‘equilateral’ subtriangles of $T$ whose bottom rows contain the numbers to the left, respectively right, of the pair $a_n,b_n$. (One of these subtriangles may very well be empty.) At least one of these subtriangles, say $T'$, has side length $\ell\geqslant\lceil(n-2)/2\rceil$. Since $T'$ obeys the anti-Pascal rule, it contains $\ell$ pairwise distinct positive integers $a'_1,a'_2,\ldots,a'_\ell$, where $a'_1$ is at the apex, and $a'_k$ and $b'_k=a'_1+a'_2+\cdots+a'_k$ are the two neighbours below $b'_{k-1}$ for each $k=2,3\ldots,\ell$. Since the $a_k$ all lie outside $T'$, and they form a permutation of $1,2,\ldots,n$, the $a'_k$ are all greater than $n$. Consequently,

$$\begin{aligned}
b'_\ell &\geqslant (n+1)+(n+2)+\cdots+(n+\ell)=\frac{\ell(2n+\ell+1)}{2}\\
&\geqslant \frac12\cdot\frac{n-2}{2}\left(2n+\frac{n-2}{2}+1\right)=\frac{5n(n-2)}{8},
\end{aligned}$$

which is greater than $1+2+\cdots+n=n(n+1)/2$ for $n=2018$. A contradiction.

### Comment

The above estimate may be slightly improved by noticing that $b'_\ell\ne b_n$. This implies $n(n+1)/2=b_n>b'_\ell\geqslant\lceil(n-2)/2\rceil(2n+\lceil(n-2)/2\rceil+1)/2$, so $n\leqslant 7$ if $n$ is odd, and $n\leqslant 12$ if $n$ is even. It seems that the largest anti-Pascal pyramid whose entries are a permutation of the integers from $1$ to $1+2+\cdots+n$ has $5$ rows.



# <lo-sample/> WW.IMOSHL.2018.C5

Let $k$ be a positive integer. The organising committee of a tennis tournament is to schedule the matches for $2k$ players so that every two players play once, each day exactly one match is played, and each player arrives to the tournament site the day of his first match, and departs the day of his last match. For every day a player is present on the tournament, the committee has to pay $1$ coin to the hotel. The organisers want to design the schedule so as to minimise the total cost of all players’ stays. Determine this minimum cost.

<small>

* domain:Comb
* source:Russia
* questionType:QTY_FindOptimal
* responseFormat:RSP_SolutionFull
* answer:The required minimum is $k(4k^2+k-1)/2$.

</small>

## Solution-1

**Answer:** The required minimum is $k(4k^2+k-1)/2$.

Enumerate the days of the tournament $1,2,\ldots,\binom{2k}{2}$. Let $b_1\leqslant b_2\leqslant\cdots\leqslant b_{2k}$ be the days the players arrive to the tournament, arranged in *nondecreasing* order; similarly, let $e_1\geqslant\cdots\geqslant e_{2k}$ be the days they depart arranged in *nonincreasing* order (it may happen that a player arrives on day $b_i$ and departs on day $e_j$, where $i\ne j$). If a player arrives on day $b$ and departs on day $e$, then his stay cost is $e-b+1$. Therefore, the total stay cost is

$$\Sigma=\sum_{i=1}^{2k}e_i-\sum_{i=1}^{2k}b_i+n=\sum_{i=1}^{2k}(e_i-b_i+1).$$

*Bounding the total cost from below.* To this end, estimate $e_{i+1}-b_{i+1}+1$. Before day $b_{i+1}$, only $i$ players were present, so at most $\binom{i}{2}$ matches could be played. Therefore, $b_{i+1}\leqslant\binom{i}{2}+1$. Similarly, at most $\binom{i}{2}$ matches could be played after day $e_{i+1}$, so $e_i\geqslant\binom{2k}{2}-\binom{i}{2}$. Thus,

$$e_{i+1}-b_{i+1}+1\geqslant\binom{2k}{2}-2\binom{i}{2}=k(2k-1)-i(i-1).$$

This lower bound can be improved for $i>k$: List the $i$ players who arrived first, and the $i$ players who departed last; at least $2i-2k$ players appear in both lists. The matches between these players were counted twice, though the players in each pair have played only once. Therefore, if $i>k$, then

$$e_{i+1}-b_{i+1}+1\geqslant\binom{2k}{2}-2\binom{i}{2}+\binom{2i-2k}{2}=(2k-i)^2.$$

*An optimal tournament.* We now describe a schedule in which the lower bounds above are all achieved simultaneously. Split players into two groups $X$ and $Y$, each of cardinality $k$. Next, partition the schedule into three parts. During the first part, the players from $X$ arrive one by one, and each newly arrived player immediately plays with everyone already present. During the third part (after all players from $X$ have already departed) the players from $Y$ depart one by one, each playing with everyone still present just before departing.

In the middle part, everyone from $X$ should play with everyone from $Y$. Let $S_1,S_2,\ldots,S_k$ be the players in $X$, and let $T_1,T_2,\ldots,T_k$ be the players in $Y$. Let $T_1,T_2,\ldots,T_k$ arrive in this order; after $T_j$ arrives, he immediately plays with all the $S_i$, $i>j$. Afterwards, players $S_k,S_{k-1},\ldots,S_1$ depart in this order; each $S_i$ plays with all the $T_j$, $i\leqslant j$, just before his departure, and $S_k$ departs the day $T_k$ arrives. For $0\leqslant s\leqslant k-1$, the number of matches played between $T_{k-s}$’s arrival and $S_{k-s}$’s departure is

$$\sum_{j=k-s}^{k-1}(k-j)+1+\sum_{j=k-s}^{k-1}(k-j+1)=\frac12s(s+1)+1+\frac12s(s+3)=(s+1)^2.$$

Thus, if $i>k$, then the number of matches that have been played between $T_{i-k+1}$’s arrival, which is $b_{i+1}$, and $S_{i-k+1}$’s departure, which is $e_{i+1}$, is $(2k-i)^2$; that is, $e_{i+1}-b_{i+1}+1=(2k-i)^2$, showing the second lower bound achieved for all $i>k$.

If $i \leqslant k$, then the matches between the $i$ players present before $b_{i+1}$ all fall in the first part of the schedule, so there are $\binom{i}{2}$ such, and $b_{i+1}=\binom{i}{2}+1$. Similarly, after $e_{i+1}$, there are $i$ players left, all $\binom{i}{2}$ matches now fall in the third part of the schedule, and $e_{i+1}=\binom{2k}{2}-\binom{i}{2}$. The first lower bound is therefore also achieved for all $i \leqslant k$.

Consequently, all lower bounds are achieved simultaneously, and the schedule is indeed optimal.

*Evaluation.* Finally, evaluate the total cost for the optimal schedule:

$$\begin{aligned}
\Sigma &= \sum_{i=0}^{k}\bigl(k(2k-1)-i(i-1)\bigr)+\sum_{i=k+1}^{2k-1}(2k-i)^2=(k+1)k(2k-1)-\sum_{i=0}^{k}i(i-1)+\sum_{j=1}^{k-1}j^2\\
&=k(k+1)(2k-1)-k^2+\frac{1}{2}k(k+1)=\frac{1}{2}k(4k^2+k-1).
\end{aligned}$$


## Solution-2

**Answer:** The required minimum is $k(4k^2+k-1)/2$.

Consider any tournament schedule. Label players $P_1$, $P_2$, $\ldots$, $P_{2k}$ in order of their arrival, and label them again $Q_{2k}$, $Q_{2k-1}$, $\ldots$, $Q_1$ in order of their departure, to define a permutation $a_1$, $a_2$, $\ldots$, $a_{2k}$ of $1$, $2$, $\ldots$, $2k$ by $P_i=Q_{a_i}$.

We first describe an optimal tournament for any given permutation $a_1$, $a_2$, $\ldots$, $a_{2k}$ of the indices $1$, $2$, $\ldots$, $2k$. Next, we find an optimal permutation and an optimal tournament.

*Optimisation for a fixed $a_1$, $\ldots$, $a_{2k}$.* We say that the *cost* of the match between $P_i$ and $P_j$ is the number of players present at the tournament when this match is played. Clearly, the Committee pays for each day the cost of the match of that day. Hence, we are to minimise the total cost of all matches.

Notice that $Q_{2k}$’s departure does not precede $P_{2k}$’s arrival. Hence, the number of players at the tournament monotonically increases (non-strictly) until it reaches $2k$, and then monotonically decreases (non-strictly). So, the best time to schedule the match between $P_i$ and $P_j$ is either when $P_{\max(i,j)}$ arrives, or when $Q_{\max(a_i,a_j)}$ departs, in which case the cost is $\min\bigl(\max(i,j),\max(a_i,a_j)\bigr)$.

Conversely, assuming that $i>j$, if this match is scheduled between the arrivals of $P_i$ and $P_{i+1}$, then its cost will be exactly $i=\max(i,j)$. Similarly, one can make it cost $\max(a_i,a_j)$. Obviously, these conditions can all be simultaneously satisfied, so the minimal cost for a fixed sequence $a_1$, $a_2$, $\ldots$, $a_{2k}$ is

$$\Sigma(a_1,\ldots,a_{2k})=\sum_{1\leqslant i<j\leqslant 2k}\min\bigl(\max(i,j),\max(a_i,a_j)\bigr). \tag{1}$$

*Optimising the sequence $(a_i)$.* Optimisation hinges on the lemma below.

*Lemma.* If $a\leqslant b$ and $c\leqslant d$, then

$$\begin{aligned}
\min\bigl(\max(a,x),\max(c,y)\bigr)+\min\bigl(\max(b,x),\max(d,y)\bigr)\\
\geqslant \min\bigl(\max(a,x),\max(d,y)\bigr)+\min\bigl(\max(b,x),\max(c,y)\bigr).
\end{aligned}$$

*Proof.* Write $a'=\max(a,x)\leqslant\max(b,x)=b'$ and $c'=\max(c,y)\leqslant\max(d,y)=d'$ and check that $\min(a',c')+\min(b',d')\geqslant\min(a',d')+\min(b',c')$.

Consider a permutation $a_1$, $a_2$, $\ldots$, $a_{2k}$ such that $a_i<a_j$ for some $i<j$. Swapping $a_i$ and $a_j$ does not change the $(i,j)$th summand in $(1)$, and for $\ell\notin\{i,j\}$ the sum of the $(i,\ell)$th and the $(j,\ell)$th summands does not increase by the Lemma. Hence the optimal value does not increase, but the number of disorders in the permutation increases. This process stops when $a_i=2k+1-i$ for all $i$, so the required minimum is

$$\begin{aligned}
S(2k,2k-1,\ldots,1)&=\sum_{1\leqslant i<j\leqslant 2k}\min\bigl(\max(i,j),\max(2k+1-i,2k+1-j)\bigr)\\
&=\sum_{1\leqslant i<j\leqslant 2k}\min(j,2k+1-i).
\end{aligned}$$

The latter sum is fairly tractable and yields the stated result; we omit the details.

### Comment

If the number of players is odd, say, $2k-1$, the required minimum is $k(k-1)(4k-1)/2$. In this case, $|X|=k$, $|Y|=k-1$, the argument goes along the same lines, but some additional technicalities are to be taken care of.



# <lo-sample/> WW.IMOSHL.2018.C6

Let $a$ and $b$ be distinct positive integers. The following infinite process takes place on an initially empty board.

(i) If there is at least a pair of equal numbers on the board, we choose such a pair and increase one of its components by $a$ and the other by $b$.

(ii) If no such pair exists, we write down two times the number $0$.

Prove that, no matter how we make the choices in $(i)$, operation $(ii)$ will be performed only finitely many times.

<small>

* domain:Comb
* source:Serbia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

We may assume $\gcd(a,b)=1$; otherwise we work in the same way with multiples of $d=\gcd(a,b)$.

Suppose that after $N$ moves of type $(ii)$ and some moves of type $(i)$ we have to add two new zeros. For each integer $k$, denote by $f(k)$ the number of times that the number $k$ appeared on the board up to this moment. Then $f(0)=2N$ and $f(k)=0$ for $k<0$. Since the board contains at most one $k-a$, every second occurrence of $k-a$ on the board produced, at some moment, an occurrence of $k$; the same stands for $k-b$. Therefore,

$$f(k)=\left\lfloor\frac{f(k-a)}{2}\right\rfloor+\left\lfloor\frac{f(k-b)}{2}\right\rfloor, \tag{1}$$

yielding

$$f(k)\geqslant\frac{f(k-a)+f(k-b)}{2}-1. \tag{2}$$

Since $\gcd(a,b)=1$, every integer $x>ab-a-b$ is expressible in the form $x=sa+tb$, with integer $s,t\geqslant 0$.

We will prove by induction on $s+t$ that if $x=sa+bt$, with $s,t$ nonnegative integers, then

$$f(x)>\frac{f(0)}{2^{s+t}}-2. \tag{3}$$

The base case $s+t=0$ is trivial. Assume now that $(3)$ is true for $s+t=v$. Then, if $s+t=v+1$ and $x=sa+tb$, at least one of the numbers $s$ and $t$ – say $s$ – is positive, hence by $(2)$,

$$f(x)=f(sa+tb)\geqslant\frac{f((s-1)a+tb)}{2}-1>\frac12\left(\frac{f(0)}{2^{s+t-1}}-2\right)-1=\frac{f(0)}{2^{s+t}}-2.$$

Assume now that we must perform moves of type $(ii)$ *ad infinitum*. Take $n=ab-a-b$ and suppose $b>a$. Since each of the numbers $n+1,n+2,\ldots,n+b$ can be expressed in the form $sa+tb$, with $0\leqslant s\leqslant b$ and $0\leqslant t\leqslant a$, after moves of type $(ii)$ have been performed $2^{a+b+1}$ times and we have to add a new pair of zeros, each $f(n+k)$, $k=1,2,\ldots,b$, is at least $2$. In this case $(1)$ yields inductively $f(n+k)\geqslant 2$ for all $k\geqslant 1$. But this is absurd: after a finite number of moves, $f$ cannot attain nonzero values at infinitely many points.


## Solution-2

We start by showing that the result of the process in the problem does not depend on the way the operations are performed. For that purpose, it is convenient to modify the process a bit.

*Claim 1.* Suppose that the board initially contains a finite number of nonnegative integers, and one starts performing type $(i)$ moves only. Assume that one had applied $k$ moves which led to a *final* arrangement where no more type $(i)$ moves are possible. Then, if one starts from the same initial arrangement, performing type $(i)$ moves in an arbitrary fashion, then the process will necessarily stop at the same final arrangement *Proof.* Throughout this proof, all moves are supposed to be of type $(i)$.

Induct on $k$; the base case $k=0$ is trivial, since no moves are possible. Assume now that $k\geqslant 1$. Fix some *canonical* process, consisting of $k$ moves $M_1,M_2,\ldots,M_k$, and reaching the final arrangement $A$. Consider any *sample* process $m_1,m_2,\ldots$ starting with the same initial arrangement and proceeding as long as possible; clearly, it contains at least one move. We need to show that this process stops at $A$.

Let move $m_1$ consist in replacing two copies of $x$ with $x+a$ and $x+b$. If move $M_1$ does the same, we may apply the induction hypothesis to the arrangement appearing after $m_1$. Otherwise, the canonical process should still contain at least one move consisting in replacing $(x,x)\mapsto(x+a,x+b)$, because the initial arrangement contains at least two copies of $x$, while the final one contains at most one such.

Let $M_i$ be the first such move. Since the copies of $x$ are indistinguishable and no other copy of $x$ disappeared before $M_i$ in the canonical process, the moves in this process can be permuted as $M_i,M_1,\ldots,M_{i-1},M_{i+1},\ldots,M_k$, without affecting the final arrangement. Now it suffices to perform the move $m_1=M_i$ and apply the induction hypothesis as above.

*Claim 2.* Consider any process starting from the empty board, which involved exactly $n$ moves of type $(ii)$ and led to a final arrangement where all the numbers are distinct. Assume that one starts with the board containing $2n$ zeroes (as if $n$ moves of type $(ii)$ were made in the beginning), applying type $(i)$ moves in an arbitrary way. Then this process will reach the same final arrangement.

*Proof.* Starting with the board with $2n$ zeros, one may indeed model the first process mentioned in the statement of the claim, omitting the type $(ii)$ moves. This way, one reaches the same final arrangement. Now, Claim $1$ yields that this final arrangement will be obtained when type $(i)$ moves are applied arbitrarily.

Claim $2$ allows now to reformulate the problem statement as follows: *There exists an integer $n$ such that, starting from $2n$ zeroes, one may apply type $(i)$ moves indefinitely.*

In order to prove this, we start with an obvious induction on $s+t=k\geqslant 1$ to show that if we start with $2^{s+t}$ zeros, then we can get simultaneously on the board, at some point, each of the numbers $sa+tb$, with $s+t=k$.

Suppose now that $a<b$. Then, an appropriate use of separate groups of zeros allows us to get two copies of each of the numbers $sa+tb$, with $1\leqslant s,t\leqslant b$.

Define $N=ab-a-b$, and notice that after representing each of numbers $N+k$, $1\leqslant k\leqslant b$, in the form $sa+tb$, $1\leqslant s,t\leqslant b$ we can get, using enough zeros, the numbers $N+1,N+2,\ldots,N+a$ and the numbers $N+1,N+2,\ldots,N+b$.

From now on we can perform only moves of type $(i)$. Indeed, if $n\geqslant N$, the occurrence of the numbers $n+1,n+2,\ldots,n+a$ and $n+1,n+2,\ldots,n+b$ and the replacement $(n+1,n+1)\mapsto(n+b+1,n+a+1)$ leads to the occurrence of the numbers $n+2,n+3,\ldots,n+a+1$ and $n+2,n+3,\ldots,n+b+1$.

### Comment

The proofs of Claims $1$ and $2$ may be extended in order to show that in fact the number of moves in the canonical process is the same as in an arbitrary sample one.



# <lo-sample/> WW.IMOSHL.2018.C7

Consider $2018$ pairwise crossing circles no three of which are concurrent. These circles subdivide the plane into regions bounded by circular *edges* that meet at *vertices*. Notice that there are an even number of vertices on each circle. Given the circle, alternately colour the vertices on that circle red and blue. In doing so for each circle, every vertex is coloured twice — once for each of the two circles that cross at that point. If the two colourings agree at a vertex, then it is assigned that colour; otherwise, it becomes yellow. Show that, if some circle contains at least $2061$ yellow points, then the vertices of some region are all yellow.

<small>

* domain:Comb
* source:India
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Letting $n=2018$, we will show that, if every region has at least one non-yellow vertex, then every circle contains at most $n+\lfloor\sqrt{n-2}\rfloor-2$ yellow points. In the case at hand, the latter equals $2018+44-2=2060$, contradicting the hypothesis.

Consider the natural geometric graph $G$ associated with the configuration of $n$ circles. Fix any circle $C$ in the configuration, let $k$ be the number of yellow points on $C$, and find a suitable lower bound for the total number of yellow vertices of $G$ in terms of $k$ and $n$. It turns out that $k$ is even, and $G$ has at least

$$k+2\binom{k/2}{2}+2\binom{n-k/2-1}{2}=\frac{k^2}{2}-(n-2)k+(n-2)(n-1) \tag{*}$$

yellow vertices. The proof hinges on the two lemmata below.

*Lemma 1.* Let two circles in the configuration cross at $x$ and $y$. Then $x$ and $y$ are either both yellow or both non-yellow.

*Proof.* This is because the numbers of interior vertices on the four arcs $x$ and $y$ determine on the two circles have like parities.

In particular, each circle in the configuration contains an even number of yellow vertices.

*Lemma 2.* If $\widehat{xy}$, $\widehat{yz}$, and $\widehat{zx}$ are circular arcs of three pairwise distinct circles in the configuration, then the number of yellow vertices in the set $\{x,y,z\}$ is odd.

*Proof.* Let $C_1$, $C_2$, $C_3$ be the three circles under consideration. Assume, without loss of generality, that $C_2$ and $C_3$ cross at $x$, $C_3$ and $C_1$ cross at $y$, and $C_1$ and $C_2$ cross at $z$. Let $k_1$, $k_2$, $k_3$ be the numbers of interior vertices on the three circular arcs under consideration. Since each circle in the configuration, different from the $C_i$, crosses the cycle $\widehat{xy}\cup\widehat{yz}\cup\widehat{zx}$ at an even number of points (recall that no three circles are concurrent), and self-crossings are counted twice, the sum $k_1+k_2+k_3$ is even.

Let $Z_1$ be the colour $z$ gets from $C_1$ and define the other colours similarly. By the preceding, the number of bichromatic pairs in the list $(Z_1,Y_1)$, $(X_2,Z_2)$, $(Y_3,X_3)$ is odd. Since the total number of colour changes in a cycle $Z_1$–$Y_1$–$Y_3$–$X_3$–$X_2$–$Z_2$–$Z_1$ is even, the number of bichromatic pairs in the list $(X_2,X_3)$, $(Y_1,Y_3)$, $(Z_1,Z_2)$ is odd, and the lemma follows.

We are now in a position to prove that $(*)$ bounds the total number of yellow vertices from below. Refer to Lemma $1$ to infer that the $k$ yellow vertices on $C$ pair off to form the pairs of points where $C$ is crossed by $k/2$ circles in the configuration. By Lemma $2$, these circles cross pairwise to account for another $2\binom{k/2}{2}$ yellow vertices. Finally, the remaining $n-k/2-1$ circles in the configuration cross $C$ at non-yellow vertices, by Lemma $1$, and Lemma $2$ applies again to show that these circles cross pairwise to account for yet another $2\binom{n-k/2-1}{2}$ yellow vertices. Consequently, there are at least $(*)$ yellow vertices.

Next, notice that $G$ is a plane graph on $n(n-1)$ degree $4$ vertices, having exactly $2n(n-1)$ edges and exactly $n(n-1)+2$ faces (regions), the outer face inclusive (by Euler’s formula for planar graphs).

*Lemma 3.* Each face of $G$ has equally many red and blue vertices. In particular, each face has an even number of non-yellow vertices.

*Proof.* Trace the boundary of a face once in circular order, and consider the colours each vertex is assigned in the colouring of the two circles that cross at that vertex, to infer that colours of non-yellow vertices alternate.

Consequently, if each region has at least one non-yellow vertex, then it has at least two such. Since each vertex of $G$ has degree $4$, consideration of vertex-face incidences shows that $G$ has at least $n(n-1)/2+1$ non-yellow vertices, and hence at most $n(n-1)/2-1$ yellow vertices. (In fact, Lemma 3 shows that there are at least $n(n-1)/4+1/2$ red, respectively blue, vertices.)

Finally, recall the lower bound $(*)$ for the total number of yellow vertices in $G$, to write $n(n-1)/2-1\geqslant k^2/2-(n-2)k+(n-2)(n-1)$, and conclude that $k\leqslant n+\lfloor\sqrt{n-2}\rfloor-2$, as claimed in the first paragraph.


## Solution-2

The first two lemmata in Solution 1 show that the circles in the configuration split into two classes: Consider any circle $C$ along with all circles that cross $C$ at yellow points to form one class; the remaining circles then form the other class. Lemma 2 shows that any pair of circles in the same class cross at yellow points; otherwise, they cross at non-yellow points.

Call the circles from the two classes *white* and *black*, respectively. Call a region *yellow* if its vertices are all yellow. Let $w$ and $b$ be the numbers of white and black circles, respectively; clearly, $w+b=n$. Assume that $w\geqslant b$, and that there is no yellow region. Clearly, $b\geqslant 1$, otherwise each region is yellow. The white circles subdivide the plane into $w(w-1)+2$ larger regions — call them *white*. The white regions (or rather their boundaries) subdivide each black circle into *black arcs*. Since there are no yellow regions, each white region contains at least one black arc.

Consider any white region; let it contain $t\geqslant 1$ black arcs. We claim that the number of points at which these $t$ arcs cross does not exceed $t-1$. To prove this, consider a multigraph whose vertices are these black arcs, two vertices being joined by an edge for each point at which the corresponding arcs cross. If this graph had more than $t-1$ edges, it would contain a cycle, since it has $t$ vertices; this cycle would correspond to a closed contour formed by black sub-arcs, lying inside the region under consideration. This contour would, in turn, define at least one yellow region, which is impossible.

Let $t_i$ be the number of black arcs inside the $i^{\text{th}}$ white region. The total number of black arcs is $\sum_i t_i=2wb$, and they cross at $2\binom{b}{2}=b(b-1)$ points. By the preceding,

$$b(b-1)\leqslant \sum_{i=1}^{w^2-w+2}(t_i-1)=\sum_{i=1}^{w^2-w+2}t_i-(w^2-w+2)=2wb-(w^2-w+2),$$

or, equivalently, $(w-b)^2\leqslant w+b-2=n-2$, which is the case if and only if $w-b\leqslant\lfloor\sqrt{n-2}\rfloor$. Consequently, $b\leqslant w\leqslant (n+\lfloor\sqrt{n-2}\rfloor)/2$, so there are at most $2(w-1)\leqslant n+\lfloor\sqrt{n-2}\rfloor-2$ yellow vertices on each circle — a contradiction.



# <lo-sample/> WW.IMOSHL.2018.G1

Let $ABC$ be an acute-angled triangle with circumcircle $\Gamma$. Let $D$ and $E$ be points on the segments $AB$ and $AC$, respectively, such that $AD = AE$. The perpendicular bisectors of the segments $BD$ and $CE$ intersect the small arcs $\widehat{AB}$ and $\widehat{AC}$ at points $F$ and $G$ respectively. Prove that $DE \parallel FG$.

<small>

* domain:Geom
* source:Greece
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

In the sequel, all the considered arcs are small arcs.

Let $P$ be the midpoint of the arc $\widehat{BC}$. Then $AP$ is the bisector of $\angle BAC$, hence, in the isosceles triangle $ADE$, $AP \perp DE$. So, the statement of the problem is equivalent to $AP \perp FG$.

In order to prove this, let $K$ be the second intersection of $\Gamma$ with $FD$. Then the triangle $FBD$ is isosceles, therefore

$$\angle AKF = \angle ABF = \angle FDB = \angle ADK,$$

yielding $AK = AD$. In the same way, denoting by $L$ the second intersection of $\Gamma$ with $GE$, we get $AL = AE$. This shows that $AK = AL$.

![](WW.IMOSHL.2018.G1A.png)

Now $\angle FBD = \angle FDB$ gives $\widehat{AF} = \widehat{BF} + \widehat{AK} = \widehat{BF} + \widehat{AL}$, hence $\widehat{BF} = \widehat{LF}$. In a similar way, we get $\widehat{CG} = \widehat{GK}$. This yields

$$\angle(AP,FG) = \frac{\widehat{AF}+\widehat{PG}}{2} = \frac{\widehat{AL}+\widehat{LF}+\widehat{PC}+\widehat{CG}}{2} = \frac{\widehat{KL}+\widehat{LB}+\widehat{BC}+\widehat{CK}}{4} = 90^\circ.$$


## Solution-2

Let $Z = AB \cap FG$, $T = AC \cap FG$. It suffices to prove that $\angle ATZ = \angle AZT$.

Let $X$ be the point for which $FXAD$ is a parallelogram. Then

$$\angle FXA = \angle FDA = 180^\circ - \angle FDB = 180^\circ - \angle FBD,$$

where in the last equality we used that $FD = FB$. It follows that the quadrilateral $BFXA$ is cyclic, so $X$ lies on $\Gamma$.

![](WW.IMOSHL.2018.G1B.png)

Analogously, if $Y$ is the point for which $GYAE$ is a parallelogram, then $Y$ lies on $\Gamma$. So the quadrilateral $XFGY$ is cyclic and $FX=AD=AE=GY$, hence $XFGY$ is an isosceles trapezoid.

Now, by $XF\parallel AZ$ and $YG\parallel AT$, it follows that $\angle ATZ=\angle YGF=\angle XFG=\angle AZT$.


## Solution-3

As in the first solution, we prove that $FG\perp AP$, where $P$ is the midpoint of the small arc $\widehat{BC}$.

Let $O$ be the circumcentre of the triangle $ABC$, and let $M$ and $N$ be the midpoints of the small arcs $\widehat{AB}$ and $\widehat{AC}$, respectively. Then $OM$ and $ON$ are the perpendicular bisectors of $AB$ and $AC$, respectively.

![](WW.IMOSHL.2018.G1C.png)

The distance $d$ between $OM$ and the perpendicular bisector of $BD$ is $\frac12 AB-\frac12 BD=\frac12 AD$, hence it is equal to the distance between $ON$ and the perpendicular bisector of $CE$.

This shows that the isosceles trapezoid determined by the diameter $\delta$ of $\Gamma$ through $M$ and the chord parallel to $\delta$ through $F$ is congruent to the isosceles trapezoid determined by the diameter $\delta'$ of $\Gamma$ through $N$ and the chord parallel to $\delta'$ through $G$. Therefore $MF=NG$, yielding $MN\parallel FG$.

Now

$$\angle(MN,AP)=\frac12\left(\widehat{AM}+\widehat{PC}+\widehat{CN}\right)=\frac14\left(\widehat{AB}+\widehat{BC}+\widehat{CA}\right)=90^\circ,$$

hence $MN\perp AP$, and the conclusion follows.



# <lo-sample/> WW.IMOSHL.2018.G2

Let $ABC$ be a triangle with $AB = AC$, and let $M$ be the midpoint of $BC$. Let $P$ be a point such that $PB < PC$ and $PA$ is parallel to $BC$. Let $X$ and $Y$ be points on the lines $PB$ and $PC$, respectively, so that $B$ lies on the segment $PX$, $C$ lies on the segment $PY$, and $\angle PXM = \angle PYM$. Prove that the quadrilateral $APXY$ is cyclic.

<small>

* domain:Geom
* source:Australia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Since $AB = AC$, $AM$ is the perpendicular bisector of $BC$, hence $\angle PAM = \angle AMC = 90^\circ$.

![](WW.IMOSHL.2018.G2A.png)

Now let $Z$ be the common point of $AM$ and the perpendicular through $Y$ to $PC$ (notice that $Z$ lies on to the ray $AM$ beyond $M$). We have $\angle PAZ = \angle PYZ = 90^\circ$. Thus the points $P$, $A$, $Y$, and $Z$ are concyclic.

Since $\angle CMZ = \angle CYZ = 90^\circ$, the quadrilateral $CYZM$ is cyclic, hence $\angle CZM = \angle CYM$. By the condition in the statement, $\angle CYM = \angle BXM$, and, by symmetry in $ZM$, $\angle CZM = \angle BZM$. Therefore, $\angle BXM = \angle BZM$. It follows that the points $B$, $X$, $Z$, and $M$ are concyclic, hence $\angle BXZ = 180^\circ - \angle BMZ = 90^\circ$.

Finally, we have $\angle PXZ = \angle PYZ = \angle PAZ = 90^\circ$, hence the five points $P, A, X, Y, Z$ are concyclic. In particular, the quadrilateral $APXY$ is cyclic, as required.

### Comment 1

Clearly, the key point $Z$ from the solution above can be introduced in several different ways, e.g., as the second meeting point of the circle $CMY$ and the line $AM$, or as the second meeting point of the circles $CMY$ and $BMX$, etc.

For some of definitions of $Z$ its location is not obvious. For instance, if $Z$ is defined as a common point of $AM$ and the perpendicular through $X$ to $PX$, it is not clear that $Z$ lies on the ray $AM$ beyond $M$. To avoid such slippery details some more restrictions on the construction may be required.

### Comment 2

Let us discuss a connection to the Miquel point of a cyclic quadrilateral. Set $X' = MX \cap PC$, $Y' = MY \cap PB$, and $Q = XY \cap X'Y'$ (see the figure below).

We claim that $BC \parallel PQ$. (One way of proving this is the following. Notice that the quadruple of lines $PX, PM, PY, PQ$ is harmonic, hence the quadruple $B$, $M$, $C$, $PQ \cap BC$ of their intersection points with $BC$ is harmonic. Since $M$ is the midpoint of $BC$, $PQ \cap BC$ is an ideal point, i.e., $PQ \parallel BC$.)

It follows from the given equality $\angle PXM = \angle PYM$ that the quadrilateral $XYX'Y'$ is cyclic. Note that $A$ is the projection of $M$ onto $PQ$. By a known description, $A$ is the Miquel point for the sidelines $XY, XY', X'Y, X'Y'$. In particular, the circle $PXY$ passes through $A$.

![](WW.IMOSHL.2018.G2B.png)

### Comment 3

An alternative approach is the following. One can note that the (oriented) lengths of the segments $CY$ and $BX$ are both linear functions of a parameter $t=\cot\angle PXM$. As $t$ varies, the intersection point $S$ of the perpendicular bisectors of $PX$ and $PY$ traces a fixed line, thus the family of circles $PXY$ has a fixed common point (other than $P$). By checking particular cases, one can show that this fixed point is $A$.

### Comment 4

The problem states that $\angle PXM=\angle PYM$ implies that $APXY$ is cyclic. The original submission claims that these two conditions are in fact equivalent. The Problem Selection Committee omitted the converse part, since it follows easily from the direct one, by reversing arguments.



# <lo-sample/> WW.IMOSHL.2018.G3

A circle $\omega$ of radius $1$ is given. A collection $T$ of triangles is called *good*, if the following conditions hold:

(i) each triangle from $T$ is inscribed in $\omega$;

(ii) no two triangles from $T$ have a common interior point.

Determine all positive real numbers $t$ such that, for each positive integer $n$, there exists a good collection of $n$ triangles, each of perimeter greater than $t$.

<small>

* domain:Geom
* source:South Africa
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:$t\in(0,4]$.

</small>

## Solution-1

**Answer:** $t\in(0,4]$.

First, we show how to construct a good collection of $n$ triangles, each of perimeter greater than $4$. This will show that all $t\leqslant 4$ satisfy the required conditions.

Construct inductively an $(n+2)$-gon $BA_1A_2\ldots A_nC$ inscribed in $\omega$ such that $BC$ is a diameter, and $BA_1A_2$, $BA_2A_3$, $\ldots$, $BA_{n-1}A_n$, $BA_nC$ is a good collection of $n$ triangles. For $n=1$, take any triangle $BA_1C$ inscribed in $\omega$ such that $BC$ is a diameter; its perimeter is greater than $2BC=4$. To perform the inductive step, assume that the $(n+2)$-gon $BA_1A_2\ldots A_nC$ is already constructed. Since $A_nB+A_nC+BC>4$, one can choose a point $A_{n+1}$ on the small arc $\widehat{CA_n}$, close enough to $C$, so that $A_nB+A_nA_{n+1}+BA_{n+1}$ is still greater than $4$. Thus each of these new triangles $BA_nA_{n+1}$ and $BA_{n+1}C$ has perimeter greater than $4$, which completes the induction step.

![](WW.IMOSHL.2018.G3A.png)

We proceed by showing that no $t>4$ satisfies the conditions of the problem. To this end, we assume that there exists a good collection $T$ of $n$ triangles, each of perimeter greater than $t$, and then bound $n$ from above.

Take $\varepsilon>0$ such that $t=4+2\varepsilon$.

*Claim.* There exists a positive constant $\sigma=\sigma(\varepsilon)$ such that any triangle $\Delta$ with perimeter $2s\geqslant 4+2\varepsilon$, inscribed in $\omega$, has area $S(\Delta)$ at least $\sigma$.

*Proof.* Let $a$, $b$, $c$ be the side lengths of $\Delta$. Since $\Delta$ is inscribed in $\omega$, each side has length at most $2$. Therefore, $s-a\geqslant(2+\varepsilon)-2=\varepsilon$. Similarly, $s-b\geqslant\varepsilon$ and $s-c\geqslant\varepsilon$. By Heron’s formula, $S(\Delta)=\sqrt{s(s-a)(s-b)(s-c)}\geqslant\sqrt{(2+\varepsilon)\varepsilon^3}$. Thus we can set $\sigma(\varepsilon)=\sqrt{(2+\varepsilon)\varepsilon^3}$.

Now we see that the total area $S$ of all triangles from $T$ is at least $n\sigma(\varepsilon)$. On the other hand, $S$ does not exceed the area of the disk bounded by $\omega$. Thus $n\sigma(\varepsilon)\leqslant\pi$, which means that $n$ is bounded from above.

### Comment 1

One may prove the Claim using the formula $S=\frac{abc}{4R}$ instead of Heron’s formula.

### Comment 2

In the statement of the problem condition (i) could be replaced by a weaker one: each triangle from $T$ lies within $\omega$. This does not affect the solution above, but reduces the number of ways to prove the Claim.



# <lo-sample/> WW.IMOSHL.2018.G4

A point $T$ is chosen inside a triangle $ABC$. Let $A_1$, $B_1$, and $C_1$ be the reflections of $T$ in $BC$, $CA$, and $AB$, respectively. Let $\Omega$ be the circumcircle of the triangle $A_1B_1C_1$. The lines $A_1T$, $B_1T$, and $C_1T$ meet $\Omega$ again at $A_2$, $B_2$, and $C_2$, respectively. Prove that the lines $AA_2$, $BB_2$, and $CC_2$ are concurrent on $\Omega$.

<small>

* domain:Geom
* source:Mongolia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

By $\measuredangle(\ell,n)$ we always mean the directed angle of the lines $\ell$ and $n$, taken modulo $180^\circ$.

Let $CC_2$ meet $\Omega$ again at $K$ (as usual, if $CC_2$ is tangent to $\Omega$, we set $T=C_2$). We show that the line $BB_2$ contains $K$; similarly, $AA_2$ will also pass through $K$. For this purpose, it suffices to prove that

$$\measuredangle(C_2C,C_2A_1)=\measuredangle(B_2B,B_2A_1). \tag{1}$$

By the problem condition, $CB$ and $CA$ are the perpendicular bisectors of $TA_1$ and $TB_1$, respectively. Hence, $C$ is the circumcentre of the triangle $A_1TB_1$. Therefore,

$$\measuredangle(CA_1,CB)=\measuredangle(CB,CT)=\measuredangle(B_1A_1,B_1T)=\measuredangle(B_1A_1,B_1B_2).$$

In circle $\Omega$ we have $\measuredangle(B_1A_1,B_1B_2)=\measuredangle(C_2A_1,C_2B_2)$. Thus,

$$\measuredangle(CA_1,CB)=\measuredangle(B_1A_1,B_1B_2)=\measuredangle(C_2A_1,C_2B_2). \tag{2}$$

Similarly, we get

$$\measuredangle(BA_1,BC)=\measuredangle(C_1A_1,C_1C_2)=\measuredangle(B_2A_1,B_2C_2). \tag{3}$$

The two obtained relations yield that the triangles $A_1BC$ and $A_1B_2C_2$ are similar and equioriented, hence

$$\frac{A_1B_2}{A_1B}=\frac{A_1C_2}{A_1C}\quad\text{and}\quad \measuredangle(A_1B,A_1C)=\measuredangle(A_1B_2,A_1C_2).$$

The second equality may be rewritten as $\measuredangle(A_1B,A_1B_2)=\measuredangle(A_1C,A_1C_2)$, so the triangles $A_1BB_2$ and $A_1CC_2$ are also similar and equioriented. This establishes $(1)$.

![](WW.IMOSHL.2018.G4A.png)

### Comment 1

In fact, the triangle $A_1BC$ is an image of $A_1B_2C_2$ under a spiral similarity centred at $A_1$; in this case, the triangles $ABB_2$ and $ACC_2$ are also spirally similar with the same centre.

### Comment 2

After obtaining $(2)$ and $(3)$, one can finish the solution in different ways.

For instance, introducing the point $X=BC\cap B_2C_2$, one gets from these relations that the $4$-tuples $(A_1,B,B_2,X)$ and $(A_1,C,C_2,X)$ are both cyclic. Therefore, $K$ is the Miquel point of the lines $BB_2$, $CC_2$, $BC$, and $B_2C_2$; this yields that the meeting point of $BB_2$ and $CC_2$ lies on $\Omega$.

Yet another way is to show that the points $A_1$, $B$, $C$, and $K$ are concyclic, as

$$\angle(KC,KA_1)=\angle(B_2C_2,B_2A_1)=\angle(BC,BA_1).$$

By symmetry, the second point $K'$ of intersection of $BB_2$ with $\Omega$ is also concyclic to $A_1$, $B$, and $C$, hence $K'=K$.

![](WW.IMOSHL.2018.G4B.png)

### Comment 3

The requirement that the common point of the lines $AA_2$, $BB_2$, and $CC_2$ should lie on $\Omega$ may seem to make the problem easier, since it suggests some approaches. On the other hand, there are also different ways of showing that the lines $AA_2$, $BB_2$, and $CC_2$ are just concurrent.

In particular, the problem conditions yield that the lines $A_2T$, $B_2T$, and $C_2T$ are perpendicular to the corresponding sides of the triangle $ABC$. One may show that the lines $AT$, $BT$, and $CT$ are also perpendicular to the corresponding sides of the triangle $A_2B_2C_2$, i.e., the triangles $ABC$ and $A_2B_2C_2$ are *orthologic*, and their orthology centres coincide. It is known that such triangles are also *perspective*, i.e. the lines $AA_2$, $BB_2$, and $CC_2$ are concurrent (in projective sense).

To show this mutual orthology, one may again apply angle chasing, but there are also other methods. Let $A'$, $B'$, and $C'$ be the projections of $T$ onto the sides of the triangle $ABC$. Then $A_2T\cdot TA'=B_2T\cdot TB'=C_2T\cdot TC'$, since all three products equal (minus) half the power of $T$ with respect to $\Omega$. This means that $A_2$, $B_2$, and $C_2$ are the poles of the sidelines of the triangle $ABC$ with respect to some circle centred at $T$ and having *pure imaginary* radius (in other words, the reflections of $A_2$, $B_2$, and $C_2$ in $T$ are the poles of those sidelines with respect to some regular circle centred at $T$). Hence, dually, the vertices of the triangle $ABC$ are also the poles of the sidelines of the triangle $A_2B_2C_2$.



# <lo-sample/> WW.IMOSHL.2018.G5

Let $ABC$ be a triangle with circumcircle $\omega$ and incentre $I$. A line $\ell$ intersects the lines $AI$, $BI$, and $CI$ at points $D$, $E$, and $F$, respectively, distinct from the points $A$, $B$, $C$, and $I$. The perpendicular bisectors $x$, $y$, and $z$ of the segments $AD$, $BE$, and $CF$, respectively determine a triangle $\Theta$. Show that the circumcircle of the triangle $\Theta$ is tangent to $\omega$.

<small>

* domain:Geom
* source:Denmark
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

**Common Preamble**

Let $X=y\cap z$, $Y=x\cap z$, $Z=x\cap y$ and let $\Omega$ denote the circumcircle of the triangle $XYZ$. Denote by $X_0$, $Y_0$, and $Z_0$ the second intersection points of $AI$, $BI$ and $CI$, respectively, with $\omega$. It is known that $Y_0Z_0$ is the perpendicular bisector of $AI$, $Z_0X_0$ is the perpendicular bisector of $BI$, and $X_0Y_0$ is the perpendicular bisector of $CI$. In particular, the triangles $XYZ$ and $X_0Y_0Z_0$ are homothetic, because their corresponding sides are parallel.

The solutions below mostly exploit the following approach. Consider the triangles $XYZ$ and $X_0Y_0Z_0$, or some other pair of homothetic triangles $\Delta$ and $\delta$ inscribed into $\Omega$ and $\omega$, respectively. In order to prove that $\Omega$ and $\omega$ are tangent, it suffices to show that the centre $T$ of the homothety taking $\Delta$ to $\delta$ lies on $\omega$ (or $\Omega$), or, in other words, to show that $\Delta$ and $\delta$ are perspective (i.e., the lines joining corresponding vertices are concurrent), with their perspector lying on $\omega$ (or $\Omega$).

We use directed angles throughout all the solutions.

*Claim 1.* The reflections $\ell_a$, $\ell_b$ and $\ell_c$ of the line $\ell$ in the lines $x$, $y$, and $z$, respectively, are concurrent at a point $T$ which belongs to $\omega$.

![](WW.IMOSHL.2018.G5A.png)

*Proof.* Notice that $\angle(\ell_b,\ell_c)=\angle(\ell_b,\ell)+\angle(\ell,\ell_c)=2\angle(y,\ell)+2\angle(\ell,z)=2\angle(y,z)$. But $y\perp BI$ and $z\perp CI$ implies $\angle(y,z)=\angle(BI,IC)$, so, since $2\angle(BI,IC)=\angle(BA,AC)$, we obtain

$$\angle(\ell_b,\ell_c)=\angle(BA,AC). \tag{1}$$

Since $A$ is the reflection of $D$ in $x$, $A$ belongs to $\ell_a$; similarly, $B$ belongs to $\ell_b$. Then $(1)$ shows that the common point $T'$ of $\ell_a$ and $\ell_b$ lies on $\omega$; similarly, the common point $T''$ of $\ell_c$ and $\ell_b$ lies on $\omega$.

If $B\notin\ell_a$ and $B\notin\ell_c$, then $T'$ and $T''$ are the second point of intersection of $\ell_b$ and $\omega$, hence they coincide. Otherwise, if, say, $B\in\ell_c$, then $\ell_c=BC$, so $\angle(BA,AC)=\angle(\ell_b,\ell_c)=\angle(\ell_b,BC)$, which shows that $\ell_b$ is tangent at $B$ to $\omega$ and $T'=T''=B$. So $T'$ and $T''$ coincide in all the cases, and the conclusion of the claim follows.

Now we prove that $X$, $X_0$, $T$ are collinear. Denote by $D_b$ and $D_c$ the reflections of the point $D$ in the lines $y$ and $z$, respectively. Then $D_b$ lies on $\ell_b$, $D_c$ lies on $\ell_c$, and

$$\begin{aligned}
\measuredangle(D_bX,XD_c)&=\measuredangle(D_bX,DX)+\measuredangle(DX,XD_c)=2\measuredangle(y,DX)+2\measuredangle(DX,z)=2\measuredangle(y,z)\\
&=\measuredangle(BA,AC)=\measuredangle(BT,TC),
\end{aligned}$$

hence the quadrilateral $XD_bTD_c$ is cyclic. Notice also that since $XD_b=XD=XD_c$, the points $D,D_b,D_c$ lie on a circle with centre $X$. Using in this circle the diameter $D_cD'_c$ yields $\measuredangle(D_bD_c,D_cX)=90^\circ+\measuredangle(D_bD'_c,D'_cX)=90^\circ+\measuredangle(D_bD,DD_c)$. Therefore,

$$\begin{aligned}
\measuredangle(\ell_b,XT)&=\measuredangle(D_bT,XT)=\measuredangle(D_bD_c,D_cX)=90^\circ+\measuredangle(D_bD,DD_c)\\
&=90^\circ+\measuredangle(BI,IC)=\measuredangle(BA,AI)=\measuredangle(BA,AX_0)=\measuredangle(BT,TX_0)=\measuredangle(\ell_b,X_0T),
\end{aligned}$$

so the points $X,X_0,T$ are collinear. By a similar argument, $Y,Y_0,T$ and $Z,Z_0,T$ are collinear. As mentioned in the preamble, the statement of the problem follows.

### Comment 1

After proving Claim $1$ one may proceed in another way. As it was shown, the reflections of $\ell$ in the sidelines of $XYZ$ are concurrent at $T$. Thus $\ell$ is the Steiner line of $T$ with respect to $\triangle XYZ$ (that is the line containing the reflections $T_a,T_b,T_c$ of $T$ in the sidelines of $XYZ$). The properties of the Steiner line imply that $T$ lies on $\Omega$, and $\ell$ passes through the orthocentre $H$ of the triangle $XYZ$.

![](WW.IMOSHL.2018.G5B.png)

Let $H_a$, $H_b$, and $H_c$ be the reflections of the point $H$ in the lines $x$, $y$, and $z$, respectively. Then the triangle $H_aH_bH_c$ is inscribed in $\Omega$ and homothetic to $ABC$ (by an easy angle chasing). Since $H_a\in\ell_a$, $H_b\in\ell_b$, and $H_c\in\ell_c$, the triangles $H_aH_bH_c$ and $ABC$ form a required pair of triangles $\Delta$ and $\delta$ mentioned in the preamble.

### Comment 2

The following observation shows how one may guess the description of the tangency point $T$ from Solution $1$.

Let us fix a direction and move the line $\ell$ parallel to this direction with constant speed.

Then the points $D$, $E$, and $F$ are moving with constant speeds along the lines $AI$, $BI$, and $CI$, respectively. In this case $x$, $y$, and $z$ are moving with constant speeds, defining a family of homothetic triangles $XYZ$ with a common centre of homothety $T$. Notice that the triangle $X_0Y_0Z_0$ belongs to this family (for $\ell$ passing through $I$). We may specify the location of $T$ considering the degenerate case when $x$, $y$, and $z$ are concurrent. In this degenerate case all the lines $x$, $y$, $z$, $\ell$, $\ell_a$, $\ell_b$, $\ell_c$ have a common point. Note that the lines $\ell_a$, $\ell_b$, $\ell_c$ remain constant as $\ell$ is moving (keeping its direction). Thus $T$ should be the common point of $\ell_a$, $\ell_b$, and $\ell_c$, lying on $\omega$.


## Solution-2

**Common Preamble**

Let $X=y\cap z$, $Y=x\cap z$, $Z=x\cap y$ and let $\Omega$ denote the circumcircle of the triangle $XYZ$. Denote by $X_0$, $Y_0$, and $Z_0$ the second intersection points of $AI$, $BI$ and $CI$, respectively, with $\omega$. It is known that $Y_0Z_0$ is the perpendicular bisector of $AI$, $Z_0X_0$ is the perpendicular bisector of $BI$, and $X_0Y_0$ is the perpendicular bisector of $CI$. In particular, the triangles $XYZ$ and $X_0Y_0Z_0$ are homothetic, because their corresponding sides are parallel.

The solutions below mostly exploit the following approach. Consider the triangles $XYZ$ and $X_0Y_0Z_0$, or some other pair of homothetic triangles $\Delta$ and $\delta$ inscribed into $\Omega$ and $\omega$, respectively. In order to prove that $\Omega$ and $\omega$ are tangent, it suffices to show that the centre $T$ of the homothety taking $\Delta$ to $\delta$ lies on $\omega$ (or $\Omega$), or, in other words, to show that $\Delta$ and $\delta$ are perspective (i.e., the lines joining corresponding vertices are concurrent), with their perspector lying on $\omega$ (or $\Omega$).

We use directed angles throughout all the solutions.

**Solution.** As mentioned in the preamble, it is sufficient to prove that the centre $T$ of the homothety taking $XYZ$ to $X_0Y_0Z_0$ belongs to $\omega$. Thus, it suffices to prove that $\measuredangle(TX_0,TY_0)=\measuredangle(Z_0X_0,Z_0Y_0)$, or, equivalently, $\measuredangle(XX_0,YY_0)=\measuredangle(Z_0X_0,Z_0Y_0)$.

Recall that $YZ$ and $Y_0Z_0$ are the perpendicular bisectors of $AD$ and $AI$, respectively. Then, the vector $\vec{x}$ perpendicular to $YZ$ and shifting the line $Y_0Z_0$ to $YZ$ is equal to $\frac12\overrightarrow{ID}$. Define the shifting vectors $\vec{y}=\frac12\overrightarrow{IE}$, $\vec{z}=\frac12\overrightarrow{IF}$ similarly. Consider now the triangle $UVW$ formed by the perpendiculars to $AI$, $BI$, and $CI$ through $D$, $E$, and $F$, respectively (see figure below). This is another triangle whose sides are parallel to the corresponding sides of $XYZ$.

*Claim 2.* $\overrightarrow{IU}=2\overrightarrow{X_0X}$, $\overrightarrow{IV}=2\overrightarrow{Y_0Y}$, $\overrightarrow{IW}=2\overrightarrow{Z_0Z}$.

*Proof.* We prove one of the relations, the other proofs being similar. To prove the equality of two vectors it suffices to project them onto two non-parallel axes and check that their projections are equal.

The projection of $\overrightarrow{X_0X}$ onto $IB$ equals $\vec{y}$, while the projection of $\overrightarrow{IU}$ onto $IB$ is $\overrightarrow{IE}=2\vec{y}$. The projections onto the other axis $IC$ are $\vec{z}$ and $\overrightarrow{IF}=2\vec{z}$. Then $\overrightarrow{IU}=2\overrightarrow{X_0X}$ follows.

Notice that the line $\ell$ is the Simson line of the point $I$ with respect to the triangle $UVW$; thus $U$, $V$, $W$, and $I$ are concyclic. It follows from Claim $2$ that $\measuredangle(XX_0,YY_0)=\measuredangle(IU,IV)=\measuredangle(WU,WV)=\measuredangle(Z_0X_0,Z_0Y_0)$, and we are done.

![](WW.IMOSHL.2018.G5C.png)


## Solution-3

**Common Preamble**

Let $X=y\cap z$, $Y=x\cap z$, $Z=x\cap y$ and let $\Omega$ denote the circumcircle of the triangle $XYZ$. Denote by $X_0$, $Y_0$, and $Z_0$ the second intersection points of $AI$, $BI$ and $CI$, respectively, with $\omega$. It is known that $Y_0Z_0$ is the perpendicular bisector of $AI$, $Z_0X_0$ is the perpendicular bisector of $BI$, and $X_0Y_0$ is the perpendicular bisector of $CI$. In particular, the triangles $XYZ$ and $X_0Y_0Z_0$ are homothetic, because their corresponding sides are parallel.

The solutions below mostly exploit the following approach. Consider the triangles $XYZ$ and $X_0Y_0Z_0$, or some other pair of homothetic triangles $\Delta$ and $\delta$ inscribed into $\Omega$ and $\omega$, respectively. In order to prove that $\Omega$ and $\omega$ are tangent, it suffices to show that the centre $T$ of the homothety taking $\Delta$ to $\delta$ lies on $\omega$ (or $\Omega$), or, in other words, to show that $\Delta$ and $\delta$ are perspective (i.e., the lines joining corresponding vertices are concurrent), with their perspector lying on $\omega$ (or $\Omega$).

We use directed angles throughout all the solutions.

**Solution.** Let $I_a$, $I_b$, and $I_c$ be the excentres of triangle $ABC$ corresponding to $A$, $B$, and $C$, respectively. Also, let $u$, $v$, and $w$ be the lines through $D$, $E$, and $F$ which are perpendicular to $AI$, $BI$, and $CI$, respectively, and let $UVW$ be the triangle determined by these lines, where $u=VW$, $v=UW$ and $w=UV$ (see figure above).

Notice that the line $u$ is the reflection of $I_bI_c$ in the line $x$, because $u$, $x$, and $I_bI_c$ are perpendicular to $AD$ and $x$ is the perpendicular bisector of $AD$. Likewise, $v$ and $I_aI_c$ are reflections of each other in $y$, while $w$ and $I_aI_b$ are reflections of each other in $z$. It follows that $X$, $Y$, and $Z$ are the midpoints of $UI_a$, $VI_b$ and $WI_c$, respectively, and that the triangles $UVW$, $XYZ$ and $I_aI_bI_c$ are either translates of each other or homothetic with a common homothety centre.

Construct the points $T$ and $S$ such that the quadrilaterals $UVIW$, $XYTZ$ and $I_aI_bSI_c$ are homothetic. Then $T$ is the midpoint of $IS$. Moreover, note that $\ell$ is the Simson line of the point $I$ with respect to the triangle $UVW$, hence $I$ belongs to the circumcircle of the triangle $UVW$, therefore $T$ belongs to $\Omega$.

Consider now the homothety or translation $h_1$ that maps $XYZT$ to $I_aI_bI_cS$ and the homothety $h_2$ with centre $I$ and factor $\frac{1}{2}$. Furthermore, let $h=h_2\circ h_1$. The transform $h$ can be a homothety or a translation, and

$$h(T)=h_2(h_1(T))=h_2(S)=T,$$

hence $T$ is a fixed point of $h$. So, $h$ is a homothety with centre $T$. Note that $h_2$ maps the excentres $I_a$, $I_b$, $I_c$ to $X_0$, $Y_0$, $Z_0$ defined in the preamble. Thus the centre $T$ of the homothety taking $XYZ$ to $X_0Y_0Z_0$ belongs to $\Omega$, and this completes the proof.



# <lo-sample/> WW.IMOSHL.2018.G6

A convex quadrilateral $ABCD$ satisfies $AB\cdot CD=BC\cdot DA$. A point $X$ is chosen inside the quadrilateral so that $\angle XAB=\angle XCD$ and $\angle XBC=\angle XDA$. Prove that $\angle AXB+\angle CXD=180^\circ$.

<small>

* domain:Geom
* source:Poland
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $B'$ be the reflection of $B$ in the internal angle bisector of $\angle AXC$, so that $\angle AXB'=\angle CXB$ and $\angle CXB'=\angle AXB$. If $X$, $D$, and $B'$ are collinear, then we are done. Now assume the contrary.

On the ray $XB'$ take a point $E$ such that $XE\cdot XB=XA\cdot XC$, so that $\triangle AXE\sim\triangle BXC$ and $\triangle CXE\sim\triangle BXA$. We have $\angle XCE+\angle XCD=\angle XBA+\angle XAB<180^\circ$ and $\angle XAE+\angle XAD=\angle XDA+\angle XAD<180^\circ$, which proves that $X$ lies inside the angles $\angle ECD$ and $\angle EAD$ of the quadrilateral $EADC$. Moreover, $X$ lies in the interior of exactly one of the two triangles $EAD$, $ECD$ (and in the exterior of the other).

![](WW.IMOSHL.2018.G6A.png)

The similarities mentioned above imply $XA\cdot BC=XB\cdot AE$ and $XB\cdot CE=XC\cdot AB$. Multiplying these equalities with the given equality $AB\cdot CD=BC\cdot DA$, we obtain $XA\cdot CD\cdot CE=XC\cdot AD\cdot AE$, or, equivalently,

$$\frac{XA\cdot DE}{AD\cdot AE}=\frac{XC\cdot DE}{CD\cdot CE}. \tag{*}$$

*Lemma.* Let $PQR$ be a triangle, and let $X$ be a point in the interior of the angle $QPR$ such that $\angle QPX=\angle PRX$. Then $\frac{PX\cdot QR}{PQ\cdot PR}<1$ if and only if $X$ lies in the interior of the triangle $PQR$.

*Proof.* The locus of points $X$ with $\angle QPX=\angle PRX$ lying inside the angle $QPR$ is an arc $\alpha$ of the circle $\gamma$ through $R$ tangent to $PQ$ at $P$. Let $\gamma$ intersect the line $QR$ again at $Y$ (if $\gamma$ is tangent to $QR$, then set $Y=R$). The similarity $\triangle QPY\sim\triangle QRP$ yields $PY=\frac{PQ\cdot PR}{QR}$. Now it suffices to show that $PX<PY$ if and only if $X$ lies in the interior of the triangle $PQR$. Let $m$ be a line through $Y$ parallel to $PQ$. Notice that the points $Z$ of $\gamma$ satisfying $PZ<PY$ are exactly those between the lines $m$ and $PQ$.

*Case 1: $Y$ lies in the segment $QR$ (see the left figure below).*

In this case $Y$ splits $\alpha$ into two arcs $\widehat{PY}$ and $\widehat{YR}$. The arc $\widehat{PY}$ lies inside the triangle $PQR$, and $\widehat{PY}$ lies between $m$ and $PQ$, hence $PX<PY$ for points $X\in\widehat{PY}$. The other arc $\widehat{YR}$ lies outside triangle $PQR$, and $\widehat{YR}$ is on the opposite side of $m$ than $P$, hence $PX>PY$ for $X\in\widehat{YR}$.

*Case 2: $Y$ lies on the ray $QR$ beyond $R$ (see the right figure below).*

In this case the whole arc $\alpha$ lies inside triangle $PQR$, and between $m$ and $PQ$, thus $PX<PY$ for all $X\in\alpha$.

![](WW.IMOSHL.2018.G6B.png)

![](WW.IMOSHL.2018.G6C.png)

Applying the Lemma (to $\triangle EAD$ with the point $X$, and to $\triangle ECD$ with the point $X$), we obtain that exactly one of two expressions $\dfrac{XA\cdot DE}{AD\cdot AE}$ and $\dfrac{XC\cdot DE}{CD\cdot CE}$ is less than $1$, which contradicts $(*)$.

### Comment 1

One may show that $AB\cdot CD=XA\cdot XC+XB\cdot XD$. We know that $D,X,E$ are collinear and $\angle DCE=\angle CXD=180^\circ-\angle AXB$. Therefore,

$$AB\cdot CD=XB\cdot\frac{\sin\angle AXB}{\sin\angle BAX}\cdot DE\cdot\frac{\sin\angle CED}{\sin\angle DCE}=XB\cdot DE.$$

Furthermore, $XB\cdot DE=XB\cdot(XD+XE)=XB\cdot XD+XB\cdot XE=XB\cdot XD+XA\cdot XC$.

### Comment 2

For a convex quadrilateral $ABCD$ with $AB\cdot CD=BC\cdot DA$, it is known that $\angle DAC+\angle ABD+\angle BCA+\angle CDB=180^\circ$ (among other, it was used as a problem on the Regional round of All-Russian olympiad in $2012$), but it seems that there is no essential connection between this fact and the original problem.


## Solution-2

The solution consists of two parts. In Part $1$ we show that it suffices to prove that

$$\frac{XB}{XD}=\frac{AB}{CD}\tag{1}$$

and

$$\frac{XA}{XC}=\frac{DA}{BC}.\tag{2}$$

In Part $2$ we establish these equalities.

**Part 1.** Using the sine law and applying $(1)$ we obtain

$$\frac{\sin\angle AXB}{\sin\angle XAB}=\frac{AB}{XB}=\frac{CD}{XD}=\frac{\sin\angle CXD}{\sin\angle XCD},$$

so $\sin\angle AXB=\sin\angle CXD$ by the problem conditions. Similarly, $(2)$ yields $\sin\angle DXA=\sin\angle BXC$. If at least one of the pairs $(\angle AXB,\angle CXD)$ and $(\angle BXC,\angle DXA)$ consists of supplementary angles, then we are done. Otherwise, $\angle AXB=\angle CXD$ and $\angle DXA=\angle BXC$. In this case $X=AC\cap BD$, and the problem conditions yield that $ABCD$ is a parallelogram and hence a rhombus. In this last case the claim also holds.

**Part 2.** To prove the desired equality $(1)$, invert $ABCD$ at centre $X$ with unit radius; the images of points are denoted by primes.

We have

$$\angle A'B'C'=\angle XB'A'+\angle XB'C'=\angle XAB+\angle XCB=\angle XCD+\angle XCB=\angle BCD.$$

Similarly, the corresponding angles of quadrilaterals $ABCD$ and $D'A'B'C'$ are equal.

Moreover, we have

$$A'B'\cdot C'D'=\frac{AB}{XA\cdot XB}\cdot\frac{CD}{XC\cdot XD}=\frac{BC}{XB\cdot XC}\cdot\frac{DA}{XD\cdot DA}=B'C'\cdot D'A'.$$

![](WW.IMOSHL.2018.G6D.png)

Now we need the following Lemma.

*Lemma.* Assume that the corresponding angles of convex quadrilaterals $XYZT$ and $X'Y'Z'T'$ are equal, and that $XY\cdot ZT=YZ\cdot TX$ and $X'Y'\cdot Z'T'=Y'Z'\cdot T'X'$. Then the two quadrilaterals are similar.

*Proof.* Take the quadrilateral $XYZ_1T_1$ similar to $X'Y'Z'T'$ and sharing the side $XY$ with $XYZT$, such that $Z_1$ and $T_1$ lie on the rays $YZ$ and $XT$, respectively, and $Z_1T_1\parallel ZT$. We need to prove that $Z_1=Z$ and $T_1=T$. Assume the contrary. Without loss of generality, $TX>XT_1$. Let segments $XZ$ and $Z_1T_1$ intersect at $U$. We have

$$\frac{T_1X}{T_1Z_1}<\frac{T_1X}{T_1U}=\frac{TX}{ZT}=\frac{XY}{YZ}<\frac{XY}{YZ_1},$$

thus $T_1X\cdot YZ_1<T_1Z_1\cdot XY$. A contradiction.

![](WW.IMOSHL.2018.G6E.png)

It follows from the Lemma that the quadrilaterals $ABCD$ and $D'A'B'C'$ are similar, hence

$$\frac{BC}{AB}=\frac{A'B'}{D'A'}=\frac{AB}{XA\cdot XB}\cdot\frac{XD\cdot XA}{DA}=\frac{AB}{AD}\cdot\frac{XD}{XB},$$

and therefore

$$\frac{XB}{XD}=\frac{AB^2}{BC\cdot AD}=\frac{AB^2}{AB\cdot CD}=\frac{AB}{CD}.$$

We obtain $(1)$, as desired; $(2)$ is proved similarly.

### Comment

Part $1$ is an easy one, while part $2$ seems to be crucial. On the other hand, after the proof of the similarity $D'A'B'C'\sim ABCD$ one may finish the solution in different ways, e.g., as follows. The similarity taking $D'A'B'C'$ to $ABCD$ maps $X$ to the point $X'$ *isogonally conjugate* of $X$ with respect to $ABCD$ (i.e. to the point $X'$ inside $ABCD$ such that $\angle BAX=\angle DAX'$, $\angle CBX=\angle ABX'$, $\angle DCX=\angle BCX'$, $\angle ADX=\angle CDX'$). It is known that the required equality $\angle AXB+\angle CXD=180^\circ$ is one of known conditions on a point $X$ inside $ABCD$ equivalent to the existence of its isogonal conjugate.



# <lo-sample/> WW.IMOSHL.2018.G7

Let $O$ be the circumcentre, and $\Omega$ be the circumcircle of an acute-angled triangle $ABC$. Let $P$ be an arbitrary point on $\Omega$, distinct from $A$, $B$, $C$, and their antipodes in $\Omega$. Denote the circumcentres of the triangles $AOP$, $BOP$, and $COP$ by $O_A$, $O_B$, and $O_C$, respectively. The lines $\ell_A$, $\ell_B$, and $\ell_C$ perpendicular to $BC$, $CA$, and $AB$ pass through $O_A$, $O_B$, and $O_C$, respectively. Prove that the circumcircle of the triangle formed by $\ell_A$, $\ell_B$, and $\ell_C$ is tangent to the line $OP$.

<small>

* domain:Geom
* source:Russia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

As usual, we denote the directed angle between the lines $a$ and $b$ by $\measuredangle(a,b)$. We frequently use the fact that $a_1\perp a_2$ and $b_1\perp b_2$ yield $\measuredangle(a_1,b_1)=\measuredangle(a_2,b_2)$.

Let the lines $\ell_B$ and $\ell_C$ meet at $L_A$; define the points $L_B$ and $L_C$ similarly. Note that the sidelines of the triangle $L_AL_BL_C$ are perpendicular to the corresponding sidelines of $ABC$. Points $O_A$, $O_B$, $O_C$ are located on the corresponding sidelines of $L_AL_BL_C$; moreover, $O_A$, $O_B$, $O_C$ all lie on the perpendicular bisector of $OP$.

![](WW.IMOSHL.2018.G7A.png)

*Claim 1.* The points $L_B$, $P$, $O_A$, and $O_C$ are concyclic.

*Proof.* Since $O$ is symmetric to $P$ in $O_AO_C$, we have

$$\measuredangle(O_AP,O_CP)=\measuredangle(O_CO,O_AO)=\measuredangle(CP,AP)=\measuredangle(CB,AB)=\measuredangle(O_AL_B,O_CL_B).$$

Denote the circle through $L_B$, $P$, $O_A$, and $O_C$ by $\omega_B$. Define the circles $\omega_A$ and $\omega_C$ similarly.

*Claim 2.* The circumcircle of the triangle $L_AL_BL_C$ passes through $P$.

*Proof.* From cyclic quadruples of points in the circles $\omega_B$ and $\omega_C$, we have

$$\begin{aligned}
\measuredangle(L_CL_A,L_CP)&=\measuredangle(L_CO_B,L_CP)=\measuredangle(O_AO_B,O_AP)\\
&=\measuredangle(O_AO_C,O_AP)=\measuredangle(L_BO_C,L_BP)=\measuredangle(L_BL_A,L_BP).
\end{aligned}$$

*Claim 3.* The points $P$, $L_C$, and $C$ are collinear.

*Proof.* We have $\measuredangle(PL_C,L_CL_A)=\measuredangle(PL_C,L_CO_B)=\measuredangle(PO_A,O_AO_B)$. Further, since $O_A$ is the centre of the circle $AOP$, $\measuredangle(PO_A,O_AO_B)=\measuredangle(PA,AO)$. As $O$ is the circumcentre of the triangle $PCA$, $\measuredangle(PA,AO)=\pi/2-\measuredangle(CA,CP)=\measuredangle(CP,L_CL_A)$. We obtain $\measuredangle(PL_C,L_CL_A)=\measuredangle(CP,L_CL_A)$, which shows that $P\in CL_C$.

Similarly, the points $P$, $L_A$, $A$ are collinear, and the points $P$, $L_B$, $B$ are also collinear. Finally, the computation above also shows that

$$\measuredangle(OP,PL_A)=\measuredangle(PA,AO)=\measuredangle(PL_C,L_CL_A),$$

which means that $OP$ is tangent to the circle $PL_AL_BL_C$.

### Comment 1

The proof of Claim $2$ may be replaced by the following remark: since $P$ belongs to the circles $\omega_A$ and $\omega_C$, $P$ is the Miquel point of the four lines $\ell_A$, $\ell_B$, $\ell_C$, and $O_AO_BO_C$.

### Comment 2

Claims $2$ and $3$ can be proved in several different ways and, in particular, in the reverse order.

Claim $3$ implies that the triangles $ABC$ and $L_AL_BL_C$ are perspective with perspector $P$. Claim $2$ can be derived from this observation using spiral similarity. Consider the centre $Q$ of the spiral similarity that maps $ABC$ to $L_AL_BL_C$. From known spiral similarity properties, the points $L_A,L_B,P,Q$ are concyclic, and so are $L_A,L_C,P,Q$.

### Comment 3

The final conclusion can also be proved it terms of spiral similarity: the spiral similarity with centre $Q$ located on the circle $ABC$ maps the circle $ABC$ to the circle $PL_AL_BL_C$. Thus these circles are orthogonal.

### Comment 4

Notice that the homothety with centre $O$ and ratio $2$ takes $O_A$ to $A'$ that is the common point of tangents to $\Omega$ at $A$ and $P$. Similarly, let this homothety take $O_B$ to $B'$ and $O_C$ to $C'$. Let the tangents to $\Omega$ at $B$ and $C$ meet at $A''$, and define the points $B''$ and $C''$ similarly. Now, replacing labels $O$ with $I$, $\Omega$ with $\omega$, and swapping labels $A\leftrightarrow A''$, $B\leftrightarrow B''$, $C\leftrightarrow C''$ we obtain the following

**Reformulation.** Let $\omega$ be the incircle, and let $I$ be the incentre of a triangle $ABC$. Let $P$ be a point of $\omega$ (other than the points of contact of $\omega$ with the sides of $ABC$). The tangent to $\omega$ at $P$ meets the lines $AB$, $BC$, and $CA$ at $A'$, $B'$, and $C'$, respectively. Line $\ell_A$ parallel to the internal angle bisector of $\angle BAC$ passes through $A'$; define lines $\ell_B$ and $\ell_C$ similarly. Prove that the line $IP$ is tangent to the circumcircle of the triangle formed by $\ell_A$, $\ell_B$, and $\ell_C$.

Though this formulation is equivalent to the original one, it seems more challenging, since the point of contact is now “hidden”.



# <lo-sample/> WW.IMOSHL.2018.N1

Determine all pairs $(n,k)$ of distinct positive integers such that there exists a positive integer $s$ for which the numbers of divisors of $sn$ and of $sk$ are equal.

<small>

* domain:NT
* source:Ukraine
* questionType:QTY_FindAll
* responseFormat:RSP_SolutionFull
* answer:All pairs $(n,k)$ such that $n\nmid k$ and $k\nmid n$.

</small>

## Solution-1

**Answer:** All pairs $(n,k)$ such that $n\nmid k$ and $k\nmid n$.

As usual, the number of divisors of a positive integer $n$ is denoted by $d(n)$. If $n=\prod_i p_i^{\alpha_i}$ is the prime factorisation of $n$, then $d(n)=\prod_i(\alpha_i+1)$.

We start by showing that one cannot find any suitable number $s$ if $k\mid n$ or $n\mid k$ (and $k\ne n$). Suppose that $n\mid k$, and choose any positive integer $s$. Then the set of divisors of $sn$ is a proper subset of that of $sk$, hence $d(sn)<d(sk)$. Therefore, the pair $(n,k)$ does not satisfy the problem requirements. The case $k\mid n$ is similar.

Now assume that $n\nmid k$ and $k\nmid n$. Let $p_1,\ldots,p_t$ be all primes dividing $nk$, and consider the prime factorisations

$$n=\prod_{i=1}^{t}p_i^{\alpha_i}\quad\text{and}\quad k=\prod_{i=1}^{t}p_i^{\beta_i}.$$

It is reasonable to search for the number $s$ having the form

$$s=\prod_{i=1}^{t}p_i^{\gamma_i}.$$

The (nonnegative integer) exponents $\gamma_i$ should be chosen so as to satisfy

$$\frac{d(sn)}{d(sk)}=\prod_{i=1}^{t}\frac{\alpha_i+\gamma_i+1}{\beta_i+\gamma_i+1}=1. \tag{1}$$

First of all, if $\alpha_i=\beta_i$ for some $i$, then, regardless of the value of $\gamma_i$, the corresponding factor in $(1)$ equals $1$ and does not affect the product. So we may assume that there is no such index $i$. For the other factors in $(1)$, the following lemma is useful.

*Lemma.* Let $\alpha>\beta$ be nonnegative integers. Then, for every integer $M\geqslant\beta+1$, there exists a nonnegative integer $\gamma$ such that

$$\frac{\alpha+\gamma+1}{\beta+\gamma+1}=1+\frac{1}{M}=\frac{M+1}{M}.$$

*Proof.*

$$\frac{\alpha+\gamma+1}{\beta+\gamma+1}=1+\frac{1}{M}\iff\frac{\alpha-\beta}{\beta+\gamma+1}=\frac{1}{M}\iff\gamma=M(\alpha-\beta)-(\beta+1)\geqslant0.$$

Now we can finish the solution. Without loss of generality, there exists an index $u$ such that $\alpha_i>\beta_i$ for $i=1,2,\ldots,u$, and $\alpha_i<\beta_i$ for $i=u+1,\ldots,t$. The conditions $n\nmid k$ and $k\nmid n$ mean that $1\leqslant u\leqslant t-1$.

Choose an integer $X$ greater than all the $\alpha_i$ and $\beta_i$. By the lemma, we can define the numbers $\gamma_i$ so as to satisfy

$$\begin{aligned}
\frac{\alpha_i+\gamma_i+1}{\beta_i+\gamma_i+1}&=\frac{uX+i}{uX+i-1} &&\text{for }i=1,2,\ldots,u,\text{ and}\\
\frac{\beta_{u+i}+\gamma_{u+i}+1}{\alpha_{u+i}+\gamma_{u+i}+1}&=\frac{(t-u)X+i}{(t-u)X+i-1} &&\text{for }i=1,2,\ldots,t-u.
\end{aligned}$$

Then we will have

$$\frac{d(sn)}{d(sk)}=\prod_{i=1}^{u}\frac{uX+i}{uX+i-1}\cdot\prod_{i=1}^{t-u}\frac{(t-u)X+i-1}{(t-u)X+i}=\frac{u(X+1)}{uX}\cdot\frac{(t-u)X}{(t-u)(X+1)}=1,$$

as required.

### Comment

The lemma can be used in various ways, in order to provide a suitable value of $s$. In particular, one may apply induction on the number $t$ of prime factors, using identities like

$$\frac{n}{n-1}=\frac{n^2}{n^2-1}\cdot\frac{n+1}{n}.$$



# <lo-sample/> WW.IMOSHL.2018.N2

Let $n>1$ be a positive integer. Each cell of an $n\times n$ table contains an integer. Suppose that the following conditions are satisfied:

(i) Each number in the table is congruent to $1$ modulo $n$;

(ii) The sum of numbers in any row, as well as the sum of numbers in any column, is congruent to $n$ modulo $n^2$.

Let $R_i$ be the product of the numbers in the $i^{\text{th}}$ row, and $C_j$ be the product of the numbers in the $j^{\text{th}}$ column. Prove that the sums $R_1+\cdots+R_n$ and $C_1+\cdots+C_n$ are congruent modulo $n^4$.

<small>

* domain:NT
* source:Indonesia
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Let $A_{i,j}$ be the entry in the $i^{\text{th}}$ row and the $j^{\text{th}}$ column; let $P$ be the product of all $n^2$ entries. For convenience, denote $a_{i,j}=A_{i,j}-1$ and $r_i=R_i-1$. We show that

$$\sum_{i=1}^{n}R_i\equiv(n-1)+P\pmod{n^4}.\tag{1}$$

Due to symmetry of the problem conditions, the sum of all the $C_j$ is also congruent to $(n-1)+P$ modulo $n^4$, whence the conclusion.

By condition $(i)$, the number $n$ divides $a_{i,j}$ for all $i$ and $j$. So, every product of at least two of the $a_{i,j}$ is divisible by $n^2$, hence

$$R_i=\prod_{j=1}^{n}(1+a_{i,j})=1+\sum_{j=1}^{n}a_{i,j}+\sum_{1\leqslant j_1<j_2\leqslant n}a_{i,j_1}a_{i,j_2}+\cdots\equiv 1+\sum_{j=1}^{n}a_{i,j}\equiv 1-n+\sum_{j=1}^{n}A_{i,j}\pmod{n^2}$$

for every index $i$. Using condition $(ii)$, we obtain $R_i\equiv 1\pmod{n^2}$, and so $n^2\mid r_i$.

Therefore, every product of at least two of the $r_i$ is divisible by $n^4$. Repeating the same argument, we obtain

$$P=\prod_{i=1}^{n}R_i=\prod_{i=1}^{n}(1+r_i)\equiv 1+\sum_{i=1}^{n}r_i\pmod{n^4},$$

whence

$$\sum_{i=1}^{n}R_i=n+\sum_{i=1}^{n}r_i\equiv n+(P-1)\pmod{n^4},$$

as desired.

### Comment

The original version of the problem statement contained also the condition

(iii) The product of all the numbers in the table is congruent to $1$ modulo $n^4$.

This condition appears to be superfluous, so it was omitted.


## Solution-2

We present a more straightforward (though lengthier) way to establish $(1)$. We also use the notation of $a_{i,j}$.

By condition $(i)$, all the $a_{i,j}$ are divisible by $n$. Therefore, we have

$$\begin{aligned}
P=\prod_{i=1}^{n}\prod_{j=1}^{n}(1+a_{i,j})&\equiv 1+\sum_{(i,j)}a_{i,j}+\sum_{(i_1,j_1),(i_2,j_2)}a_{i_1,j_1}a_{i_2,j_2}\\
&\quad+\sum_{(i_1,j_1),(i_2,j_2),(i_3,j_3)}a_{i_1,j_1}a_{i_2,j_2}a_{i_3,j_3}\pmod{n^4},
\end{aligned}$$

where the last two sums are taken over all unordered pairs/triples of *pairwise different* pairs $(i,j)$; such conventions are applied throughout the solution.

Similarly,

$$\sum_{i=1}^{n} R_i=\sum_{i=1}^{n}\prod_{j=1}^{n}(1+a_{i,j})\equiv n+\sum_i\sum_j a_{i,j}+\sum_i\sum_{j_1,j_2}a_{i,j_1}a_{i,j_2}+\sum_i\sum_{j_1,j_2,j_3}a_{i,j_1}a_{i,j_2}a_{i,j_3}\pmod{n^4}.$$

Therefore,

$$\begin{aligned}
P+(n-1)-\sum_i R_i \equiv {}& \sum_{\substack{(i_1,j_1),(i_2,j_2)\\ i_1\ne i_2}}a_{i_1,j_1}a_{i_2,j_2}+\sum_{\substack{(i_1,j_1),(i_2,j_2),(i_3,j_3)\\ i_1\ne i_2\ne i_3\ne i_1}}a_{i_1,j_1}a_{i_2,j_2}a_{i_3,j_3}\\
&+\sum_{\substack{(i_1,j_1),(i_2,j_2),(i_3,j_3)\\ i_1\ne i_2=i_3}}a_{i_1,j_1}a_{i_2,j_2}a_{i_3,j_3}\pmod{n^4}.
\end{aligned}$$

We show that in fact each of the three sums appearing in the right-hand part of this congruence is divisible by $n^4$; this yields $(1)$. Denote those three sums by $\Sigma_1$, $\Sigma_2$, and $\Sigma_3$ in order of appearance. Recall that by condition $(ii)$ we have

$$\sum_j a_{i,j}\equiv 0\pmod{n^2}\qquad\text{for all indices }i.$$

For every two indices $i_1<i_2$ we have

$$\sum_{j_1}\sum_{j_2}a_{i_1,j_1}a_{i_2,j_2}=\left(\sum_{j_1}a_{i_1,j_1}\right)\cdot\left(\sum_{j_2}a_{i_2,j_2}\right)\equiv 0\pmod{n^4},$$

since each of the two factors is divisible by $n^2$. Summing over all pairs $(i_1,i_2)$ we obtain $n^4\mid\Sigma_1$.

Similarly, for every three indices $i_1<i_2<i_3$ we have

$$\sum_{j_1}\sum_{j_2}\sum_{j_3}a_{i_1,j_1}a_{i_2,j_2}a_{i_3,j_3}=\left(\sum_{j_1}a_{i_1,j_1}\right)\cdot\left(\sum_{j_2}a_{i_2,j_2}\right)\cdot\left(\sum_{j_3}a_{i_3,j_3}\right)$$

which is divisible even by $n^6$. Hence $n^4\mid\Sigma_2$.

Finally, for every indices $i_1\ne i_2=i_3$ and $j_2<j_3$ we have

$$a_{i_2,j_2}\cdot a_{i_2,j_3}\cdot\sum_{j_1}a_{i_1,j_1}\equiv 0\pmod{n^4},$$

since the three factors are divisible by $n$, $n$, and $n^2$, respectively. Summing over all $4$-tuples of indices $(i_1,i_2,j_2,j_3)$ we get $n^4\mid\Sigma_3$.



# <lo-sample/> WW.IMOSHL.2018.N3

Define the sequence $a_0,a_1,a_2,\ldots$ by $a_n=2^n+2^{\lfloor n/2\rfloor}$. Prove that there are infinitely many terms of the sequence which can be expressed as a sum of (two or more) distinct terms of the sequence, as well as infinitely many of those which cannot be expressed in such a way.

<small>

* domain:NT
* source:Serbia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Call a nonnegative integer *representable* if it equals the sum of several (possibly $0$ or $1$) distinct terms of the sequence. We say that two nonnegative integers $b$ and $c$ are *equivalent* (written as $b\sim c$) if they are either both representable or both non-representable.

One can easily compute

$$S_{n-1}:=a_0+\cdots+a_{n-1}=2^n+2^{\lceil n/2\rceil}+2^{\lfloor n/2\rfloor}-3.$$

Indeed, we have $S_n-S_{n-1}=2^n+2^{\lfloor n/2\rfloor}=a_n$ so we can use the induction. In particular, $S_{2k-1}=2^{2k}+2^{k+1}-3$.

Note that, if $n\geqslant 3$, then $2^{\lceil n/2\rceil}\geqslant 2^2>3$, so

$$S_{n-1}=2^n+2^{\lceil n/2\rceil}+2^{\lfloor n/2\rfloor}-3>2^n+2^{\lfloor n/2\rfloor}=a_n.$$

Also notice that $S_{n-1}-a_n=2^{\lceil n/2\rceil}-3<a_n$.

The main tool of the solution is the following claim.

*Claim 1.* Assume that $b$ is a positive integer such that $S_{n-1}-a_n<b<a_n$ for some $n\geqslant 3$. Then $b\sim S_{n-1}-b$.

*Proof.* As seen above, we have $S_{n-1}>a_n$. Denote $c=S_{n-1}-b$; then $S_{n-1}-a_n<c<a_n$, so the roles of $b$ and $c$ are symmetrical.

Assume that $b$ is representable. The representation cannot contain $a_i$ with $i\geqslant n$, since $b<a_n$. So $b$ is the sum of some subset of $\{a_0,a_1,\ldots,a_{n-1}\}$; then $c$ is the sum of the complement. The converse is obtained by swapping $b$ and $c$.

We also need the following version of this claim.

*Claim 2.* For any $n\geqslant 3$, the number $a_n$ can be represented as a sum of two or more distinct terms of the sequence if and only if $S_{n-1}-a_n=2^{\lceil n/2\rceil}-3$ is representable.

*Proof.* Denote $c=S_{n-1}-a_n<a_n$. If $a_n$ satisfies the required condition, then it is the sum of some subset of $\{a_0,a_1,\ldots,a_{n-1}\}$; then $c$ is the sum of the complement. Conversely, if $c$ is representable, then its representation consists only of the numbers from $\{a_0,\ldots,a_{n-1}\}$, so $a_n$ is the sum of the complement.

By Claim $2$, in order to prove the problem statement, it suffices to find infinitely many representable numbers of the form $2^t-3$, as well as infinitely many non-representable ones.

*Claim 3.* For every $t\geqslant 3$, we have $2^t-3\sim 2^{4t-6}-3$, and $2^{4t-6}-3>2^t-3$.

*Proof.* The inequality follows from $t\geqslant 3$. In order to prove the equivalence, we apply Claim $1$ twice in the following manner.

First, since $S_{2t-3}-a_{2t-2}=2^{t-1}-3<2^t-3<2^{2t-2}+2^{t-1}=a_{2t-2}$, by Claim $1$ we have $2^t-3\sim S_{2t-3}-(2^t-3)=2^{2t-2}$.

Second, since $S_{4t-7}-a_{4t-6}=2^{2t-3}-3<2^{2t-2}<2^{4t-6}+2^{2t-3}=a_{4t-6}$, by Claim $1$ we have $2^{2t-2}\sim S_{4t-7}-2^{2t-2}=2^{4t-6}-3$.

Therefore, $2^t-3\sim 2^{2t-2}\sim 2^{4t-6}-3$, as required.

Now it is easy to find the required numbers. Indeed, the number $2^3-3=5=a_0+a_1$ is representable, so Claim $3$ provides an infinite sequence of representable numbers

$$2^3-3\sim 2^6-3\sim 2^{18}-3\sim\cdots\sim 2^t-3\sim 2^{4t-6}-3\sim\cdots.$$

On the other hand, the number $2^7-3=125$ is non-representable (since by Claim $1$ we have $125\sim S_6-125=24\sim S_4-24=17\sim S_3-17=4$ which is clearly non-representable). So Claim $3$ provides an infinite sequence of non-representable numbers

$$2^7-3\sim 2^{22}-3\sim 2^{82}-3\sim\cdots\sim 2^t-3\sim 2^{4t-6}-3\sim\cdots.$$


## Solution-2

We keep the notion of representability and the notation $S_n$ from the previous solution. We say that an index $n$ is *good* if $a_n$ writes as a sum of smaller terms from the sequence $a_0,a_1,\ldots$. Otherwise we say it is *bad*. We must prove that there are infinitely many good indices, as well as infinitely many bad ones.

**Lemma 1.** If $m\geqslant 0$ is an integer, then $4^m$ is representable if and only if either of $2m+1$ and $2m+2$ is good.

*Proof.* The case $m=0$ is obvious, so we may assume that $m\geqslant 1$. Let $n=2m+1$ or $2m+2$. Then $n\geqslant 3$. We notice that

$$S_{n-1}<a_{n-2}+a_n.$$

The inequality writes as $2^n+2^{\lceil n/2\rceil}+2^{\lfloor n/2\rfloor}-3<2^n+2^{\lfloor n/2\rfloor}+2^{n-2}+2^{\lfloor n/2\rfloor-1}$, i.e. as $2^{\lceil n/2\rceil}<2^{n-2}+2^{\lfloor n/2\rfloor-1}+3$. If $n\geqslant 4$, then $n/2\leqslant n-2$, so $\lceil n/2\rceil\leqslant n-2$ and $2^{\lceil n/2\rceil}\leqslant 2^{n-2}$. For $n=3$ the inequality verifies separately.

If $n$ is good, then $a_n$ writes as $a_n=a_{i_1}+\cdots+a_{i_r}$, where $r\geqslant 2$ and $i_1<\cdots<i_r<n$. Then $i_r=n-1$ and $i_{r-1}=n-2$, for if $n-1$ or $n-2$ is missing from the sequence $i_1,\ldots,i_r$, then $a_{i_1}+\cdots+a_{i_r}\leqslant a_0+\cdots+a_{n-3}+a_{n-1}=S_{n-1}-a_{n-2}<a_n$. Thus, if $n$ is good, then both $a_n-a_{n-1}$ and $a_n-a_{n-1}-a_{n-2}$ are representable.

We now consider the cases $n=2m+1$ and $n=2m+2$ separately.

If $n=2m+1$, then $a_n-a_{n-1}=a_{2m+1}-a_{2m}=(2^{2m+1}+2^m)-(2^{2m}+2^m)=2^{2m}$. So we proved that, if $2m+1$ is good, then $2^{2m}$ is representable. Conversely, if $2^{2m}$ is representable, then $2^{2m}<a_{2m}$, so $2^{2m}$ is a sum of some distinct terms $a_i$ with $i<2m$. It follows that $a_{2m+1}=a_{2m}+2^{2m}$ writes as $a_{2m}$ plus a sum of some distinct terms $a_i$ with $i<2m$. Hence $2m+1$ is good.

If $n=2m+2$, then $a_n-a_{n-1}-a_{n-2}=a_{2m+2}-a_{2m+1}-a_{2m}=(2^{2m+2}+2^{m+1})-(2^{2m+1}+2^m)-(2^{2m}+2^m)=2^{2m}$. So we proved that, if $2m+2$ is good, then $2^{2m}$ is representable. Conversely, if $2^{2m}$ is representable, then, as seen in the previous case, it writes as a sum of some distinct terms $a_i$ with $i<2m$. Hence $a_{2m+2}=a_{2m+1}+a_{2m}+2^{2m}$ writes as $a_{2m+1}+a_{2m}$ plus a sum of some distinct terms $a_i$ with $i<2m$. Thus $2m+2$ is good.

**Lemma 2.** If $k\geqslant 2$, then $2^{4k-2}$ is representable if and only if $2^{k+1}$ is representable.

In particular, if $s\geqslant 2$, then $4^s$ is representable if and only if $4^{4s-3}$ is representable. Also, $4^{4s-3}>4^s$.

*Proof.* We have $2^{4k-2}<a_{4k-2}$, so in a representation of $2^{4k-2}$ we can have only terms $a_i$ with $i\leqslant 4k-3$. Notice that

$$a_0+\cdots+a_{4k-3}=2^{4k-2}+2^{2k}-3<2^{4k-2}+2^{2k}+2^k=2^{4k-2}+a_{2k}.$$

Hence, any representation of $2^{4k-2}$ must contain all terms from $a_{2k}$ to $a_{4k-3}$. (If any of these terms is missing, then the sum of the remaining ones is $\leqslant (a_0+\cdots+a_{4k-3})-a_{2k}<2^{4k-2}$.) Hence, if $2^{4k-2}$ is representable, then $2^{4k-2}-\sum_{i=2k}^{4k-3}a_i$ is representable. But

$$2^{4k-2}-\sum_{i=2k}^{4k-3}a_i=2^{4k-2}-(S_{4k-3}-S_{2k-1})=2^{4k-2}-(2^{4k-2}+2^{2k}-3)+(2^{2k}+2^{k+1}-3)=2^{k+1}.$$

So, if $2^{4k-2}$ is representable, then $2^{k+1}$ is representable. Conversely, if $2^{k+1}$ is representable, then $2^{k+1}<2^{2k}+2^k=a_{2k}$, so $2^{k+1}$ writes as a sum of some distinct terms $a_i$ with $i<2k$. It follows that $2^{4k-2}=\sum_{i=2k}^{4k-3}a_i+2^{k+1}$ writes as $a_{4k-3}+a_{4k-4}+\cdots+a_{2k}$ plus the sum of some distinct terms $a_i$ with $i<2k$. Hence $2^{4k-2}$ is representable.

For the second statement, if $s\geqslant 2$, then we just take $k=2s-1$ and we notice that $2^{k+1}=4^s$ and $2^{4k-2}=4^{4s-3}$. Also, $s\geqslant 2$ implies that $4s-3>s$.

Now $4^2=a_2+a_3$ is representable, whereas $4^6=4096$ is not. Indeed, note that $4^6=2^{12}<a_{12}$, so the only available terms for a representation are $a_0,\ldots,a_{11}$, i.e., $2$, $3$, $6$, $10$, $20$, $36$, $72$, $136$, $272$, $528$, $1056$, $2080$. Their sum is $S_{11}=4221$, which exceeds $4096$ by $125$. Then any representation of $4096$ must contain all the terms from $a_0,\ldots,a_{11}$ that are greater that $125$, i.e., $136$, $272$, $528$, $1056$, $2080$. Their sum is $4072$. Since $4096-4072=24$ and $24$ is clearly not representable, $4096$ is non-representable as well.

Starting with these values of $m$, by using Lemma $2$, we can obtain infinitely many representable powers of $4$, as well as infinitely many non-representable ones. By Lemma $1$, this solves our problem.



# <lo-sample/> WW.IMOSHL.2018.N4

Let $a_1, a_2, \ldots, a_n, \ldots$ be a sequence of positive integers such that

$$\frac{a_1}{a_2}+\frac{a_2}{a_3}+\cdots+\frac{a_{n-1}}{a_n}+\frac{a_n}{a_1}$$

is an integer for all $n \geqslant k$, where $k$ is some positive integer. Prove that there exists a positive integer $m$ such that $a_n=a_{n+1}$ for all $n \geqslant m$.

<small>

* domain:NT
* source:Mongolia
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

The argument hinges on the following two facts: Let $a$, $b$, $c$ be positive integers such that $N=b/c+(c-b)/a$ is an integer.

(1) If $\gcd(a,c)=1$, then $c$ divides $b$; and

(2) If $\gcd(a,b,c)=1$, then $\gcd(a,b)=1$.

To prove **(1)**, write $ab=c(aN+b-c)$. Since $\gcd(a,c)=1$, it follows that $c$ divides $b$. To prove **(2)**, write $c^2-bc=a(cN-b)$ to infer that $a$ divides $c^2-bc$. Letting $d=\gcd(a,b)$, it follows that $d$ divides $c^2$, and since the two are relatively prime by hypothesis, $d=1$.

Now, let $s_n=a_1/a_2+a_2/a_3+\cdots+a_{n-1}/a_n+a_n/a_1$, let $\delta_n=\gcd(a_1,a_n,a_{n+1})$ and write

$$s_{n+1}-s_n=\frac{a_n}{a_{n+1}}+\frac{a_{n+1}-a_n}{a_1}=\frac{a_n/\delta_n}{a_{n+1}/\delta_n}+\frac{a_{n+1}/\delta_n-a_n/\delta_n}{a_1/\delta_n}.$$

Let $n \geqslant k$. Since $\gcd(a_1/\delta_n,a_n/\delta_n,a_{n+1}/\delta_n)=1$, it follows by **(2)** that $\gcd(a_1/\delta_n,a_n/\delta_n)=1$. Let $d_n=\gcd(a_1,a_n)$. Then $d_n=\delta_n\cdot\gcd(a_1/\delta_n,a_n/\delta_n)=\delta_n$, so $d_n$ divides $a_{n+1}$, and therefore $d_n$ divides $d_{n+1}$.

Consequently, from some rank on, the $d_n$ form a nondecreasing sequence of integers not exceeding $a_1$, so $d_n=d$ for all $n \geqslant \ell$, where $\ell$ is some positive integer.

Finally, since $\gcd(a_1/d,a_{n+1}/d)=1$, it follows by **(1)** that $a_{n+1}/d$ divides $a_n/d$, so $a_n \geqslant a_{n+1}$ for all $n \geqslant \ell$. The conclusion follows.


## Solution-2

We use the same notation $s_n$. This time, we explore the exponents of primes in the prime factorizations of the $a_n$ for $n \geqslant k$.

To start, for every $n \geqslant k$, we know that the number

$$s_{n+1}-s_n=\frac{a_n}{a_{n+1}}+\frac{a_{n+1}}{a_1}-\frac{a_n}{a_1} \tag{*}$$

is integer. Multiplying it by $a_1$ we obtain that $a_1a_n/a_{n+1}$ is integer as well, so that $a_{n+1}\mid a_1a_n$. This means that $a_n\mid a_1^{n-k}a_k$, so all prime divisors of $a_n$ are among those of $a_1a_k$. There are finitely many such primes; therefore, it suffices to prove that the exponent of each of them in the prime factorization of $a_n$ is eventually constant.

Choose any prime $p\mid a_1a_k$. Recall that $v_p(q)$ is the standard notation for the exponent of $p$ in the prime factorization of a nonzero rational number $q$. Say that an index $n \geqslant k$ is *large* if $v_p(a_n)\geqslant v_p(a_1)$. We separate two cases.

*Case 1: There exists a large index $n$.*

If $v_p(a_{n+1})<v_p(a_1)$, then $v_p(a_n/a_{n+1})$ and $v_p(a_n/a_1)$ are nonnegative, while $v_p(a_{n+1}/a_1)<0$; hence $(*)$ cannot be an integer. This contradiction shows that index $n+1$ is also large.

On the other hand, if $v_p(a_{n+1})>v_p(a_n)$, then $v_p(a_n/a_{n+1})<0$, while $v_p((a_{n+1}-a_n)/a_1)\geqslant 0$, so $(*)$ is not integer again. Thus, $v_p(a_1)\leqslant v_p(a_{n+1})\leqslant v_p(a_n)$.

The above arguments can now be applied successively to indices $n+1$, $n+2$, $\ldots$, showing that all the indices greater than $n$ are large, and the sequence $v_p(a_n),v_p(a_{n+1}),v_p(a_{n+2}),\ldots$ is nonincreasing — hence eventually constant.

*Case 2: There is no large index.*

We have $v_p(a_1)>v_p(a_n)$ for all $n\geqslant k$. If we had $v_p(a_{n+1})<v_p(a_n)$ for some $n\geqslant k$, then $v_p(a_{n+1}/a_1)<v_p(a_n/a_1)<0<v_p(a_n/a_{n+1})$ which would also yield that $(*)$ is not integer. Therefore, in this case the sequence $v_p(a_k),v_p(a_{k+1}),v_p(a_{k+2}),\ldots$ is nondecreasing and bounded by $v_p(a_1)$ from above; hence it is also eventually constant.

### Comment

Given any positive odd integer $m$, consider the $m$-tuple $(2,2^2,\ldots,2^{m-1},2^m)$. Appending an infinite string of $1$’s to this $m$-tuple yields an eventually constant sequence of integers satisfying the condition in the statement, and shows that the rank from which the sequence stabilises may be arbitrarily large.

There are more sophisticated examples. The solution to part **(b)** of **10532**, *Amer. Math. Monthly*, Vol. $105$ No. $8$ (Oct. $1998$), $775$–$777$ (available at https://www.jstor.org/stable/2589009), shows that, for every integer $m\geqslant 5$, there exists an $m$-tuple $(a_1,a_2,\ldots,a_m)$ of pairwise distinct positive integers such that $\gcd(a_1,a_2)=\gcd(a_2,a_3)=\cdots=\gcd(a_{m-1},a_m)=\gcd(a_m,a_1)=1$, and the sum $a_1/a_2+a_2/a_3+\cdots+a_{m-1}/a_m+a_m/a_1$ is an integer. Letting $a_{m+k}=a_1$, $k=1,2,\ldots$, extends such an $m$-tuple to an eventually constant sequence of positive integers satisfying the condition in the statement of the problem at hand.

Here is the example given by the proposers of **10532**. Let $b_1=2$, let $b_{k+1}=1+b_1\cdots b_k=1+b_k(b_k-1)$, $k\geqslant 1$, and set $B_m=b_1\cdots b_{m-4}=b_{m-3}-1$. The $m$-tuple $(a_1,a_2,\ldots,a_m)$ defined below satisfies the required conditions:

$$\begin{aligned}
a_1&=1,\quad a_2=(8B_m+1)B_m+8,\quad a_3=8B_m+1,\quad a_k=b_{m-k}\quad\text{for }4\leqslant k\leqslant m-1,\\
a_m&=\frac{a_2}{2}\cdot a_3\cdot\frac{B_m}{2}
=\left(\frac12(8B_m+1)B_m+4\right)\cdot(8B_m+1)\cdot\frac{B_m}{2}.
\end{aligned}$$

It is readily checked that $a_1<a_{m-1}<a_{m-2}<\cdots<a_3<a_2<a_m$. For further details we refer to the solution mentioned above. Acquaintance with this example (or more elaborated examples derived from) offers no advantage in tackling the problem.



# <lo-sample/> WW.IMOSHL.2018.N5

Four positive integers $x$, $y$, $z$, and $t$ satisfy the relations

$$xy-zt=x+y=z+t. \tag{*}$$

Is it possible that both $xy$ and $zt$ are perfect squares?

<small>

* domain:NT
* source:Russia
* questionType:QTY_DecideExistence
* responseFormat:RSP_SolutionFull
* answer:No.

</small>

## Solution-1

**Answer:** No.

Arguing indirectly, assume that $xy=a^2$ and $zt=c^2$ with $a,c>0$.

Suppose that the number $x+y=z+t$ is odd. Then $x$ and $y$ have opposite parity, as well as $z$ and $t$. This means that both $xy$ and $zt$ are even, as well as $xy-zt=x+y$; a contradiction. Thus, $x+y$ is even, so the number $s=\frac{x+y}{2}=\frac{z+t}{2}$ is a positive integer.

Next, we set $b=\frac{|x-y|}{2}$, $d=\frac{|z-t|}{2}$. Now the problem conditions yield

$$s^2=a^2+b^2=c^2+d^2 \tag{1}$$

and

$$2s=a^2-c^2=d^2-b^2 \tag{2}$$

(the last equality in $(2)$ follows from $(1)$). We readily get from $(2)$ that $a,d>0$.

In the sequel we will use only the relations $(1)$ and $(2)$, along with the fact that $a$, $d$, $s$ are positive integers, while $b$ and $c$ are nonnegative integers, at most one of which may be zero. Since both relations are symmetric with respect to the simultaneous swappings $a\leftrightarrow d$ and $b\leftrightarrow c$, we assume, without loss of generality, that $b\geqslant c$ (and hence $b>0$). Therefore, $d^2=2s+b^2>c^2$, whence

$$d^2>\frac{c^2+d^2}{2}=\frac{s^2}{2}. \tag{3}$$

On the other hand, since $d^2-b^2$ is even by $(2)$, the numbers $b$ and $d$ have the same parity, so $0<b\leqslant d-2$. Therefore,

$$2s=d^2-b^2\geqslant d^2-(d-2)^2=4(d-1),\qquad \text{i.e.,}\qquad d\leqslant \frac{s}{2}+1. \tag{4}$$

Combining $(3)$ and $(4)$ we obtain

$$2s^2<4d^2\leqslant 4\left(\frac{s}{2}+1\right)^2,\qquad \text{or}\qquad (s-2)^2<8,$$

which yields $s\leqslant 4$.

Finally, an easy check shows that each number of the form $s^2$ with $1\leqslant s\leqslant 4$ has a unique representation as a sum of two squares, namely $s^2=s^2+0^2$. Thus, $(1)$ along with $a,d>0$ imply $b=c=0$, which is impossible.


## Solution-2

**Answer:** No.

We start with a complete description of all $4$-tuples $(x,y,z,t)$ of positive integers satisfying $(*).$ As in the solution above, we notice that the numbers

$$s=\frac{x+y}{2}=\frac{z+t}{2},\quad p=\frac{x-y}{2},\quad \text{and}\quad q=\frac{z-t}{2}$$

are integers (we may, and will, assume that $p,q\geqslant 0$). We have

$$2s=xy-zt=(s+p)(s-p)-(s+q)(s-q)=q^2-p^2,$$

so $p$ and $q$ have the same parity, and $q>p$.

Set now $k=\frac{q-p}{2}$, $\ell=\frac{q+p}{2}$. Then we have $s=\frac{q^2-p^2}{2}=2k\ell$ and hence

$$\begin{aligned}
x&=s+p=2k\ell-k+\ell, & y&=s-p=2k\ell+k-\ell,\\
z&=s+q=2k\ell+k+\ell, & t&=s-q=2k\ell-k-\ell.
\end{aligned}\tag{5}$$

Recall here that $\ell\geqslant k>0$ and, moreover, $(k,\ell)\ne(1,1)$, since otherwise $t=0$.

Assume now that both $xy$ and $zt$ are squares. Then $xyzt$ is also a square. On the other hand, we have

$$\begin{aligned}
xyzt&=(2k\ell-k+\ell)(2k\ell+k-\ell)(2k\ell+k+\ell)(2k\ell-k-\ell)\\
&=\bigl(4k^2\ell^2-(k-\ell)^2\bigr)\bigl(4k^2\ell^2-(k+\ell)^2\bigr)
=(4k^2\ell^2-k^2-\ell^2)^2-4k^2\ell^2.
\end{aligned}\tag{6}$$

Denote $D=4k^2\ell^2-k^2-\ell^2>0$. From $(6)$ we get $D^2>xyzt$. On the other hand,

$$\begin{aligned}
(D-1)^2&=D^2-2(4k^2\ell^2-k^2-\ell^2)+1=(D^2-4k^2\ell^2)-(2k^2-1)(2\ell^2-1)+2\\
&=xyzt-(2k^2-1)(2\ell^2-1)+2<xyzt,
\end{aligned}$$

since $\ell\geqslant 2$ and $k\geqslant 1$. Thus $(D-1)^2<xyzt<D^2$, and $xyzt$ cannot be a perfect square; a contradiction.

### Comment

The first part of Solution $2$ shows that all $4$-tuples of positive integers $x\geqslant y$, $z\geqslant t$ satisfying $(*)$ have the form $(5)$, where $\ell\geqslant k>0$ and $\ell\geqslant 2$. The converse is also true: every pair of positive integers $\ell\geqslant k>0$, except for the pair $k=\ell=1$, generates via $(5)$ a $4$-tuple of positive integers satisfying $(*)$.



# <lo-sample/> WW.IMOSHL.2018.N6

Let $f:\{1,2,3,\ldots\}\to\{2,3,\ldots\}$ be a function such that $f(m+n)\mid f(m)+f(n)$ for all pairs $m,n$ of positive integers. Prove that there exists a positive integer $c>1$ which divides all values of $f$.

<small>

* domain:NT
* source:Mexico
* questionType:QTY_Prove
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

For every positive integer $m$, define $S_m=\{n:m\mid f(n)\}$.

*Lemma.* If the set $S_m$ is infinite, then $S_m=\{d,2d,3d,\ldots\}=d\cdot\mathbb{Z}_{>0}$ for some positive integer $d$.

*Proof.* Let $d=\min S_m$; the definition of $S_m$ yields $m\mid f(d)$.

Whenever $n\in S_m$ and $n>d$, we have $m\mid f(n)\mid f(n-d)+f(d)$, so $m\mid f(n-d)$ and therefore $n-d\in S_m$. Let $r\leqslant d$ be the least positive integer with $n\equiv r\pmod d$; repeating the same step, we can see that $n-d,n-2d,\ldots,r\in S_m$. By the minimality of $d$, this shows $r=d$ and therefore $d\mid n$.

Starting from an arbitrarily large element of $S_m$, the process above reaches all multiples of $d$; so they all are elements of $S_m$.

The solution for the problem will be split into two cases.

*Case 1: The function $f$ is bounded.*

Call a prime $p$ *frequent* if the set $S_p$ is infinite, i.e., if $p$ divides $f(n)$ for infinitely many positive integers $n$; otherwise call $p$ *sporadic*. Since the function $f$ is bounded, there are only a finite number of primes that divide at least one $f(n)$; so altogether there are finitely many numbers $n$ such that $f(n)$ has a sporadic prime divisor. Let $N$ be a positive integer, greater than all those numbers $n$.

Let $p_1,\ldots,p_k$ be the frequent primes. By the lemma we have $S_{p_i}=d_i\cdot\mathbb{Z}_{>0}$ for some $d_i$. Consider the number

$$n=Nd_1d_2\cdots d_k+1.$$

Due to $n>N$, all prime divisors of $f(n)$ are frequent primes. Let $p_i$ be any frequent prime divisor of $f(n)$. Then $n\in S_{p_i}$, and therefore $d_i\mid n$. But $n\equiv 1\pmod{d_i}$, which means $d_i=1$. Hence $S_{p_i}=1\cdot\mathbb{Z}_{>0}=\mathbb{Z}_{>0}$ and therefore $p_i$ is a common divisor of all values $f(n)$.

*Case 2: $f$ is unbounded.*

We prove that $f(1)$ divides all $f(n)$.

Let $a=f(1)$. Since $1\in S_a$, by the lemma it suffices to prove that $S_a$ is an infinite set.

Call a positive integer $p$ a *peak* if $f(p)>\max(f(1),\ldots,f(p-1))$. Since $f$ is not bounded, there are infinitely many peaks. Let $1=p_1<p_2<\ldots$ be the sequence of all peaks, and let $h_k=f(p_k)$. Notice that for any peak $p_i$ and for any $k<p_i$, we have $f(p_i)\mid f(k)+f(p_i-k)<2f(p_i)$, hence

$$f(k)+f(p_i-k)=f(p_i)=h_i. \tag{1}$$

By the pigeonhole principle, among the numbers $h_1,h_2,\ldots$ there are infinitely many that are congruent modulo $a$. Let $k_0<k_1<k_2<\ldots$ be an infinite sequence of positive integers such that $h_{k_0}\equiv h_{k_1}\equiv\ldots\pmod a$. Notice that

$$f(p_{k_i}-p_{k_0})=f(p_{k_i})-f(p_{k_0})=h_{k_i}-h_{k_0}\equiv 0\pmod a,$$

so $p_{k_i}-p_{k_0}\in S_a$ for all $i=1,2,\ldots$. This provides infinitely many elements in $S_a$.

Hence, $S_a$ is an infinite set, and therefore $f(1)=a$ divides $f(n)$ for every $n$.

### Comment

As an extension of the solution above, it can be proven that if $f$ is not bounded then $f(n)=an$ with $a=f(1)$.

Take an arbitrary positive integer $n$; we will show that $f(n+1)=f(n)+a$. Then it follows by induction that $f(n)=an$.

Take a peak $p$ such that $p>n+2$ and $h=f(p)>f(n)+2a$. By $(1)$ we have $f(p-1)=f(p)-f(1)=h-a$ and $f(n+1)=f(p)-f(p-n-1)=h-f(p-n-1)$. From $h-a=f(p-1)\mid f(n)+f(p-n-1)<f(n)+h<2(h-a)$ we get $f(n)+f(p-n-1)=h-a$. Then

$$f(n+1)-f(n)=(h-f(p-n-1))-(h-a-f(p-n-1))=a.$$

On the other hand, there exists a wide family of bounded functions satisfying the required properties. Here we present a few examples:

$$f(n)=c;\quad f(n)=\begin{cases}2c&\text{if }n\text{ is even}\\c&\text{if }n\text{ is odd;}\end{cases}\qquad f(n)=\begin{cases}2018c&\text{if }n\leqslant 2018\\c&\text{if }n>2018.\end{cases}$$


## Solution-2

Let $d_n=\gcd(f(n),f(1))$. From $d_{n+1}\mid f(1)$ and $d_{n+1}\mid f(n+1)\mid f(n)+f(1)$, we can see that $d_{n+1}\mid f(n)$; then $d_{n+1}\mid\gcd(f(n),f(1))=d_n$. So the sequence $d_1,d_2,\ldots$ is nonincreasing in the sense that every element is a divisor of the previous elements. Let $d=\min(d_1,d_2,\ldots)=\gcd(d_1,d_2,\ldots)=\gcd(f(1),f(2),\ldots)$; we have to prove $d\geqslant 2$.

For the sake of contradiction, suppose that the statement is wrong, so $d=1$; that means there is some index $n_0$ such that $d_n=1$ for every $n\geqslant n_0$, i.e., $f(n)$ is coprime with $f(1)$.

*Claim 1.* If $2^k\geqslant n_0$ then $f(2^k)\leqslant 2^k$.

*Proof.* By the condition, $f(2n)\mid 2f(n)$; a trivial induction yields $f(2^k)\mid 2^k f(1)$. If $2^k\geqslant n_0$ then $f(2^k)$ is coprime with $f(1)$, so $f(2^k)$ is a divisor of $2^k$.

*Claim 2.* There is a constant $C$ such that $f(n)<n+C$ for every $n$.

*Proof.* Take the first power of $2$ which is greater than or equal to $n_0$: let $K=2^k\geqslant n_0$. By Claim $1$, we have $f(K)\leqslant K$. Notice that $f(n+K)\mid f(n)+f(K)$ implies $f(n+K)\leqslant f(n)+f(K)\leqslant f(n)+K$. If $n=tK+r$ for some $t\geqslant 0$ and $1\leqslant r\leqslant K$, then we conclude

$$f(n)\leqslant K+f(n-K)\leqslant 2K+f(n-2K)\leqslant\ldots\leqslant tK+f(r)<n+\max(f(1),f(2),\ldots,f(K)),$$

so the claim is true with $C=\max(f(1),\ldots,f(K))$.

*Claim 3.* If $a,b\in\mathbb Z_{>0}$ are coprime then $\gcd(f(a),f(b))\mid f(1)$. In particular, if $a,b\geqslant n_0$ are coprime then $f(a)$ and $f(b)$ are coprime.

*Proof.* Let $d=\gcd(f(a),f(b))$. We can replicate Euclid’s algorithm. Formally, apply induction on $a+b$. If $a=1$ or $b=1$ then we already have $d\mid f(1)$.

Without loss of generality, suppose $1<a<b$. Then $d\mid f(a)$ and $d\mid f(b)\mid f(a)+f(b-a)$, so $d\mid f(b-a)$. Therefore $d$ divides $\gcd(f(a),f(b-a))$ which is a divisor of $f(1)$ by the induction hypothesis.

Let $p_1<p_2<\ldots$ be the sequence of all prime numbers; for every $k$, let $q_k$ be the lowest power of $p_k$ with $q_k\geqslant n_0$. (Notice that there are only finitely many positive integers with $q_k\ne p_k$.)

Take a positive integer $N$, and consider the numbers

$$f(1),f(q_1),f(q_2),\ldots,f(q_N).$$

Here we have $N+1$ numbers, each being greater than $1$, and they are pairwise coprime by Claim $3$. Therefore, they have at least $N+1$ different prime divisors in total, and their greatest prime divisor is at least $p_{N+1}$. Hence, $\max(f(1),f(q_1),\ldots,f(q_N))\geqslant p_{N+1}$.

Choose $N$ such that $\max(q_1,\ldots,q_N)=p_N$ (this is achieved if $N$ is sufficiently large), and $p_{N+1}-p_N>C$ (that is possible, because there are arbitrarily long gaps between the primes). Then we establish a contradiction

$$p_{N+1}\leqslant\max(f(1),f(q_1),\ldots,f(q_N))<\max(1+C,q_1+C,\ldots,q_N+C)=p_N+C<p_{N+1}$$

which proves the statement.



# <lo-sample/> WW.IMOSHL.2018.N7

Let $n \geqslant 2018$ be an integer, and let $a_1,a_2,\ldots,a_n,b_1,b_2,\ldots,b_n$ be pairwise distinct positive integers not exceeding $5n$. Suppose that the sequence

$$
\frac{a_1}{b_1},\frac{a_2}{b_2},\ldots,\frac{a_n}{b_n} \tag{1}
$$

forms an arithmetic progression. Prove that the terms of the sequence are equal.

<small>

* domain:NT
* source:Thailand
* questionType:QTY_ProveUniversal
* responseFormat:RSP_SolutionFull

</small>

## Solution-1

Suppose that $(1)$ is an arithmetic progression with nonzero difference. Let the difference be $\Delta=\frac{c}{d}$, where $d>0$ and $c,d$ are coprime.

We will show that too many denominators $b_i$ should be divisible by $d$. To this end, for any $1\leqslant i\leqslant n$ and any prime divisor $p$ of $d$, say that *the index $i$ is $p$-wrong*, if $v_p(b_i)<v_p(d)$. ($v_p(x)$ stands for the exponent of $p$ in the prime factorisation of $x$.)

**Claim 1.** For any prime $p$, all $p$-wrong indices are congruent modulo $p$. In other words, the $p$-wrong indices (if they exist) are included in an arithmetic progression with difference $p$.

*Proof.* Let $\alpha=v_p(d)$. For the sake of contradiction, suppose that $i$ and $j$ are $p$-wrong indices (i.e., none of $b_i$ and $b_j$ is divisible by $p^\alpha$) such that $i\not\equiv j\pmod p$. Then the least common denominator of $\frac{a_i}{b_i}$ and $\frac{a_j}{b_j}$ is not divisible by $p^\alpha$. But this is impossible because in their difference, $(i-j)\Delta=\frac{(i-j)c}{d}$, the numerator is coprime to $p$, but $p^\alpha$ divides the denominator $d$.

**Claim 2.** $d$ has no prime divisors greater than $5$.

*Proof.* Suppose that $p\geqslant 7$ is a prime divisor of $d$. Among the indices $1,2,\ldots,n$, at most $\left\lceil\frac np\right\rceil<\frac np+1$ are $p$-wrong, so $p$ divides at least $\frac{p-1}{p}n-1$ of $b_1,\ldots,b_n$. Since these denominators are distinct,

$$
5n\geqslant\max\{b_i:p\mid b_i\}\geqslant\left(\frac{p-1}{p}n-1\right)p=(p-1)(n-1)-1\geqslant 6(n-1)-1>5n,
$$

a contradiction.

**Claim 3.** For every $0\leqslant k\leqslant n-30$, among the denominators $b_{k+1},b_{k+2},\ldots,b_{k+30}$, at least $\varphi(30)=8$ are divisible by $d$.

*Proof.* By Claim $1$, the $2$-wrong, $3$-wrong and $5$-wrong indices can be covered by three arithmetic progressions with differences $2$, $3$ and $5$. By a simple inclusion-exclusion, $(2-1)\cdot(3-1)\cdot(5-1)=8$ indices are not covered; by Claim $2$, we have $d\mid b_i$ for every uncovered index $i$.

**Claim 4.** $|\Delta|<\frac{20}{n-2}$ and $d>\frac{n-2}{20}$.

*Proof.* From the sequence $(1)$, remove all fractions with $b_n<\frac n2$. There remain at least $\frac n2$ fractions, and they cannot exceed $\frac{5n}{n/2}=10$. So we have at least $\frac n2$ elements of the arithmetic progression $(1)$ in the interval $(0,10]$, hence the difference must be below $\frac{10}{n/2-1}=\frac{20}{n-2}$.

The second inequality follows from $\frac1d\leqslant\frac{|c|}{d}=|\Delta|$.

Now we have everything to get the final contradiction. By Claim $3$, we have $d\mid b_i$ for at least $\left\lfloor\frac n{30}\right\rfloor\cdot8$ indices $i$. By Claim $4$, we have $d\geqslant\frac{n-2}{20}$. Therefore,

$$
5n\geqslant\max\{b_i:d\mid b_i\}\geqslant\left(\left\lfloor\frac n{30}\right\rfloor\cdot8\right)\cdot d>\left(\frac n{30}-1\right)\cdot8\cdot\frac{n-2}{20}>5n.
$$

### Comment 1

It is possible that all terms in $(1)$ are equal, for example with $a_i=2i-1$ and $b_i=4i-2$ we have $\frac{a_i}{b_i}=\frac12$.

### Comment 2

The bound $5n$ in the statement is far from sharp; the solution above can be modified to work for $9n$. For large $n$, the bound $5n$ can be replaced by $n^{\frac32-\varepsilon}$.
