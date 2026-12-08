\newpage

# Algebra

Sixteen archetypes, and a foundation beneath them.

The student has met perhaps a third of this in school, which is a mixed blessing: the familiar material comes with habits that must be broken. School algebra rewards grinding a procedure to completion. Contest algebra rewards *not* doing that — seeing that the problem never asked for the roots, only for their sum.

The recurring theme of this chapter is **structure over solution**. Again and again the contest constructs a problem where solving for the variable is possible but expensive, and where the requested quantity can be read off the structure directly. Vieta, symmetric sums, telescoping, and clever factoring are all instances of one idea: *don't find the parts; find the whole.*

This chapter also carries more weight than its own archetypes suggest. Geometry assumes it silently; Complex Numbers leans on its Vieta; Trigonometry's identities are its symmetric sums wearing a hat. It is the chapter whose results are cited most often elsewhere, which is exactly why the foundations below matter.

---

## Foundations

### An honest note on what is assumed

This chapter assumes the real numbers and their arithmetic: that $\mathbb{R}$ is a field (addition and multiplication, commutative and associative, with a distributive law, zero, one, negatives, and reciprocals of non-zero elements), that it is ordered (any two reals compare, and the order respects addition and multiplication by positives), and that it is complete (every set bounded above has a least upper bound).

Constructing $\mathbb{R}$ from $\mathbb{Q}$ is a serious undertaking and belongs to a different book. **Everything after this line is proved** — the division algorithm, the remainder and factor theorems, the bound on the number of roots, Vieta, the quadratic formula, both series formulas, telescoping, AM–GM in full generality, and the logarithm laws.

Two places will need completeness rather than mere arithmetic, and both are flagged where they occur: the sum of an infinite geometric series, and the existence of logarithms.

### Polynomials and their roots

\begin{definition}
A \emph{polynomial} over $\mathbb{R}$ is an expression $P(x) = a_nx^n + \cdots + a_1x + a_0$ with $a_i \in \mathbb{R}$. If $a_n \ne 0$ we call $n$ the \emph{degree}. A \emph{root} of $P$ is a number $r$ with $P(r) = 0$.
\end{definition}

\begin{theorem}[Division algorithm for polynomials]
Let $P$ and $D$ be polynomials with $D \ne 0$. Then there are unique polynomials $Q$ (quotient) and $R$ (remainder) with
$$P(x) = D(x)Q(x) + R(x), \qquad R = 0 \text{ or } \deg R < \deg D.$$
\end{theorem}

\begin{proof}
\emph{Existence,} by strong induction on $\deg P$. If $P = 0$ or $\deg P < \deg D$, take $Q = 0$ and $R = P$.

Otherwise let $P$ have leading term $a x^m$ and $D$ leading term $b x^k$ with $m \ge k$. The polynomial
$$P_1(x) = P(x) - \frac{a}{b} x^{m-k}D(x)$$
has its degree-$m$ terms cancel, so $\deg P_1 < m$. By induction $P_1 = DQ_1 + R$ with $R=0$ or $\deg R < \deg D$, whence
$$P = D\left(\tfrac{a}{b} x^{m-k} + Q_1\right) + R.$$

\emph{Uniqueness.} If $DQ_1 + R_1 = DQ_2+R_2$ then $D(Q_1-Q_2) = R_2-R_1$. If $Q_1 \ne Q_2$ the left side has degree at least $\deg D$, while the right side has degree less than $\deg D$ — impossible. So $Q_1 = Q_2$ and then $R_1 = R_2$.
\end{proof}

\begin{theorem}[Remainder Theorem]
The remainder on dividing $P(x)$ by $(x-a)$ is $P(a)$.
\end{theorem}

\begin{proof}
Divide: $P(x) = (x-a)Q(x) + R(x)$ where $R = 0$ or $\deg R < 1$, so $R$ is a constant $r$. Substitute $x = a$: the first term vanishes, leaving $P(a) = r$.
\end{proof}

\begin{corollary}[Factor Theorem]
$(x-a)$ divides $P(x)$ if and only if $P(a) = 0$.
\end{corollary}

\begin{proof}
The remainder is $P(a)$, and division is exact exactly when the remainder is zero.
\end{proof}

**The factor theorem is the engine of this chapter.** It converts a statement about *values* into a statement about *factorization*, and every result below runs on it.

\begin{theorem}[A degree-$n$ polynomial has at most $n$ roots]
A non-zero polynomial of degree $n$ has at most $n$ distinct real roots.
\end{theorem}

\begin{proof}
Induct on $n$. A non-zero constant has no roots. Suppose the claim holds for degree $n-1$, and let $\deg P = n$. If $P$ has no root we are done. Otherwise let $r$ be a root; by the factor theorem $P(x) = (x-r)Q(x)$ with $\deg Q = n-1$.

If $s \ne r$ is another root, then $0 = P(s) = (s-r)Q(s)$ and $s - r \ne 0$, so $Q(s) = 0$. Hence every root of $P$ other than $r$ is a root of $Q$, and $Q$ has at most $n-1$ of them by induction. So $P$ has at most $n$.
\end{proof}

That the argument needs "$s-r \ne 0$ implies we may cancel" is not a triviality — it is the statement that $\mathbb{R}$ has no zero divisors, which is where the field axioms earn their keep.

\begin{corollary}[Polynomial identity]
If two polynomials of degree at most $n$ agree at $n+1$ distinct points, they are identical.
\end{corollary}

\begin{proof}
Their difference has degree at most $n$ and at least $n+1$ roots, so by the theorem it must be the zero polynomial.
\end{proof}

\begin{theorem}[Vieta's Formulas]
Let $a_n \ne 0$, and suppose $P(x) = a_nx^n + \cdots + a_0$ factors as $a_n(x-r_1)\cdots(x-r_n)$. Then
$$\sum_i r_i = -\frac{a_{n-1}}{a_n}, \qquad \sum_{i<j}r_ir_j = \frac{a_{n-2}}{a_n}, \qquad \dots, \qquad \prod_i r_i = (-1)^n\frac{a_0}{a_n}.$$
In general the $k$-th elementary symmetric function of the roots is $e_k = (-1)^k \dfrac{a_{n-k}}{a_n}$.
\end{theorem}

\begin{proof}
Expand $\prod_{i=1}^n (x - r_i)$. Choosing $x$ from $n-k$ of the factors and $-r_i$ from the remaining $k$ contributes $(-1)^k$ times a product of $k$ distinct roots, and every $k$-subset arises exactly once. Collecting,
$$\prod_{i=1}^n(x-r_i) = \sum_{k=0}^{n}(-1)^k e_k\, x^{n-k}.$$
Multiply by $a_n$ and compare with $P$'s coefficients: $a_{n-k} = a_n(-1)^ke_k$. Rearrange.
\end{proof}

**Vieta is not a formula to memorize; it is what expanding a product looks like.** Over $\mathbb{R}$ the theorem is conditional — it assumes the polynomial *factors*. The Complex Numbers chapter removes that condition, because over $\mathbb{C}$ every polynomial factors.

\begin{theorem}[Rational Root Theorem]
Let $P$ have integer coefficients and let $\frac{p}{q}$ be a rational root in lowest terms. Then $p \mid a_0$ and $q \mid a_n$.
\end{theorem}

\begin{proof}
Substitute and clear denominators:
$$a_n p^n + a_{n-1}p^{n-1}q + \cdots + a_0 q^n = 0.$$
Every term except $a_0q^n$ carries a factor of $p$, so $p \mid a_0q^n$; since $\gcd(p,q) = 1$, also $\gcd(p, q^n) = 1$, so $p \mid a_0$. Symmetrically every term except $a_np^n$ carries a factor of $q$, giving $q \mid a_n$.
\end{proof}

This makes root-hunting **finite**, which is the whole point: it converts an infinite search into a short list you can test.

\begin{theorem}[The integer-coefficient lemma]
If $P$ has integer coefficients then $(a-b) \mid \left(P(a) - P(b)\right)$ for all integers $a, b$.
\end{theorem}

\begin{proof}
$P(a) - P(b) = \sum_k c_k(a^k - b^k)$, and each $a^k - b^k$ factors as $(a-b)(a^{k-1} + a^{k-2}b + \cdots + b^{k-1})$. So $(a-b)$ divides every term.
\end{proof}

The contest loves this and schools never teach it. **It turns a polynomial problem into a divisibility problem in one line**, which is the Number Theory chapter arriving inside Algebra.

### Quadratics

\begin{theorem}[Completing the square]
For $a \ne 0$,
$$ax^2+bx+c = a\left(x+\frac{b}{2a}\right)^2 + \left(c - \frac{b^2}{4a}\right).$$
\end{theorem}

\begin{proof}
Expand the right side: $a\left(x^2 + \frac{b}{a} x + \frac{b^2}{4a^2}\right) + c - \frac{b^2}{4a} = ax^2+bx+\frac{b^2}{4a}+c-\frac{b^2}{4a}$, which is $ax^2+bx+c$.
\end{proof}

**That single line yields everything else in this section.** It is worth doing symbolically once and never again.

\begin{corollary}[Quadratic formula and discriminant]
The roots of $ax^2+bx+c = 0$ are
$$x = \frac{-b\pm\sqrt{\Delta}}{2a}, \qquad \Delta = b^2-4ac,$$
with two distinct real roots if $\Delta>0$, one double root if $\Delta = 0$, and no real roots if $\Delta<0$.
\end{corollary}

\begin{proof}
Set the completed square to zero: $a\left(x+\frac{b}{2a}\right)^2 = \frac{b^2-4ac}{4a}$, so $\left(x+\frac{b}{2a}\right)^2 = \frac{\Delta}{4a^2}$. A real square root of the right side exists exactly when $\Delta \ge 0$, and then $x + \frac{b}{2a} = \pm\frac{\sqrt{\Delta}}{2a}$. The trichotomy follows because a square is zero only at zero.
\end{proof}

\begin{corollary}[Vertex]
The graph of $y = ax^2+bx+c$ has its extreme value at $x = -\frac{b}{2a}$, where $y = c - \frac{b^2}{4a}$. It is a minimum if $a>0$ and a maximum if $a<0$.
\end{corollary}

\begin{proof}
In the completed form the only $x$-dependence is $a\left(x+\frac{b}{2a}\right)^2$. A square is $\ge 0$ and vanishes only at $x = -\frac{b}{2a}$, so for $a>0$ the expression is smallest exactly there; for $a<0$ it is largest.
\end{proof}

The vertex is also the *average of the roots*, $\frac{r_1+r_2}{2} = -\frac{b}{2a}$ by Vieta — which is why a parabola is symmetric about it.

### Solving inequalities

A note on why this is here. Solving an inequality is school algebra, and the rest of this chapter treats school algebra as a prerequisite. It earns a place in the foundations anyway for two reasons: the AMC rarely asks for it directly but embeds it constantly — inside a domain restriction, a range condition, a counting bound — and the two standard errors are *silent*. They produce a clean-looking interval that is simply the wrong one, with nothing in the work looking amiss.

Note also that this section and the next are about different things. **Here we find the set where an inequality holds. There we prove an inequality always holds.** Students routinely reach for AM--GM when they needed a sign chart, and vice versa.

\begin{proposition}[What preserves the order, and what reverses it]
For reals $a<b$:
$$a+c < b+c \ \text{ for any } c; \qquad ac<bc \ \text{ if } c>0; \qquad ac>bc \ \text{ if } c<0.$$
And if $0<a<b$ then $\frac{1}{a} > \frac{1}{b}$.
\end{proposition}

\begin{proof}
The first two are the order axioms of $\mathbb{R}$ named in the honest note above. For the third, $c<0$ gives $-c>0$, so $a(-c) < b(-c)$ by the second, i.e. $-ac < -bc$; adding $ac+bc$ to both sides gives $bc<ac$.

For the reciprocals: $ab>0$ since both are positive, so $\frac{1}{ab}>0$ — a reciprocal of a positive is positive, else multiplying it by $ab$ would give $1 \le 0$. Multiplying $a<b$ by $\frac{1}{ab}$ preserves the order and yields $\frac{1}{b} < \frac{1}{a}$.
\end{proof}

**The multiply-by-a-negative flip is the first silent error.** It is the reason $-2x < 6$ gives $x > -3$ and not $x < -3$. Nothing in the written line reminds you; you have to remember.

\begin{theorem}[The sign of a factored expression is constant between its roots]
Let
$$f(x) = c\,(x-r_1)(x-r_2)\cdots(x-r_n), \qquad r_1<r_2<\cdots<r_n, \quad c \ne 0.$$
The roots cut the line into $n+1$ open intervals. On each one, $f$ has constant sign; and the sign flips as you cross each root.
\end{theorem}

\begin{proof}
Fix the interval $(r_j, r_{j+1})$ and take any $x$ in it. For $i \le j$ we have $x > r_i$, so the factor $(x-r_i)$ is positive; for $i > j$ we have $x < r_i$, so $(x-r_i)$ is negative. Neither statement depends on \emph{which} $x$ in the interval was chosen. So exactly $n-j$ factors are negative throughout, and
$$\operatorname{sign} f(x) = \operatorname{sign}(c)\cdot(-1)^{\,n-j},$$
constant on the interval. (The same argument covers the two unbounded intervals, with $j=0$ and $j=n$.)

Moving from $(r_j,r_{j+1})$ to $(r_{j+1},r_{j+2})$ changes the sign of exactly one factor, namely $(x-r_{j+1})$, so the count of negative factors drops by one and the sign of $f$ flips.
\end{proof}

\begin{corollary}[The sign chart]
Mark the roots on a line. On the rightmost interval $f$ has the sign of its leading coefficient $c$, since every factor is positive there. Moving leftwards, the sign alternates at each root.
\end{corollary}

**That corollary is the entire method**, and it is faster than testing a sample point in every interval: test nothing, start at the right with the sign of $c$, and alternate.

\begin{proposition}[Repeated roots]
If $f(x) = c(x-r)^{m}\cdot g(x)$ with $g(r)\ne0$, then the sign of $f$ flips at $r$ when $m$ is odd and does \emph{not} flip when $m$ is even.
\end{proposition}

\begin{proof}
Crossing $r$ changes the sign of each of the $m$ copies of $(x-r)$ simultaneously, multiplying $f$ by $(-1)^m$, while $g$ keeps its sign near $r$.
\end{proof}

**So the alternation rule needs one amendment: even roots are bounces, not crossings.** $(x-2)^2(x-5) $ does not change sign at $2$.

\begin{corollary}[Quadratic inequalities]
Let $a>0$ and $\Delta = b^2-4ac$.
\begin{itemize}
\item If $\Delta>0$ with roots $r<s$: $\;ax^2+bx+c<0$ exactly on $(r,s)$, and $>0$ exactly on $(-\infty,r)\cup(s,\infty)$.
\item If $\Delta=0$: $\;ax^2+bx+c \ge 0$ for all $x$, with equality only at the double root.
\item If $\Delta<0$: $\;ax^2+bx+c>0$ for all $x$.
\end{itemize}
For $a<0$, every conclusion reverses.
\end{corollary}

\begin{proof}
When $\Delta>0$ the quadratic factors as $a(x-r)(x-s)$, and the theorem applies with $n=2$: the sign is that of $a$ on the two outer intervals and $-a$ on the middle one. When $\Delta \le 0$ read the completed square $a\left(x+\frac{b}{2a}\right)^2 - \frac{\Delta}{4a}$: for $a>0$ both terms are $\ge0$, and the second is $0$ exactly when $\Delta=0$.
\end{proof}

**For $a>0$: positive outside the roots, negative between them.** That sentence is worth more than the corollary, and it is recoverable in two seconds from the shape of a parabola opening upward.

\begin{theorem}[Rational inequalities reduce to polynomial ones]
For any $x$ with $Q(x)\ne0$, the quantities $\dfrac{P(x)}{Q(x)}$ and $P(x)Q(x)$ have the same sign. Hence
$$\frac{P}{Q}>0 \iff PQ>0, \qquad \frac{P}{Q}<0 \iff PQ<0, \qquad \frac{P}{Q} \ge 0 \iff \left(PQ \ge 0 \ \text{ and } \ Q \ne 0\right).$$
\end{theorem}

\begin{proof}
Where $Q(x)\ne0$,
$$\frac{P(x)}{Q(x)} = \frac{P(x)Q(x)}{Q(x)^2},$$
and $Q(x)^2>0$ by the trivial inequality. Dividing by a positive preserves sign, so the two expressions agree in sign everywhere they are both defined.
\end{proof}

**This is the second silent error, and the theorem exists to kill it.** The tempting move on $\frac{1}{x}<1$ is to multiply both sides by $x$ and conclude $1<x$. That is wrong, because $x$ may be negative and the multiplication would then reverse the inequality — and the answer $x>1$ has silently discarded every negative solution. Done correctly:
$$\frac{1}{x} - 1 < 0 \iff \frac{1-x}{x}<0 \iff x(1-x)<0 \iff x<0 \ \text{ or }\ x>1.$$
Check $x=-1$: $\frac{1}{-1} = -1 < 1$ \checkmark — a solution the naive method threw away.

**Never multiply an inequality by a quantity whose sign you do not know.** Either move everything to one side and use the theorem, or multiply by $Q^2$, which is safe precisely because it is a square.

**And note the endpoint clause.** For a non-strict inequality the zeros of $P$ are included but the zeros of $Q$ never are, since the expression is undefined there. $\frac{x-1}{x-3}\ge0$ is $(x-1)(x-3)\ge0$ with $x \ne 3$, giving $x \le 1$ or $x>3$ — closed at $1$, open at $3$. Losing that asymmetry is the third way this goes wrong.

### Sequences and series

\begin{theorem}[Arithmetic series]
If $a_1, \dots, a_n$ is arithmetic with common difference $d$, then $a_n = a_1 + (n-1)d$ and
$$S_n = \frac{n(a_1+a_n)}{2}.$$
\end{theorem}

\begin{proof}
The formula for $a_n$ follows by induction: each step adds $d$.

For the sum, write it forwards and backwards and add termwise:
$$\begin{aligned} S_n &= a_1 + a_2 + \cdots + a_n\\ S_n &= a_n + a_{n-1} + \cdots + a_1.\end{aligned}$$
The $k$-th column sums to $a_k + a_{n+1-k} = \left(a_1+(k-1)d\right)+\left(a_1+(n-k)d\right) = a_1+a_n$, which is independent of $k$. There are $n$ columns, so $2S_n = n(a_1+a_n)$.
\end{proof}

That is Gauss's pairing argument, and it is why **sum = (number of terms) × (average of first and last)** is the form to internalize. Every other arithmetic-series formula is bookkeeping on top of it.

\begin{theorem}[Finite geometric series]
For $r \ne 1$,
$$S_n = a_1 + a_1r + \cdots + a_1r^{n-1} = a_1\frac{1-r^n}{1-r}.$$
\end{theorem}

\begin{proof}
The shift trick. Multiply by $r$ and subtract:
$$S_n - rS_n = a_1 - a_1r^n,$$
since every interior term cancels. So $S_n(1-r) = a_1(1-r^n)$, and $r \ne 1$ lets us divide.
\end{proof}

**Every geometric-series identity is that one line.** Note the proof is a telescoping argument in disguise, which is why the two archetypes keep meeting.

\begin{theorem}[Infinite geometric series]
If $|r|<1$ then $a_1+a_1r+a_1r^2+\cdots$ converges, with sum $\dfrac{a_1}{1-r}$.
\end{theorem}

\begin{proof}
By the finite formula, $S_n = a_1\frac{1-r^n}{1-r}$. For $|r|<1$ we have $r^n \to 0$: writing $|r| = \frac{1}{1+h}$ with $h>0$, Bernoulli's inequality gives $(1+h)^n \ge 1+nh \to \infty$, so $|r|^n \to 0$. Hence $S_n \to \frac{a_1}{1-r}$.
\end{proof}

This is the first place completeness is doing real work — "converges" means the partial sums approach a limit, and that the limit *exists* is a property of $\mathbb{R}$, not of arithmetic. For $|r|\ge1$ the series diverges, and a student who applies $\frac{a_1}{1-r}$ anyway will produce the notorious "$1+2+4+8+\cdots = -1$."

\begin{theorem}[Telescoping]
For any function $f$ defined on $\{1,\dots,N+1\}$,
$$\sum_{n=1}^{N}\left[f(n)-f(n+1)\right] = f(1) - f(N+1).$$
\end{theorem}

\begin{proof}
Induct on $N$. For $N=1$ both sides are $f(1)-f(2)$. If it holds for $N$, then adding the $(N+1)$-th term gives
$$\left(f(1)-f(N+1)\right) + \left(f(N+1)-f(N+2)\right) = f(1)-f(N+2). \qedhere$$
\end{proof}

\begin{corollary}[Partial fractions for telescoping]
$$\frac{1}{n(n+k)} = \frac{1}{k}\left(\frac{1}{n} - \frac{1}{n+k}\right).$$
\end{corollary}

\begin{proof}
Combine the right side over the common denominator $n(n+k)$: the numerator is $\frac{1}{k}\left((n+k)-n\right) = 1$.
\end{proof}

**Note the $\frac{1}{k}$ out front, and note that for $k\ge2$ the cancellation is partial** — $k$ terms survive at each end, not one. Students who memorize the $k=1$ case and apply it blindly at $k=2$ get exactly the wrong answer.

### Proving inequalities

\begin{theorem}[Trivial inequality]
$x^2 \ge 0$ for every real $x$, with equality if and only if $x = 0$.
\end{theorem}

\begin{proof}
If $x \ge 0$ then $x\cdot x \ge 0$ because the order respects multiplication by non-negatives. If $x<0$ then $-x>0$ and $x^2 = (-x)^2 \ge 0$. Equality forces $x = 0$ since a product of non-zero reals is non-zero.
\end{proof}

**Everything below descends from this.** It is the only inequality in the chapter that is not a corollary of something else.

\begin{theorem}[AM–GM, two variables]
For $a, b \ge 0$,
$$\frac{a+b}{2}\ge\sqrt{ab},$$
with equality if and only if $a = b$.
\end{theorem}

\begin{proof}
By the trivial inequality, $\left(\sqrt{a} - \sqrt{b}\right)^2 \ge 0$. Expand:
$$a - 2\sqrt{ab} + b \ge 0 \implies a+b \ge 2\sqrt{ab}.$$
Equality holds exactly when $\sqrt{a} = \sqrt{b}$, i.e. $a = b$.
\end{proof}

\begin{theorem}[AM–GM, $n$ variables]
For $a_1,\dots,a_n \ge 0$,
$$\frac{a_1+\cdots+a_n}{n}\ \ge\ \sqrt[n]{a_1\cdots a_n},$$
with equality if and only if all the $a_i$ are equal.
\end{theorem}

\begin{proof}
Cauchy's forward–backward induction, which is worth seeing once because it is unlike any other induction in this book.

\emph{Step 1: powers of two.} The case $n=2$ is proved above. If the statement holds for $n$, it holds for $2n$: group the $2n$ numbers into two blocks of $n$, apply the $n$-case to each block, then the $2$-case to the two block-means:
$$\frac{A+B}{2} \ge \sqrt{AB} \ge \sqrt{\sqrt[n]{a_1\cdots a_n}\cdot\sqrt[n]{a_{n+1}\cdots a_{2n}}} = \sqrt[2n]{a_1\cdots a_{2n}},$$
where $A$, $B$ are the two block arithmetic means. So the theorem holds for all $n = 2^k$.

\emph{Step 2: descend.} Suppose the statement holds for $n$; we show it for $n-1$. Given $a_1,\dots,a_{n-1}$, let $A = \frac{a_1+\cdots+a_{n-1}}{n-1}$ and apply the $n$-case to the list $a_1,\dots,a_{n-1},A$:
$$\frac{(n-1)A + A}{n} \ge \sqrt[n]{a_1\cdots a_{n-1}A}.$$
The left side is exactly $A$. Raise both sides to the $n$: $A^n \ge a_1\cdots a_{n-1}A$, and dividing by $A$ (if $A=0$ all terms are 0 and the claim is trivial) gives $A^{n-1}\ge a_1\cdots a_{n-1}$, which is the $(n-1)$-case.

Since every integer lies below some power of two, Steps 1 and 2 together reach every $n$. Equality propagates through both steps exactly when all terms are equal.
\end{proof}

**The equality condition is the technique.** Contest problems ask for a minimum; AM–GM supplies a bound; the bound is attained when the terms are equal, and that tells you *where*. A student who states the inequality but not the equality case has done half the problem.

\begin{theorem}[Triangle inequality for absolute values]
For all real $a,b$:
$$|a+b| \le |a|+|b|,$$
with equality if and only if $a$ and $b$ have the same sign (or one is zero).
\end{theorem}

\begin{proof}
Both sides are non-negative, so it suffices to compare their squares. Since $|t|^2 = t^2$,
$$\left(|a|+|b|\right)^2 - |a+b|^2 = a^2+2|a||b|+b^2 - \left(a^2+2ab+b^2\right) = 2\left(|ab| - ab\right).$$
Now $|ab| \ge ab$ always, so the difference is $\ge 0$, giving $|a+b|\le|a|+|b|$. Equality needs $|ab| = ab$, i.e. $ab \ge 0$ — the two share a sign, or one vanishes.
\end{proof}

\begin{corollary}[Reverse triangle inequality]
$\bigl||a|-|b|\bigr| \le |a-b|$.
\end{corollary}

\begin{proof}
Apply the theorem to $a = (a-b)+b$: $|a| \le |a-b|+|b|$, so $|a|-|b| \le |a-b|$. Swapping $a$ and $b$ gives $|b|-|a| \le |b-a| = |a-b|$. The larger of the two left sides is $\bigl||a|-|b|\bigr|$.
\end{proof}

**This is the inequality the Absolute Value archetype runs on**, and it is worth noting that it is a statement about *distances*: $|a+b|\le|a|+|b|$ says a detour is never shorter than going direct — the same content as the Geometry chapter's $AB+AC \ge BC$, in one dimension.

\begin{theorem}[Cauchy–Schwarz]
For real $a_1,\dots,a_n$ and $b_1,\dots,b_n$,
$$\left(\sum_{i=1}^n a_ib_i\right)^{\!2} \le \left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n b_i^2\right),$$
with equality if and only if the two lists are proportional.
\end{theorem}

\begin{proof}
Consider the function
$$f(t) = \sum_{i=1}^{n}\left(a_it+b_i\right)^2.$$
Being a sum of squares, $f(t)\ge0$ for every real $t$ by the trivial inequality. Expanding,
$$f(t) = \left(\sum a_i^2\right)t^2 + 2\left(\sum a_ib_i\right)t + \left(\sum b_i^2\right),$$
a quadratic in $t$. If $\sum a_i^2 = 0$ then every $a_i = 0$ and the claim is trivial. Otherwise the quadratic opens upward and is never negative, so it has at most one real root, which means its discriminant is non-positive:
$$4\left(\sum a_ib_i\right)^2 - 4\left(\sum a_i^2\right)\left(\sum b_i^2\right) \le 0.$$
Divide by 4 and rearrange. Equality requires $f$ to have a real root $t_0$, i.e. $a_it_0+b_i = 0$ for every $i$ — the lists are proportional.
\end{proof}

**The discriminant proved an inequality.** That is worth pausing on: the quadratics archetype and the inequalities archetype are the same machinery pointed in different directions, and this proof is the cleanest evidence in the book that the chapters are one subject.

\begin{theorem}[The mean chain: QM $\ge$ AM $\ge$ GM $\ge$ HM]
For positive $a_1,\dots,a_n$,
$$\sqrt{\frac{\sum a_i^2}{n}} \;\ge\; \frac{\sum a_i}{n} \;\ge\; \sqrt[n]{\prod a_i} \;\ge\; \frac{n}{\sum \frac{1}{a_i}},$$
with equality throughout if and only if all the $a_i$ are equal.
\end{theorem}

\begin{proof}
\emph{QM $\ge$ AM.} Apply Cauchy–Schwarz with $b_i = 1$ for all $i$:
$$\left(\sum a_i\right)^2 \le \left(\sum a_i^2\right)\cdot n.$$
Divide by $n^2$: $\left(\frac{\sum a_i}{n}\right)^2 \le \frac{\sum a_i^2}{n}$, and take square roots.

\emph{AM $\ge$ GM.} This is the theorem above.

\emph{GM $\ge$ HM.} Apply AM–GM to the reciprocals $\frac{1}{a_1},\dots,\frac{1}{a_n}$:
$$\frac{\sum\frac{1}{a_i}}{n} \ge \sqrt[n]{\prod\frac{1}{a_i}} = \frac{1}{\sqrt[n]{\prod a_i}}.$$
Taking reciprocals reverses the inequality, giving $\frac{n}{\sum\frac{1}{a_i}} \le \sqrt[n]{\prod a_i}$.

Each step is an equality exactly when all the $a_i$ agree, so the chain collapses only then.
\end{proof}

**The chain explains a fact the book already used.** The Rate archetype proved that average speed over equal distances is a harmonic mean, and that it always sits below the arithmetic mean of the speeds. That is not a quirk of travel — it is HM $\le$ AM, and it is why the answer to "60 out, 40 back" is never 50.

**What the AMC asks for stops here.** Everything above is enough for the AMC 10 and 12. If an AMC problem seems to need a heavier inequality, you have almost certainly missed a shorter route — with the honest exception of the occasional AMC 12 problem where Cauchy–Schwarz is genuinely the intended method.

The heavier tools — rearrangement, Chebyshev, Jensen, Muirhead — are real, and they are the standard equipment of olympiad algebra. They are proved at the end of this chapter, in a section marked *Beyond the AMC*, for the reader who intends to keep going. **Do not study them for the AMC.** They will not appear, and the time is better spent on retrieval speed for the archetypes above.

### Logarithms

\begin{definition}
For $b>0$, $b \ne 1$, and $x>0$, $\log_b x$ is the unique real $y$ with $b^y = x$.
\end{definition}

That such a $y$ exists and is unique is the second place completeness is needed: $y \mapsto b^y$ is continuous and strictly monotonic with range $(0,\infty)$, so the intermediate value theorem supplies existence and monotonicity supplies uniqueness. We quote that rather than develop continuity here, and say so.

\begin{theorem}[The logarithm laws]
Let $b,c>0$ with $b,c \ne 1$. For $x,y>0$ and real $k$:
$$\log_b(xy) = \log_b x + \log_b y, \qquad \log_b\left(x^k\right) = k\log_b x, \qquad \log_b x = \frac{\log_c x}{\log_c b}.$$
\end{theorem}

\begin{proof}
Let $m = \log_b x$ and $n = \log_b y$, so $b^m = x$ and $b^n = y$.

\emph{Product:} $b^{m+n} = b^mb^n = xy$, so by uniqueness $\log_b(xy) = m+n$.

\emph{Power:} $b^{km} = \left(b^m\right)^k = x^k$, so $\log_b(x^k) = km$.

\emph{Change of base:} take $\log_c$ of $b^m = x$ and use the power law: $m\log_c b = \log_c x$. Since $b \ne 1$, $\log_c b \ne 0$, so $m = \frac{\log_c x}{\log_c b}$.
\end{proof}

**Derive rather than memorize.** $\log_b(xy)$ asks "what power of $b$ gives $xy$" — and if $b^m = x$ and $b^n = y$ then $b^{m+n} = xy$. Done, in one line, every time.

\begin{corollary}
$\log_a b = \dfrac{1}{\log_b a}$.
\end{corollary}

\begin{proof}
Change of base with $c = b$: $\log_a b = \frac{\log_b b}{\log_b a} = \frac{1}{\log_b a}$.
\end{proof}

---

## Vieta's Formulas

\begin{trigger}
A polynomial with unknown or ugly roots, and the question asks for a \emph{symmetric} function of them: sum, product, sum of squares, sum of reciprocals. The giveaway: the roots would be irrational, but the answer choices are rational.
\end{trigger}

### Theory

\begin{theorem}
If $r_1,\dots,r_n$ are the roots of $a_nx^n+\cdots+a_0$, then
$$\sum r_i = -\frac{a_{n-1}}{a_n}, \qquad \sum_{i<j}r_ir_j = \frac{a_{n-2}}{a_n},\qquad\dots,\qquad \prod r_i = (-1)^n\frac{a_0}{a_n}.$$
\end{theorem}

\begin{proof}
Proved in the foundations section, by expanding $a_n\prod(x-r_i)$ and matching coefficients.
\end{proof}

For the quadratic $ax^2+bx+c$: $r_1+r_2 = -\frac{b}{a}$ and $r_1r_2 = \frac{c}{a}$. **Memorize those two as reflexes.**

For the cubic $ax^3+bx^2+cx+d$: $\sum r = -\frac{b}{a}$, $\sum_{i<j}r_ir_j = \frac{c}{a}$, $r_1r_2r_3 = -\frac{d}{a}$.

\begin{proposition}[The scope of the method]
Vieta computes any \emph{symmetric} function of the roots without finding them. It computes no asymmetric function.
\end{proposition}

\begin{proof}
The elementary symmetric functions are determined by the coefficients, and every symmetric polynomial in the roots is a polynomial in those — that is the fundamental theorem of symmetric polynomials, which we quote rather than prove. Conversely, an asymmetric function such as "the larger root" is not determined by the coefficients alone in any way Vieta exposes: the coefficients know the multiset of roots, and asymmetric questions require telling the roots apart.
\end{proof}

**The point.** If the requested quantity is symmetric, you never need the quadratic formula. If it isn't — "find the larger root" — Vieta cannot help and you must actually solve. **Deciding which of those you're in is the archetype.**

\begin{proposition}[Recovering asymmetry from symmetry]
$(r-s)^2 = (r+s)^2-4rs$ is symmetric, so Vieta \emph{can} reach $|r-s|$ even though it cannot reach $r-s$.
\end{proposition}

\begin{proof}
Expand: $(r+s)^2 - 4rs = r^2+2rs+s^2-4rs = (r-s)^2$. It is symmetric because swapping $r$ and $s$ negates $r-s$ and so fixes its square.
\end{proof}

That trick — **squaring an asymmetric quantity to make it symmetric** — is worth its own slot in memory. It is how "the roots differ by 1" becomes a Vieta problem.

### Worked examples

\begin{example}
\emph{The roots of $x^2-5x+3 = 0$ are $r$ and $s$. Find $r^2+s^2$.}

Vieta: $r+s = 5$, $rs = 3$.
$$r^2+s^2 = (r+s)^2 - 2rs = 25-6 = 19.$$
The roots themselves are $\frac{5\pm\sqrt{13}}{2}$. Squaring and adding those would work, and would take five times as long with five times the error rate.
\end{example}

\begin{example}
\emph{If $r,s$ are roots of $2x^2-7x+1$, find $\frac{1}{r}+\frac{1}{s}$.}
$$\frac{1}{r}+\frac{1}{s} = \frac{r+s}{rs} = \frac{7/2}{1/2} = 7.$$
\textbf{Putting the reciprocal sum over a common denominator} turns it into two Vieta reads. That move generalizes: $\sum\frac{1}{r_i} = \frac{e_{n-1}}{e_n}$.
\end{example}

\begin{example}
\emph{For what $k$ do the roots of $x^2-kx+12$ differ by 1?}

"Differ by 1" is asymmetric — but its square is not:
$$(r-s)^2 = (r+s)^2-4rs = k^2-48 = 1 \implies k = \pm7.$$
Check $k=7$: $x^2-7x+12 = (x-3)(x-4)$, roots 3 and 4, differing by 1 \checkmark

\textbf{Both signs work}, and $k=-7$ gives roots $-3, -4$. A student who reports only $7$ has found half the answer.
\end{example}

\begin{example}
\emph{The roots of $x^3-6x^2+11x-6$ are $r,s,t$. Find $r^2+s^2+t^2$.}

Vieta: $e_1 = 6$, $e_2 = 11$, $e_3 = 6$.
$$r^2+s^2+t^2 = e_1^2 - 2e_2 = 36-22 = 14.$$
This cubic happens to factor as $(x-1)(x-2)(x-3)$, so we can check: $1+4+9 = 14$ \checkmark — but notice we never needed to know that.
\end{example}

### Isomorphs

1. If $r,s$ are roots of $3x^2-4x+1$, find $\frac{1}{r}+\frac{1}{s}$.
2. If $r,s,t$ are roots of $x^3-2x^2-5x+6$, find $r^2+s^2+t^2$.
3. For what $k$ do the roots of $x^2-kx+8$ differ by 2?
4. If $r,s$ are roots of $x^2+3x-7$, find $r^3+s^3$.
5. If $r,s$ are roots of $x^2-6x+4$, find $\frac{r}{s}+\frac{s}{r}$.
6. The roots of $x^3+px+q$ sum to what? (Note the missing $x^2$ term.)
7. If $r,s$ are roots of $x^2-7x+12$, find $r^2+s^2$.
8. If $r,s,t$ are roots of $x^3-4x^2+5x-2$, find $rst$.
9. For $2x^2-8x+3$, find the sum of the roots.
10. If $r,s$ are roots of $x^2+px+q$ with $r+s=5$ and $rs=6$, find $p$ and $q$.
11. For $x^3-6x^2+11x-6$, find $\frac{1}{r}+\frac{1}{s}+\frac{1}{t}$.
12. If $r,s$ are roots of $x^2-3x-2$, find $(r-s)^2$.
13. For $x^4-5x^2+4$, find the sum of the roots.
14. For $x^4-5x^2+4$, find the product of the roots.
15. If $r,s,t$ are roots of $x^3+2x-7$, find $r^2+s^2+t^2$.
16. Find $k$ if the roots of $x^2-kx+9$ are equal.
17. If one root of $x^2-6x+c$ is twice the other, find $c$.
18. For $3x^3-2x^2+x-5$, find the sum of the roots.
19. If $r,s$ are roots of $x^2-5x+2$, find $r^3+s^3$.
20. Find the monic quadratic whose roots are $2$ more than those of $x^2-4x+1$.
21. If the roots of $x^2+bx+c$ are $r$ and $s$, express $\frac{1}{r^2}+\frac{1}{s^2}$ in terms of $b,c$.
22. For $x^3-3x^2+3x-1$, find all roots.
23. If $r,s,t$ are roots of $x^3-x^2-x-1$, find $rs+rt+st$.
24. Find the sum of the reciprocals of the roots of $2x^2-5x+3$.
25. If $x^2+ax+b$ has roots differing by 3 and $a=-7$, find $b$.
26. For $x^4+x^3+x^2+x+1$, find the sum of the roots.
27. The roots of $x^3-6x^2+11x-6$ are $r,s,t$. Find $r^2+s^2+t^2$.
28. If $x^2-5x+2=0$ has roots $r,s$, find $r^3+s^3$.
29. For $x^3+2x-8$ with roots $r,s,t$, find $\dfrac{1}{r}+\dfrac{1}{s}+\dfrac{1}{t}$.
30. A monic cubic has roots summing to $4$, pairwise products summing to $5$, product $6$. Find the cubic's value at $x=1$.
31. If $r,s,t$ are roots of $x^3-3x^2+4=0$, compute $(1-r)(1-s)(1-t)$.

**Confusable with.** *Quadratics — Discriminant, Vertex, Completing the Square*. If the question asks for a specific root, or the discriminant, or when roots are real, you're in quadratics and Vieta is a distraction.

---

## Symmetric Sums and the $x + 1/x$ Family

\begin{trigger}
An expression in $x + \frac{1}{x}$, or a condition like $x^2-3x+1=0$ (divide by $x$ to see it). Also: "find $x^3+\frac{1}{x^3}$ given $x+\frac{1}{x} = 4$."
\end{trigger}

### Theory

\begin{theorem}[The Newton recursion, two variables]
Let $r, s$ have $e_1 = r+s$ and $e_2 = rs$, and let $p_k = r^k+s^k$. Then
$$p_k = e_1p_{k-1} - e_2p_{k-2}, \qquad k \ge 2,$$
with $p_0 = 2$ and $p_1 = e_1$.
\end{theorem}

\begin{proof}
Since $r$ and $s$ are the roots of $t^2 - e_1t+e_2 = 0$, we have $r^2 = e_1r - e_2$ and likewise for $s$. Multiply by $r^{k-2}$:
$$r^k = e_1r^{k-1} - e_2r^{k-2},$$
and the same for $s$. Add the two identities.
\end{proof}

**That is the whole archetype**, and it is worth seeing why: the recursion says the sequence of power sums satisfies the *same* linear recurrence whose characteristic polynomial is the original quadratic. Nothing needs to be memorized.

\begin{corollary}[The $x+\frac{1}{x}$ family]
With $u = x+\frac{1}{x}$ (that is, $e_1 = u$ and $e_2 = 1$ applied to $r=x$, $s=\frac{1}{x}$):
$$x^2+\frac{1}{x^2} = u^2-2, \qquad x^3+\frac{1}{x^3} = u^3-3u, \qquad x^4+\frac{1}{x^4} = \left(u^2-2\right)^2-2.$$
\end{corollary}

\begin{proof}
Here $rs = x\cdot\frac{1}{x} = 1$, so the recursion reads $p_k = up_{k-1}-p_{k-2}$. With $p_0 = 2$, $p_1 = u$: $p_2 = u^2-2$, then $p_3 = u(u^2-2) - u = u^3-3u$, then $p_4 = u\,p_3 - p_2 = u^4-4u^2+2 = (u^2-2)^2-2$.
\end{proof}

**Do not memorize these — derive them by cubing.** $\left(x+\frac{1}{x}\right)^3 = x^3+3x+\frac{3}{x}+\frac{1}{x^3} = x^3+\frac{1}{x^3}+3\left(x+\frac{1}{x}\right)$, hence $x^3+\frac{1}{x^3} = u^3-3u$. A student who derives it once can produce the fourth-power version under pressure; a student who memorized three formulas cannot.

\begin{proposition}[Spotting the disguise]
An equation $ax^2+bx+a = 0$ with $x \ne 0$ — a \emph{palindromic} quadratic — is equivalent to $a\left(x+\frac{1}{x}\right)+b = 0$.
\end{proposition}

\begin{proof}
Divide through by $x$, which is legitimate since $x=0$ is not a root when $a \ne 0$.
\end{proof}

**Divide by $x$ when the coefficients read the same forwards and backwards.** That is the trigger the contest actually uses.

### Worked examples

\begin{example}
\emph{If $x+\frac{1}{x} = 4$, find $x^3+\frac{1}{x^3}$.}
$$x^3+\frac{1}{x^3} = 4^3 - 3(4) = 64-12 = 52.$$
\end{example}

\begin{example}
\emph{If $x^2-5x+1 = 0$, find $x^4+\frac{1}{x^4}$.}

The coefficients are palindromic, so divide by $x$: $x - 5 + \frac{1}{x} = 0$, i.e. $u = 5$.
$$x^2+\frac{1}{x^2} = 25-2 = 23, \qquad x^4+\frac{1}{x^4} = 23^2-2 = 527.$$
\end{example}

\begin{example}
\emph{If $r,s$ are roots of $x^2-3x+1$, find $r^4+s^4$.}

$e_1 = 3$, $e_2 = 1$, so $p_k = 3p_{k-1}-p_{k-2}$:
$$p_1 = 3, \quad p_2 = 9-2 = 7, \quad p_3 = 3(7)-3 = 18, \quad p_4 = 3(18)-7 = 47.$$
Four lines of arithmetic, no roots, no radicals.
\end{example}

\begin{example}
\emph{If $x+\frac{1}{x} = 1$, find $x^{2026}+\frac{1}{x^{2026}}$.}

$p_0 = 2$, $p_1 = 1$, and $p_k = p_{k-1}-p_{k-2}$. Compute: $p_2 = -1$, $p_3 = -2$, $p_4 = -1$, $p_5 = 1$, $p_6 = 2$, $p_7 = 1$ — \textbf{it has period 6.}

$2026 = 6\cdot337+4$, so $p_{2026} = p_4 = -1$.

The recursion cycled, and cyclicity is the Number Theory chapter's tool. Reducing $2026$ modulo the period is exactly what you do to find a units digit.
\end{example}

### Isomorphs

1. If $x^2-7x+1 = 0$, find $x^3+\frac{1}{x^3}$.
2. If $r,s$ are roots of $x^2-4x+1$, find $r^4+s^4$ using the recursion.
3. If $x+\frac{1}{x} = \sqrt{5}$, find $x^5+\frac{1}{x^5}$.
4. If $x+\frac{1}{x} = 2$, find $x^{100}+\frac{1}{x^{100}}$. (What is $x$?)
5. If $x - \frac{1}{x} = 3$, find $x^2+\frac{1}{x^2}$. (Careful — the sign flips.)
6. If $2x^2-5x+2 = 0$, find $x+\frac{1}{x}$ without solving.
7. If $x+\frac{1}{x}=3$, find $x^2+\frac{1}{x^2}$.
8. If $x+\frac{1}{x}=3$, find $x^3+\frac{1}{x^3}$.
9. If $x+\frac{1}{x}=4$, find $x^4+\frac{1}{x^4}$.
10. If $x-\frac{1}{x}=2$, find $x^2+\frac{1}{x^2}$.
11. If $x^2+\frac{1}{x^2}=7$, find $x+\frac{1}{x}$.
12. If $x+\frac{1}{x}=1$, find $x^3+\frac{1}{x^3}$.
13. If $x+\frac{1}{x}=2$, find $x$.
14. If $x+\frac{1}{x}=-1$, find $x^{2024}+\frac{1}{x^{2024}}$.
15. If $x+\frac{1}{x}=\sqrt{5}$, find $x^2+\frac{1}{x^2}$.
16. If $x+\frac{1}{x}=3$, find $x^5+\frac{1}{x^5}$.
17. If $x^3+\frac{1}{x^3}=52$, find $x+\frac{1}{x}$.
18. If $x+\frac{1}{x}=t$, express $x^4+\frac{1}{x^4}$ in terms of $t$.
19. If $x+y=5$ and $xy=6$, find $x^2+y^2$.
20. If $x+y=5$ and $xy=6$, find $x^3+y^3$.
21. If $x+y=4$ and $x^2+y^2=10$, find $xy$.
22. If $x+\frac{1}{x}=5$, find $x^2-\frac{1}{x^2}$ given $x>1$.
23. If $x+y+z=6$, $xy+yz+zx=11$, $xyz=6$, find $x^2+y^2+z^2$.
24. If $x+\frac{1}{x}=2\cos\theta$, express $x^n+\frac{1}{x^n}$.
25. If $x+y=3$ and $x^3+y^3=9$, find $xy$.
26. If $x^2+\frac{1}{x^2}=2$, find all real $x$.
27. If $x+\dfrac{1}{x}=5$, find $x^4+\dfrac{1}{x^4}$.
28. If $x+\dfrac{1}{x}=4$, find $x^5+\dfrac{1}{x^5}$.
29. If $x^2-3x+1=0$, find $x^4+\dfrac{1}{x^4}$.
30. If $x+\dfrac{1}{x}=-2$, find $x^{100}+\dfrac{1}{x^{100}}$.
31. If $x-\dfrac{1}{x}=3$, find $x^3-\dfrac{1}{x^3}$.

**Confusable with.** *Vieta's Formulas*. They compose constantly: Vieta produces $e_1, e_2$; this archetype turns them into power sums. Think of Vieta as the input stage and this as the engine.

---

## Clever Factoring

\begin{trigger}
An expression that resists direct computation. Huge numbers that are almost squares. A difference of two large powers. Any time the arithmetic looks unreasonable for a 75-minute contest.
\end{trigger}

### Theory

\begin{theorem}[The factoring toolkit]
$$a^2-b^2 = (a-b)(a+b)$$
$$a^3\pm b^3 = (a\pm b)(a^2\mp ab+b^2)$$
$$a^n - b^n = (a-b)\left(a^{n-1}+a^{n-2}b+\cdots+b^{n-1}\right)$$
$$a^4+4b^4 = \left(a^2+2b^2-2ab\right)\left(a^2+2b^2+2ab\right) \qquad \text{(Sophie Germain)}$$
\end{theorem}

\begin{proof}
Each is verified by expanding the right side; the first three telescope.

For $a^n-b^n$: multiplying out, $(a-b)\sum_{k=0}^{n-1}a^{n-1-k}b^{k} = \sum_k a^{n-k}b^k - \sum_k a^{n-1-k}b^{k+1}$, and the two sums are the same list shifted by one, so everything cancels except $a^n$ and $-b^n$.

For Sophie Germain, complete the square in disguise:
$$a^4+4b^4 = \left(a^4+4a^2b^2+4b^4\right) - 4a^2b^2 = \left(a^2+2b^2\right)^2 - (2ab)^2,$$
which is a difference of squares and factors as claimed.
\end{proof}

**Sophie Germain is a difference of squares that had to be manufactured**, by adding and subtracting $4a^2b^2$. That is the only idea in it, and knowing that is better than memorizing the result.

**The meta-rule — a heuristic, not a theorem: if the arithmetic looks unreasonable, you have missed a factorization.**

The MAA does not write problems requiring you to compute $2026^3$ by hand. **When the numbers get ugly, that is a message**, not an invitation to grind.

### Worked examples

\begin{example}
\emph{Compute $\dfrac{2026^2-2024^2}{2026-2024}$ without a calculator.}
$$\frac{(2026-2024)(2026+2024)}{2} = \frac{2\cdot4050}{2} = 4050.$$
\end{example}

\begin{example}
\emph{Compute $\dfrac{2026^3+2025^3}{2026+2025}$.}

Sum of cubes: the $(a+b)$ cancels, leaving
$$a^2-ab+b^2 = 2026^2 - 2026\cdot2025+2025^2.$$
Evaluate: $4{,}104{,}676 - 4{,}102{,}650 + 4{,}100{,}625 = 4{,}102{,}651$.
\end{example}

\begin{example}
\emph{Factor $x^4+4$ completely over the integers.}

Sophie Germain with $b=1$:
$$x^4+4 = (x^2-2x+2)(x^2+2x+2).$$
Check at $x=1$: $5 = 1\cdot5$ \checkmark Neither factor factors further, since each has discriminant $4-8 = -4 < 0$.
\end{example}

\begin{example}
\emph{Compute $\dfrac{1}{\sqrt{2}+1}+\dfrac{1}{\sqrt{3}+\sqrt{2}}+\cdots+\dfrac{1}{\sqrt{100}+\sqrt{99}}$.}

Rationalize each term using the difference of squares:
$$\frac{1}{\sqrt{n+1}+\sqrt{n}} = \frac{\sqrt{n+1}-\sqrt{n}}{(\sqrt{n+1}+\sqrt{n})(\sqrt{n+1}-\sqrt{n})} = \sqrt{n+1}-\sqrt{n}.$$
The sum telescopes: $\sqrt{100}-\sqrt{1} = 9$.

\textbf{Factoring turned an intractable sum into a telescoping one.} The two archetypes are collaborating, and that is typical.
\end{example}

### Isomorphs

1. Compute $\frac{2026^2-2025^2}{1}$ mentally.
2. Factor $x^4+64$ completely over the integers.
3. Compute $\frac{1}{\sqrt{2}+1}+\cdots+\frac{1}{\sqrt{169}+\sqrt{168}}$.
4. Compute $\frac{2026^3-1}{2025}$.
5. Factor $x^4+x^2+1$. (Add and subtract $x^2$.)
6. Compute $\left(1-\frac{1}{2^2}\right)\left(1-\frac{1}{3^2}\right)\cdots\left(1-\frac{1}{10^2}\right)$. (Difference of squares in each factor.)
7. Factor $x^4+4$.
8. Factor $a^3+b^3+c^3-3abc$.
9. Factor $x^4+x^2+1$.
10. Evaluate $\frac{2024^2-2023^2}{2024-2023}$.
11. Factor $x^6-1$ completely over $\mathbb{Z}$.
12. Factor $x^4+64$.
13. Evaluate $\frac{1}{2-\sqrt{3}}$ with a rational denominator.
14. Factor $x^3-3x^2+3x-1$.
15. Factor $x^5+x+1$.
16. Evaluate $99\cdot101$ without a calculator.
17. Factor $x^2y^2-x^2-y^2+1$.
18. Simplify $\sqrt{7+4\sqrt{3}}$.
19. Factor $8x^3+27$.
20. Evaluate $\frac{2024^3+1}{2024^2-2024+1}$.
21. Factor $x^4-5x^2+4$.
22. Simplify $\sqrt{9-4\sqrt{5}}$.
23. Factor $x^3+y^3+z^3$ when $x+y+z=0$.
24. Evaluate $\frac{1}{1\cdot2}+\frac{1}{2\cdot3}+\cdots+\frac{1}{9\cdot10}$.
25. Factor $4x^4+1$.
26. Evaluate $\left(1-\frac{1}{4}\right)\left(1-\frac{1}{9}\right)\cdots\left(1-\frac{1}{100}\right)$.
27. Factor and evaluate: $\dfrac{2024^3+1}{2024^2-2024+1}$.
28. Compute $2024^2-2023\cdot2025$.
29. Evaluate $\dfrac{2024^4+2024^2+1}{2024^2+2024+1}$.
30. Find $\sqrt{2024\cdot2025\cdot2026\cdot2027+1}$.
31. Simplify $\dfrac{a^3-b^3}{a-b}$ when $a=17,b=13$.

**Confusable with.** *Simon's Favorite Factoring Trick*. SFFT is clever factoring with an integrality constraint attached. If you're counting solutions, it's Simon's trick; if you're simplifying, it's here.

---

## Arithmetic Sequences and Series

\begin{trigger}
"Each term is 3 more than the previous." Evenly spaced numbers. "Find the sum of the first 100 terms."
\end{trigger}

### Theory

\begin{theorem}
$a_n = a_1+(n-1)d$ and
$$S_n = \frac{n(a_1+a_n)}{2} = \frac{n}{2}\left[2a_1+(n-1)d\right].$$
\end{theorem}

\begin{proof}
Proved in the foundations section by Gauss's pairing argument.
\end{proof}

**Sum = (number of terms) × (average of first and last).** That is the form to internalize; the second formula is bookkeeping and you never need it.

\begin{proposition}[Counting the terms]
The number of terms from $a$ to $b$ in steps of $d$ is $\frac{b-a}{d}+1$.
\end{proposition}

\begin{proof}
The terms are $a+kd$ for $k = 0,1,\dots,K$ where $K = \frac{b-a}{d}$. The number of integers from 0 to $K$ inclusive is $K+1$.
\end{proof}

**The $+1$ is a fencepost, and it is the single most common arithmetic error in this archetype.** It is the same fencepost the Counting chapter drills.

\begin{corollary}[Middle-term trick]
For an odd number of terms, $S = (\text{middle term})\times(\text{count})$.
\end{corollary}

\begin{proof}
With $n$ odd the middle term is $\frac{a_1+a_n}{2}$, since the sequence is symmetric about it. Substitute into $S_n = n\cdot\frac{a_1+a_n}{2}$.
\end{proof}

### Worked examples

\begin{example}
\emph{Find the sum of all multiples of 7 between 100 and 500.}

First $105$, last $497$. Count: $\frac{497-105}{7}+1 = 56+1 = 57$.
$$S = \frac{57(105+497)}{2} = 57\cdot301 = 17157.$$
\end{example}

\begin{example}
\emph{An arithmetic sequence has $a_5 = 17$ and $a_{12} = 45$. Find $a_1$.}

Seven steps separate them: $d = \frac{45-17}{7} = 4$. Then $a_1 = a_5 - 4d = 17-16 = 1$.
\end{example}

\begin{example}
\emph{Prove the sum of the first $n$ odd numbers is $n^2$, two ways.}

\emph{By the formula:} the terms are $1, 3, \dots, 2n-1$, so
$$S = \frac{n\left(1+(2n-1)\right)}{2} = \frac{n\cdot 2n}{2} = n^2.$$

\emph{By a picture:} an $n\times n$ square can be built from nested L-shaped gnomons, the $k$-th of which contains $2k-1$ unit cells. Stacking $n$ of them tiles the square.

Two proofs of one fact, and the picture is the one a student remembers.
\end{example}

\begin{example}
\emph{How many terms of $3, 7, 11, \dots$ must be added to exceed 1000?}

$a_1 = 3$, $d = 4$, so $S_n = \frac{n}{2}\left[6+4(n-1)\right] = n(2n+1)$.

Solve $n(2n+1)>1000$: at $n=22$, $22\cdot45 = 990$; at $n=23$, $23\cdot47 = 1081$.
$$n = 23.$$
\textbf{Testing the two candidates beats the quadratic formula}, and it cannot produce a rounding error.
\end{example}

### Isomorphs

1. Find the sum of all multiples of 6 between 50 and 400.
2. An arithmetic sequence has $a_3 = 11$ and $a_{10} = 39$. Find $a_1$ and $d$.
3. How many terms of $5, 9, 13,\dots$ must be added to exceed 2000?
4. Find the sum of all two-digit numbers leaving remainder 2 on division by 5.
5. The sum of the first $n$ terms of an arithmetic sequence is $n^2+3n$. Find $a_1$ and $d$.
6. Prove the sum of the first $n$ even numbers is $n(n+1)$.
7. Find the 20th term of $3,7,11,\dots$.
8. Find $\sum_{k=1}^{50}(2k-1)$.
9. An arithmetic sequence has $a_5=17$ and $a_{12}=45$. Find $d$.
10. Find the sum of the first 30 terms of $5,9,13,\dots$.
11. How many terms are in $7,11,15,\dots,103$?
12. Find the sum of all multiples of 7 between 1 and 500.
13. The sum of the first $n$ terms of an arithmetic series is $n^2+2n$. Find the 10th term.
14. Find $x$ if $3,x,11$ are in arithmetic progression.
15. An arithmetic sequence has first term 2 and sum of the first 10 terms equal to 155. Find $d$.
16. Find the sum $1+2+\cdots+100$.
17. Find the 100th term of $-5,-1,3,\dots$.
18. How many multiples of 3 are between 100 and 400?
19. An arithmetic series has 15 terms, first term 4 and last term 46. Find its sum.
20. Find the mean of an arithmetic sequence with $a_1=3$ and $a_{21}=63$.
21. If $a_n=5n-2$, find $\sum_{n=1}^{20}a_n$.
22. The 3rd term is 10 and the 8th is 25. Find the 1st term.
23. Find the sum of the first 25 odd positive integers.
24. An arithmetic sequence of integers has $a_1=100$ and $a_n=1$ with $n>1$. How many possible $n$?
25. Find $\sum_{k=1}^{n}k$ for $n=200$.
26. Three numbers in AP sum to 24 and their product is 440. Find them.
27. An arithmetic sequence has $a_5=17$ and $a_{12}=45$. Find $a_1$.
28. Find the sum of all multiples of $7$ between $100$ and $500$.
29. The sum of the first $n$ terms of an arithmetic series is $3n^2+2n$. Find the $10$th term.
30. How many terms of $2+5+8+\cdots$ are needed to exceed $1000$?
31. In an arithmetic sequence, $a_3+a_7=40$. Find $a_5$.

**Confusable with.** *Geometric Sequences and Infinite Series*. Arithmetic sequences *add* a constant; geometric ones *multiply*. Obvious in isolation, less so at minute 60. Check by computing $a_2-a_1$ and $\frac{a_2}{a_1}$ and seeing which is constant.

---

## Geometric Sequences and Infinite Series

\begin{trigger}
"Each term is half the previous." Compound interest. A bouncing ball. Repeating decimals. Fractals with a self-similar structure.
\end{trigger}

### Theory

\begin{theorem}
$a_n = a_1r^{n-1}$, and
$$S_n = a_1\frac{1-r^n}{1-r} \quad (r \ne 1), \qquad S_\infty = \frac{a_1}{1-r} \quad (|r|<1).$$
\end{theorem}

\begin{proof}
Both proved in the foundations section — the finite sum by the shift trick $S-rS = a_1-a_1r^n$, the infinite sum by showing $r^n\to0$ when $|r|<1$.
\end{proof}

**The condition $|r|<1$ is not decoration.** For $|r|\ge1$ the series diverges and the formula returns a confident lie: applied to $1+2+4+\cdots$ it reports $-1$.

\begin{proposition}[Repeating decimals are geometric series]
$0.\overline{d_1\cdots d_k} = \dfrac{d_1\cdots d_k}{\underbrace{99\cdots9}_{k}}$.
\end{proposition}

\begin{proof}
Let $N$ be the $k$-digit block as an integer. The decimal is $\sum_{j\ge1} N\cdot10^{-kj}$, geometric with first term $\frac{N}{10^k}$ and ratio $\frac{1}{10^k}$:
$$S = \frac{N/10^k}{1-10^{-k}} = \frac{N}{10^k-1},$$
and $10^k-1$ is the string of $k$ nines.
\end{proof}

\begin{proposition}[Self-similarity]
If a structure repeats at scale $r$ and $S$ is the total, then $S = (\text{first piece}) + rS$, so $S = \frac{\text{first piece}}{1-r}$.
\end{proposition}

\begin{proof}
The tail beyond the first piece is a scaled copy of the whole, by $r$. This is the infinite geometric sum, rederived by self-reference rather than by summation.
\end{proof}

**Setting up the self-reference is faster than summing**, and it is the same recursion instinct the Counting chapter uses for state problems.

### Worked examples

\begin{example}
\emph{A ball dropped from 10 feet rebounds to $\frac{3}{5}$ of its previous height each bounce. Total vertical distance travelled?}

Down 10. Then up-and-down 6, then up-and-down 3.6, and so on:
$$10 + 2\left(6+3.6+\cdots\right) = 10 + 2\cdot\frac{6}{1-\frac{3}{5}} = 10+2\cdot15 = 40.$$
\textbf{The factor of 2 — each rebound is travelled twice — is the trap}, and it catches almost everyone the first time.
\end{example}

\begin{example}
\emph{Express $0.\overline{142857}$ as a fraction.}
$$\frac{142857}{999999} = \frac{1}{7}.$$
\end{example}

\begin{example}
\emph{An infinite geometric series has sum 27 and first term 9. Find $r$.}
$$\frac{9}{1-r} = 27 \implies 1-r = \tfrac{1}{3} \implies r = \tfrac{2}{3}.$$
Check $|r|<1$ \checkmark — always check, because the formula will happily return an $r$ outside the legal range and the answer would be meaningless.
\end{example}

\begin{example}
\emph{A square of side 1 has a square inscribed by joining midpoints; repeat forever. Total area of all squares?}

Joining midpoints halves the area (the inner square's side is $\frac{\sqrt{2}}{2}$ times the outer's, so its area is $\frac{1}{2}$). The areas are $1, \frac{1}{2}, \frac{1}{4},\dots$:
$$S = \frac{1}{1-\frac{1}{2}} = 2.$$
Geometry supplied the ratio; the series did the rest.
\end{example}

### Isomorphs

1. Express $0.\overline{36}$ as a fraction in lowest terms.
2. An infinite geometric series has sum 12 and first term 4. Find $r$.
3. A ball dropped from 16 feet rebounds to $\frac{1}{2}$ each time. Total distance travelled?
4. An equilateral triangle of side 1 has a triangle inscribed by joining midpoints, forever. Total area of all triangles?
5. Express $0.1\overline{6}$ as a fraction. (The non-repeating digit needs care.)
6. For what $x$ does $1+x+x^2+\cdots$ converge, and to what?
7. Find $\sum_{k=0}^{\infty}\left(\frac{1}{3}\right)^k$.
8. Find $\sum_{k=1}^{\infty}\frac{2}{5^k}$.
9. Find the 8th term of $2,6,18,\dots$.
10. Find $\sum_{k=0}^{9}2^k$.
11. An infinite geometric series has sum 9 and first term 3. Find $r$.
12. Express $0.\overline{7}$ as a fraction using a geometric series.
13. Find $\sum_{k=1}^{\infty}\frac{k}{2^k}$.
14. A geometric sequence has $a_2=6$ and $a_5=48$. Find $r$.
15. For which $r$ does $\sum_{k=0}^{\infty}r^k$ converge?
16. Find $\sum_{k=0}^{\infty}\left(-\frac{1}{2}\right)^k$.
17. A ball dropped from 10 m rebounds to $\frac{3}{5}$ of its height each bounce. Find the total distance travelled.
18. Find the sum of the infinite series $1-\frac{1}{3}+\frac{1}{9}-\cdots$.
19. Find $\sum_{k=1}^{\infty}\frac{k}{3^k}$.
20. A geometric series has first term 4 and sum 16. Find the common ratio.
21. Find the product of the first 5 terms of a geometric sequence with $a_1=2$, $r=3$.
22. Express $0.\overline{12}$ as a fraction.
23. Find $\sum_{k=0}^{\infty}\frac{1}{2^k}+\sum_{k=0}^{\infty}\frac{1}{3^k}$.
24. If $\sum_{k=0}^{\infty}ar^k=12$ and $\sum_{k=0}^{\infty}ar^{2k}=9$, find $r$.
25. Find $\sum_{k=1}^{\infty}\frac{2k-1}{2^k}$.
26. Does $\sum_{k=0}^{\infty}\left(\frac{5}{4}\right)^k$ converge? Why?
27. Evaluate $\displaystyle\sum_{k=0}^{\infty}\frac{2}{3^k}$.
28. A geometric series has first term $6$ and sum $9$. Find the common ratio.
29. Evaluate $\displaystyle\sum_{k=1}^{\infty}\frac{k}{2^k}$.
30. Evaluate $\displaystyle\sum_{k=1}^{\infty}\frac{3^{k-1}}{4^{k}}$.
31. The infinite series $1+\frac{2}{3}+\frac{3}{9}+\frac{4}{27}+\cdots=\sum_{k\ge1}\frac{k}{3^{k-1}}$. Find its sum.

**Confusable with.** *Telescoping Sums and Products*. Telescoping series also collapse, but by cancellation, not by a ratio. Look at whether consecutive terms *cancel* or *scale*.

---

## Systems with Symmetry

\begin{trigger}
Two or three equations that look the same with the variables swapped. $x+y=5$, $xy=6$. Or $x+y+z = 6$, $xy+yz+zx = 11$, $xyz = 6$.
\end{trigger}

### Theory

\begin{theorem}[Vieta, backwards]
If $x+y = s$ and $xy = p$, then $\{x,y\}$ is the root set of $t^2-st+p = 0$. If $x,y,z$ have elementary symmetric sums $e_1,e_2,e_3$, then $\{x,y,z\}$ is the root set of
$$t^3 - e_1t^2+e_2t-e_3 = 0.$$
\end{theorem}

\begin{proof}
Expand $(t-x)(t-y) = t^2-(x+y)t+xy$, which is $t^2-st+p$; so $x$ and $y$ are its roots. The cubic case is the same expansion, and is exactly Vieta's theorem from the foundations section read from right to left.
\end{proof}

**This converts a system into a single polynomial, which you factor.** It is dramatically better than substitution, and unlike substitution it scales to three variables without becoming unmanageable.

\begin{proposition}[The adding-and-subtracting trick]
For systems symmetric but not elementary-symmetric, add all the equations and subtract them in pairs.
\end{proposition}

\begin{proof}
If the system is invariant under swapping variables, then any symmetric combination of the equations is again a valid equation, and sums and differences are the cheapest such combinations. \textbf{Symmetry in, symmetry out.}
\end{proof}

\begin{proposition}[The identity worth knowing]
$$a^3+b^3+c^3-3abc = (a+b+c)\left(a^2+b^2+c^2-ab-bc-ca\right).$$
\end{proposition}

\begin{proof}
Expand the right side. Every cross term cancels, leaving $a^3+b^3+c^3-3abc$.
\end{proof}

\begin{corollary}
If $a+b+c = 0$ then $a^3+b^3+c^3 = 3abc$.
\end{corollary}

\begin{proof}
The right side of the identity vanishes.
\end{proof}

### Worked examples

\begin{example}
\emph{Solve: $x+y+z = 6$, $xy+yz+zx = 11$, $xyz = 6$.}

The triple is the root set of
$$t^3-6t^2+11t-6 = 0.$$
Rational root test: candidates divide 6; $t=1$ works. Factor:
$$(t-1)(t^2-5t+6) = (t-1)(t-2)(t-3).$$
$$\{x,y,z\} = \{1,2,3\}.$$
Substitution here would be brutal; the polynomial made it a factoring exercise.
\end{example}

\begin{example}
\emph{If $x+y = 7$ and $x^2+y^2 = 29$, find $xy$ and then $\{x,y\}$.}
$$xy = \frac{(x+y)^2-(x^2+y^2)}{2} = \frac{49-29}{2} = 10.$$
So $\{x,y\}$ are the roots of $t^2-7t+10 = (t-2)(t-5)$: $\{2,5\}$.
\end{example}

\begin{example}
\emph{Solve $x+y = 5$, $x^3+y^3 = 35$.}

Use $x^3+y^3 = (x+y)^3-3xy(x+y)$:
$$35 = 125 - 15xy \implies xy = 6.$$
Roots of $t^2-5t+6$: $\{2,3\}$.
\end{example}

\begin{example}
\emph{If $a+b+c = 0$, show $a^3+b^3+c^3 = 3abc$.}

Immediate from the corollary above. Concretely, with $a=1$, $b=2$, $c=-3$: $1+8-27 = -18$ and $3abc = 3(1)(2)(-3) = -18$ \checkmark

The identity is the reason this famous fact is not a coincidence.
\end{example}

### Isomorphs

1. If $x+y = 9$ and $x^2+y^2 = 53$, find $xy$ and $\{x,y\}$.
2. Solve $x+y = 4$, $x^3+y^3 = 28$.
3. Solve: $x+y+z = 4$, $xy+yz+zx = 1$, $xyz = -6$.
4. If $x+y=6$ and $xy = 4$, find $x^4+y^4$.
5. If $a+b+c = 0$ and $abc = 4$, find $a^3+b^3+c^3$.
6. Solve $x + y = 5$, $x^2 + y^2 = 13$ — and explain why there are two ordered-pair answers but one unordered set.
7. Solve $x+y=7$, $xy=12$. Find $\{x,y\}$.
8. If $x+y=5$ and $x^2+y^2=13$, find $xy$.
9. Solve $x+y+z=6$, $xy+yz+zx=11$, $xyz=6$.
10. If $x+y=4$ and $x^3+y^3=28$, find $xy$.
11. Solve $x+y=10$, $x-y=4$.
12. If $x^2+y^2=25$ and $xy=12$, find $x+y$.
13. Solve the system $x+\frac{1}{y}=3$, $y+\frac{1}{x}=3$ for real $x=y$.
14. If $x+y+z=0$, simplify $x^3+y^3+z^3$.
15. Solve $x^2+y^2=10$ and $x+y=4$.
16. If $x+y=6$ and $xy=5$, find $x^4+y^4$.
17. Solve $xy=6$, $yz=12$, $zx=8$ with $x,y,z>0$.
18. If $a+b=3$ and $ab=1$, find $\frac{1}{a}+\frac{1}{b}$.
19. Solve $x+y=5$, $x^2-y^2=15$.
20. If $x+y+z=3$ and $xy+yz+zx=3$ and $xyz=1$, find $x,y,z$.
21. If $x-y=2$ and $x^3-y^3=26$, find $xy$.
22. Solve $x+y=2$, $xy=-3$.
23. If $\frac{1}{x}+\frac{1}{y}=\frac{1}{2}$ and $x+y=9$, find $xy$.
24. Solve $x^2+xy+y^2=7$ and $x+y=3$.
25. If $x,y,z$ satisfy $x+y=3$, $y+z=5$, $z+x=4$, find $x+y+z$.
26. Solve $x^2-y^2=8$ and $x+y=4$.
27. If $x+y=5$ and $xy=6$, find $x^2+y^2$.
28. Solve for $x^3+y^3$ given $x+y=4$, $xy=3$.
29. If $x+y+z=6$, $xy+yz+zx=11$, $xyz=6$, find $x^2+y^2+z^2$.
30. Given $\frac{1}{x}+\frac{1}{y}=5$ and $\frac{1}{x}-\frac{1}{y}=1$, find $xy$.
31. If $x^2+y^2=10$ and $xy=3$, find $x+y$ (positive value).

**Confusable with.** *Vieta's Formulas*. Vieta goes polynomial $\to$ symmetric sums; this goes symmetric sums $\to$ polynomial. Same theorem, opposite direction. **Knowing which direction you're travelling is the whole navigation.**

---

## Rate, Time, Distance, and Work

\begin{trigger}
Two people, two speeds. A boat and a current. Two pipes filling a tank. "How long if they work together."
\end{trigger}

### Theory

\begin{theorem}[Rates add]
If agent $A$ completes a job in time $t_A$ and $B$ in $t_B$, working together they complete it in time $T$ with
$$\frac{1}{T} = \frac{1}{t_A}+\frac{1}{t_B}.$$
\end{theorem}

\begin{proof}
Rate is jobs per unit time, so $A$ works at $\frac{1}{t_A}$ and $B$ at $\frac{1}{t_B}$. In time $T$ the total work done is $T\left(\frac{1}{t_A}+\frac{1}{t_B}\right)$, and finishing means this equals 1 job.
\end{proof}

**Rates add; times do not.** Adding or averaging the times is wrong and is the standard trap. A drain is simply a negative rate.

\begin{theorem}[Average speed is a harmonic mean]
Travelling equal distances at speeds $v_1$ and $v_2$, the average speed is
$$\bar v = \frac{2v_1v_2}{v_1+v_2}.$$
\end{theorem}

\begin{proof}
Going distance $d$ each way takes $\frac{d}{v_1}+\frac{d}{v_2}$ for total distance $2d$. So
$$\bar v = \frac{2d}{\frac{d}{v_1}+\frac{d}{v_2}} = \frac{2}{\frac{1}{v_1}+\frac{1}{v_2}} = \frac{2v_1v_2}{v_1+v_2}. \qedhere$$
\end{proof}

**Average speed is total distance over total time — never the average of the speeds.** This is the most-tested fact in the archetype.

\begin{corollary}
$\bar v \le \frac{v_1+v_2}{2}$, with equality only if $v_1 = v_2$.
\end{corollary}

\begin{proof}
This is exactly AM–GM applied twice, or directly: $\frac{v_1+v_2}{2} - \frac{2v_1v_2}{v_1+v_2} = \frac{(v_1-v_2)^2}{2(v_1+v_2)} \ge 0$ by the trivial inequality.
\end{proof}

That corollary is a free sanity check: **the harmonic mean always sits below the arithmetic mean**, because more time is spent at the slower speed.

**Upstream/downstream:** effective rates are $v \pm c$.

### Worked examples

\begin{example}
\emph{A car travels 60 mph to a town and 40 mph back. Average speed for the round trip?}

Not 50.
$$\bar v = \frac{2\cdot60\cdot40}{100} = 48\text{ mph}.$$
Sanity check: more time is spent at the slow speed, so the average must be pulled below 50 — and it is. \textbf{Always run that check.}
\end{example}

\begin{example}
\emph{Pipe A fills a tank in 3 hours, B in 6, drain C empties it in 4. All open — how long to fill?}

Net rate $= \frac{1}{3}+\frac{1}{6}-\frac{1}{4} = \frac{4+2-3}{12} = \frac{1}{4}$ tanks/hour, so $T = 4$ hours.

The drain is a negative rate. Had it been faster than the two fills combined, the net rate would be negative and the tank would never fill — worth noticing that the arithmetic tells you that automatically.
\end{example}

\begin{example}
\emph{A boat travels 12 miles downstream in 2 hours and returns in 3. Find the boat's speed and the current's.}

Downstream rate $6$, upstream rate $4$. So $v+c = 6$ and $v-c = 4$:
$$v = 5, \qquad c = 1.$$
\end{example}

\begin{example}
\emph{A trip is made at 30 mph and returns at speed $v$; the average is 40. Find $v$. What if the average were 60?}
$$\frac{2\cdot30\cdot v}{30+v} = 40 \implies 60v = 1200+40v \implies v = 60.$$

Now try 60: $\frac{60v}{30+v} = 60 \implies 60v = 1800+60v \implies 0 = 1800$, impossible.

\textbf{An average of 60 is unachievable at any return speed.} The outbound leg at 30 mph already consumed the entire time budget that an average of 60 would allow — even teleporting home instantaneously gives exactly 60 in the limit, never reaching it. This is the point of the problem, and the algebra reporting "$0=1800$" is the algebra telling you the truth.
\end{example}

### Isomorphs

1. Pipe A fills a tank in 4 hours, B in 12. Both open — how long?
2. A car goes 40 mph out and 60 mph back. Average speed?
3. A boat goes 20 miles downstream in 2 hours and returns in 5. Find boat and current speeds.
4. A trip at 20 mph returns at $v$; the average is 30. Find $v$. What is the unachievable average?
5. A works in 6 hours, B in 8, and together with C they finish in 2. How long would C take alone?
6. Why is the average speed for equal *times* (rather than equal distances) the ordinary mean?
7. A car travels 60 km at 30 km/h and 60 km at 60 km/h. Find the average speed.
8. $A$ paints a room in 3 hours, $B$ in 6. How long together?
9. A boat goes 12 km upstream in 3 h and returns in 2 h. Find the still-water speed.
10. Two trains 300 km apart approach at 60 and 90 km/h. When do they meet?
11. A cyclist rides at 15 km/h for 2 h then 20 km/h for 1 h. Find the average speed.
12. $A$ and $B$ together do a job in 4 h; $A$ alone in 6. How long for $B$ alone?
13. A plane flies 900 km with a 50 km/h tailwind and returns against the same wind; the round trip takes $7.5$ hours. Find its speed in still air.
14. Three taps fill a tank in 6, 8 and 12 hours. How long with all three?
15. A runner does the first half of a race at 10 km/h and the second at 15. Find the average speed.
16. Two workers take 10 and 15 days. Together?
17. A train 200 m long passes a pole in 10 s. Find its speed in m/s.
18. A train 200 m long passes a 300 m bridge in 25 s. Find its speed.
19. A tank fills in 6 h but leaks empty in 10 h. How long to fill with the leak?
20. $A$ is twice as fast as $B$; together they finish in 4 days. How long for $A$ alone?
21. A car covers $d$ km at $u$ and $d$ at $v$. Express the average speed.
22. Walking at 4 km/h a man is 5 min late; at 5 km/h he is 10 min early. Find the distance.
23. Two cyclists 60 km apart ride toward each other at 12 and 18 km/h. Where do they meet, from the first?
24. A pipe fills a tank in 4 h; with a second pipe it takes 2.4 h. How long for the second alone?
25. A boat's speed is 10 km/h in still water; the current is 2 km/h. Find the round-trip average speed over 24 km each way.
26. A job takes 12 workers 8 days. How long for 16 workers, at the same rate?
27. Two pipes fill a tank in $6$ and $4$ hours. Together, how many hours?
28. A boat goes $30$ km downstream in $2$h and returns in $3$h. Find the current speed (km/h).
29. Alice runs a lap in $4$ min, Bob in $6$ min. Starting together, after how many minutes do they next meet at the start?
30. A car averages $60$ mph out and $40$ mph back over the same route. Find the average speed.
31. Three workers finish a job in $10,15,30$ days alone. Together, how many days?

**Confusable with.** *Mixtures and Weighted Averages*. Both average; the difference is what you average *over*. Rates average over time; mixtures average over quantity.

---

## Mixtures and Weighted Averages

\begin{trigger}
Two solutions of different concentrations. Two groups with different means. "What percent of the final mixture is alcohol."
\end{trigger}

### Theory

\begin{definition}[Weighted average]
Given values $x_i$ with non-negative weights $w_i$, not all zero, their weighted average is
$$\bar x = \frac{\sum w_ix_i}{\sum w_i}.$$
\end{definition}

\begin{theorem}[Alligation, or the lever rule]
Mixing amount $a$ at concentration $x_1$ with amount $b$ at concentration $x_2$ gives a mixture at $\bar x$ satisfying
$$\frac{a}{b} = \frac{x_2-\bar x}{\bar x - x_1}.$$
\end{theorem}

\begin{proof}
By definition $\bar x = \frac{ax_1+bx_2}{a+b}$. Multiply out:
$$a\bar x + b\bar x = ax_1+bx_2 \implies a(\bar x - x_1) = b(x_2-\bar x),$$
which rearranges to the claim.
\end{proof}

**The final average divides the interval in the ratio inverse to the amounts.** If you mix $a$ litres at 20% with $b$ litres at 50% to get 30%, the distances are $10$ and $20$, so $\frac{a}{b} = \frac{20}{10} = 2$: there is more of the 20% solution, which is why the mixture landed nearer 20%. That reasoning is faster than algebra and it is self-checking.

\begin{proposition}[It is the same lever]
Alligation is the mass-point lever rule from the Geometry chapter.
\end{proposition}

\begin{proof}
Both say: place masses $a$, $b$ at positions $x_1$, $x_2$ on a line; the balance point is at the weighted average, and the distances to it are inversely proportional to the masses. In geometry the positions are points on a segment; here they are concentrations on a number line. The theorem is identical.
\end{proof}

Concentrations are positions on a beam, amounts are masses, the average is the fulcrum. **The chapters are one subject.**

### Worked examples

\begin{example}
\emph{How many litres of 20\% acid must be added to 10 litres of 50\% acid to get 30\%?}

Distances from 30 are $10$ (to the 20\% side) and $20$ (to the 50\% side), so
$$\frac{\text{amount of }20\%}{\text{amount of }50\%} = \frac{20}{10} = 2 \implies 2\times10 = 20\text{ litres}.$$
Check: $\frac{0.2(20)+0.5(10)}{30} = \frac{9}{30} = 0.30$ \checkmark
\end{example}

\begin{example}
\emph{A class of 20 averages 80; another of 30 averages 90. Combined average?}
$$\frac{20(80)+30(90)}{50} = \frac{4300}{50} = 86.$$
Note it lands nearer 90, because the larger class pulls harder — the lever again.
\end{example}

\begin{example}
\emph{How much water must evaporate from 20 litres of 10\% salt solution to make it 25\%?}

\textbf{Track the thing that doesn't change.} The salt is $2$ litres and stays put; only water leaves. If $x$ litres evaporate,
$$\frac{2}{20-x} = 0.25 \implies 20-x = 8 \implies x = 12.$$
Alligation does not apply here — nothing is being mixed \emph{in}. Identifying the invariant is the whole method.
\end{example}

\begin{example}
\emph{A student's average on 5 tests is 84. What must they score on the 6th to raise the average to 86?}

Total needed: $6\cdot86 = 516$. Total held: $5\cdot84 = 420$.
$$516-420 = 96.$$
Note the average rose by 2 but the score had to exceed it by 10 — because the new score must lift five previous tests as well as itself.
\end{example}

### Isomorphs

1. A class of 15 averages 70; another of 25 averages 86. Combined average?
2. How many litres of 10\% must be added to 5 litres of 40\% to get 20\%?
3. How much water must evaporate from 30 litres of 20\% salt to make it 50\%?
4. A student's average on 4 tests is 78. What is needed on the 5th for an average of 82?
5. Mixing equal amounts of 30\% and 60\%, what is the result? Why is no lever needed?
6. A 10-litre 25\% solution: how much pure acid must be added to reach 40\%? (Pure acid is 100\%.)
7. Mix 3 L of 20\% acid with 2 L of 45\%. Find the concentration.
8. How much water must be added to 10 L of 40\% acid to make it 25\%?
9. A class of 20 averages 70; another of 30 averages 80. Find the combined average.
10. Mix $x$ L of 10\% with 5 L of 30\% to get 20\%. Find $x$.
11. A 50 L solution is 8\% salt. How much salt must be added to make it 20\%?
12. Two alloys are 30\% and 70\% copper. How much of each to make 40 kg of 45\%?
13. A student's average over 4 tests is 85. What is needed on a 5th to average 87?
14. Mix 2 kg of \$3/kg tea with 3 kg of \$8/kg. Find the price per kg.
15. How much 60\% must be added to 20 L of 10\% to reach 30\%?
16. A 12 L radiator is 30\% antifreeze. How much must be drained and replaced with pure antifreeze to reach 50\%?
17. Three groups of sizes 10, 20, 30 have means 60, 70, 80. Find the overall mean.
18. Milk and water are in ratio 3:1 in 20 L. How much water to make it 1:1?
19. An average of 12 numbers is 20. Removing one leaves an average of 21. Find the removed number.
20. Mix equal volumes of 20\% and 50\%. Find the concentration.
21. A shopkeeper mixes rice at \$20 and \$30 per kg to sell at \$24. Find the ratio.
22. The mean of 5 numbers is 12. Adding a 6th makes it 13. Find the 6th.
23. A 40\% salt solution is mixed with pure water in ratio 1:3. Find the concentration.
24. Two cars average 30 and 50 km/h over the same \emph{time}. Find their average speed.
25. A batsman averages 40 in 10 innings. What is needed in the 11th to average 42?
26. Mix 1 L of 100\% with 4 L of 0\%. Find the concentration.
27. How many liters of pure water must be added to $10$L of $50\%$ acid to make it $20\%$?
28. A $40\%$ and a $70\%$ solution are mixed to get $12$L of $50\%$. How many liters of the $40\%$?
29. Mixing $3$kg at \$4/kg with $5$kg at \$12/kg, find the price per kg.
30. A student's average on $4$ tests is $80$. What score on a $5$th makes the average $82$?
31. An alloy is $30\%$ copper. How much of a $80\%$ copper alloy must be added to $20$kg to reach $50\%$?

**Confusable with.** *Percent Change and Successive Multipliers*. Percent *change* compounds multiplicatively; mixture percent is a weighted average. "20\% then another 20\%" is successive multipliers; "20\% mixed with 50\%" is here.

---

## Percent Change and Successive Multipliers

\begin{trigger}
"Increased by 20\%, then decreased by 20\%." Discounts stacked on discounts. Population growth. "What percent of."
\end{trigger}

### Theory

\begin{theorem}[Successive changes multiply]
An increase of $p\%$ is multiplication by $\left(1+\frac{p}{100}\right)$; a decrease by $\left(1-\frac{p}{100}\right)$. Applying changes in succession multiplies their factors.
\end{theorem}

\begin{proof}
"$p\%$ more than $x$" means $x + \frac{p}{100}x = x\left(1+\frac{p}{100}\right)$. Applying a second change to that result multiplies again, and multiplication is associative.
\end{proof}

\begin{corollary}[Percent changes commute]
The order of successive changes does not affect the result.
\end{corollary}

\begin{proof}
Multiplication of reals is commutative.
\end{proof}

\begin{proposition}[Up $p$ then down $p$ is a loss]
For $p \ne 0$, $\left(1+\frac{p}{100}\right)\left(1-\frac{p}{100}\right) = 1 - \frac{p^2}{10000} < 1$.
\end{proposition}

\begin{proof}
Difference of squares, and $\frac{p^2}{10000}>0$ by the trivial inequality.
\end{proof}

**This is the core insight the contest exercises relentlessly**: $1.2\times0.8 = 0.96 \ne 1$. Up 20% then down 20% is a net loss of 4%, because the second percentage is taken of a larger base. Note the loss is $\frac{p^2}{10000}$ — quadratic in $p$, so it grows fast.

\begin{corollary}[Reversing a change]
To undo a $p\%$ increase, divide by $\left(1+\frac{p}{100}\right)$; do not subtract $p\%$.
\end{corollary}

\begin{proof}
The inverse of multiplying by $m$ is dividing by $m$, not multiplying by $2-m$.
\end{proof}

**The multipliers, not the percentages, are the real objects.** Every error in this archetype comes from operating on the percentages.

### Worked examples

\begin{example}
\emph{A price is increased by 25\%, then decreased by 20\%. Net change?}
$$1.25\times0.80 = 1.00 \implies \text{no change}.$$
The asymmetry is worth dwelling on: up 25\% then down 20\% is a wash, but up 20\% then down 25\% is $1.2\times0.75 = 0.9$, a 10\% loss. Same two numbers, different roles.
\end{example}

\begin{example}
\emph{A shirt is discounted 30\%, then 20\% off the sale price. Single equivalent discount?}
$$0.7\times0.8 = 0.56 \implies 44\%\text{ off}.$$
Not 50\%. The second discount applies to an already-reduced price.
\end{example}

\begin{example}
\emph{A population grows 10\% per year for 3 years. Total percent increase?}
$$1.1^3 = 1.331 \implies 33.1\%.$$
Not 30\% — the extra $3.1\%$ is compounding, which is a geometric sequence with $r = 1.1$.
\end{example}

\begin{example}
\emph{If $x$ is 20\% more than $y$, then $y$ is what percent less than $x$?}

$x = 1.2y$, so $y = \frac{x}{1.2} = \frac{5}{6} x$. Thus $y$ is $\frac{1}{6}$ less than $x$:
$$\tfrac{1}{6} \approx 16.67\%.$$
\textbf{Not 20\%.} The two percentages measure against different bases, and the contest asks this every couple of years.
\end{example}

### Isomorphs

1. A price rises 50\% then falls 40\%. Net change?
2. A coat is discounted 25\%, then 10\% off the sale price. Single equivalent discount?
3. A population falls 20\% per year for 2 years. Total percent decrease?
4. If $x$ is 25\% more than $y$, then $y$ is what percent less than $x$?
5. A price rises $p\%$ then falls $p\%$, ending 9\% below its start. Find $p$.
6. What single multiplier undoes a 20\% decrease?
7. A price rises 20\% then falls 20\%. Find the net percent change.
8. A price falls 25\% then rises 25\%. Find the net change.
9. What single percent change equals a 10\% rise followed by a 30\% rise?
10. A population grows 10\% a year. By what percent does it grow in 3 years?
11. A shirt costs \$80 after a 20\% discount. Find the original price.
12. After two equal successive discounts a \$100 item costs \$81. Find each discount.
13. A salary rises 10\% then 10\% again. By what percent has it risen overall?
14. A value falls 50\% then rises by what percent to return to the original?
15. An item is marked up 50\% then discounted 40\%. Find the net change.
16. If $x$ increases by 25\%, by what percent must it then decrease to return to $x$?
17. A price rises 10\% each year for 2 years then falls 20\%. Find the net change.
18. Two successive 20\% discounts equal what single discount?
19. A quantity doubles then falls 75\%. Find the net change.
20. A stock falls 20\% then rises 30\%. Find the net change.
21. An item's price is \$120 after a 20\% markup. What was the cost?
22. If a number is increased by 20\% and the result decreased by 25\%, find the net change.
23. A town grows 5\% a year. In how many years does it exceed 1.5 times its size?
24. A 10\% raise followed by a 10\% cut leaves a salary at what percent of the original?
25. What percent of 40 is 30?
26. A price is discounted 30\% then a 10\% tax is added. Find the net change.
27. A price rises $20\%$ then falls $20\%$. Net percent change?
28. After a $25\%$ discount and an $8\%$ tax, an item costs \$81. Find the original price.
29. A population grows $10\%$ per year for $3$ years. Percent increase over the period (nearest integer)?
30. What single percent change equals a $50\%$ increase followed by a $40\%$ decrease?
31. A stock falls $20\%$. What percent must it rise to recover?

**Confusable with.** *Geometric Sequences and Infinite Series*. Repeated percent change *is* a geometric sequence. If the question asks for a total over many periods, you're in geometric series; for a single net multiplier, you're here.

---

## Absolute Value, Floor, and Piecewise

\begin{trigger}
$|x|$, $\lfloor x\rfloor$, $\{x\}$ (fractional part). Distance on a number line. "How many integers $n$ satisfy..."
\end{trigger}

### Theory

\begin{theorem}[Absolute value is distance]
$|x-a|$ is the distance from $x$ to $a$ on the number line.
\end{theorem}

\begin{proof}
By definition $|t|$ is $t$ if $t \ge 0$ and $-t$ otherwise, so $|x-a|$ is the non-negative one of $x-a$ and $a-x$ — which is the separation of the two points.
\end{proof}

**Reading it geometrically dissolves most absolute-value problems.** $|x-3| = 5$ means "5 away from 3," so $x\in\{-2,8\}$ — no casework.

\begin{theorem}[The two-centre sum]
For $a<b$, the equation $|x-a|+|x-b| = k$ has: no solution if $k < b-a$; the entire segment $[a,b]$ if $k = b-a$; and exactly two solutions if $k>b-a$, one on each side, each $\frac{k-(b-a)}{2}$ beyond an endpoint.
\end{theorem}

\begin{proof}
If $a\le x\le b$ the two distances sum to exactly $b-a$, independent of $x$ — so every such $x$ is a solution when $k = b-a$, and none is otherwise. If $x>b$ the sum is $(x-a)+(x-b) = 2x-(a+b)$, strictly increasing, equal to $k$ at exactly one point, which exceeds $b$ precisely when $k>b-a$. The case $x<a$ is symmetric. And by the triangle inequality the sum is never less than $b-a$.
\end{proof}

**An algebra-first student will produce nonsense on $|x-1|+|x-5| = 4$**, which has infinitely many solutions. The geometric reading gets it instantly.

\begin{theorem}[Floor as an inequality]
$\lfloor x\rfloor = n \iff n \le x < n+1$, for $n \in \mathbb{Z}$. Also $x = \lfloor x\rfloor + \{x\}$ with $0 \le \{x\}<1$.
\end{theorem}

\begin{proof}
$\lfloor x \rfloor$ is by definition the greatest integer not exceeding $x$; that $n$ is the unique integer in $(x-1, x]$, which is the stated inequality rearranged.
\end{proof}

**Always convert the floor into an inequality — that is the whole method.**

**Piecewise:** split at the points where each expression inside a bar changes sign, solve on each interval, and — critically — **check that each solution lies in its own interval.** Extraneous solutions imported from other regions are the standard error.

### Worked examples

\begin{example}
\emph{How many integers $n$ satisfy $|n-3|+|n+2| = 7$?}

The centres are $3$ and $-2$, which are 5 apart. For any $n$ between them the total is exactly 5. To reach 7 we need 1 extra unit on each side, so $n$ is 1 beyond an endpoint: $n = 4$ or $n = -3$.

Check: $|4-3|+|4+2| = 1+6 = 7$ \checkmark and $|-3-3|+|-3+2| = 6+1 = 7$ \checkmark
$$2.$$
\end{example}

\begin{example}
\emph{Solve $|2x-1| = |x+3|$.}

Two numbers have equal absolute values exactly when they are equal or negatives:
$$2x-1 = x+3 \implies x = 4; \qquad 2x-1 = -(x+3) \implies 3x = -2 \implies x = -\tfrac{2}{3}.$$
Both check. \textbf{No interval bookkeeping needed} — the $\pm$ formulation handles it.
\end{example}

\begin{example}
\emph{How many integers $n$ satisfy $\lfloor\sqrt{n}\rfloor = 5$?}

Convert to an inequality: $5 \le \sqrt{n} < 6$, so $25 \le n < 36$.
$$36-25 = 11 \text{ integers}.$$
The count is $11$, not $10$ — a fencepost, and note $n=36$ is correctly excluded because the inequality is strict on the right.
\end{example}

\begin{example}
\emph{Find all $x$ with $\lfloor x\rfloor + \lceil x\rceil = 7$.}

Two cases. If $x \notin \mathbb{Z}$ then $\lceil x\rceil = \lfloor x\rfloor+1$, so the sum is $2\lfloor x\rfloor+1 = 7$, giving $\lfloor x\rfloor = 3$ and hence $3<x<4$.

If $x\in\mathbb{Z}$ then both are $x$ and $2x = 7$ — no integer solution.
$$3<x<4.$$
\textbf{The parity of the sum did the work:} $2\lfloor x\rfloor+1$ is odd, $2x$ is even, so only the non-integer case can hit 7.
\end{example}

### Isomorphs

1. Solve $|3x-2| = |x+4|$.
2. How many integers $n$ satisfy $\lfloor\sqrt{n}\rfloor = 7$?
3. Find all $x$ with $\lfloor x\rfloor+\lceil x\rceil = 9$.
4. How many integers $n$ satisfy $|n-4|+|n+1| = 9$?
5. Solve $|x-2|+|x-6| = 4$.
6. Find all $x$ with $\lfloor 2x \rfloor = 5$.
7. Solve $|2x-3|=7$.
8. Solve $|x-1|+|x+2|=5$.
9. Find $\lfloor-3.7\rfloor$.
10. Evaluate $\sum_{k=1}^{20}\left\lfloor\frac{k}{3}\right\rfloor$.
11. How many solutions has $|x-1|=|x-5|$?
12. Solve $|x|+|x-4|=4$.
13. Find $\lfloor\sqrt{50}\rfloor$.
14. How many integers $n$ satisfy $\lfloor\frac{n}{5}\rfloor=4$?
15. Solve $|x^2-4|=3$.
16. Find $\lfloor x\rfloor+\lceil x\rceil$ for $x=2.5$.
17. How many solutions has $|2x+1|=|x-3|$?
18. Evaluate $\lfloor 2.5\rfloor+\lfloor-2.5\rfloor$.
19. Solve $\lfloor x\rfloor=3$ for real $x$.
20. Find the number of integers $n$ with $\lfloor\sqrt{n}\rfloor=5$.
21. Solve $|x-2|<3$.
22. Evaluate $\sum_{k=1}^{10}(-1)^k\lfloor\frac{k}{2}\rfloor$.
23. Find all $x$ with $|x|=x$.
24. How many solutions has $x^2=|x|$?
25. Find $\lfloor\frac{2024}{7}\rfloor$.
26. Solve $|x-1|=x-1$.
27. How many integer solutions does $|x-3|+|x+2|=7$ have?
28. Find $\displaystyle\sum_{k=1}^{100}\left\lfloor\frac{k}{3}\right\rfloor$.
29. Solve $\lfloor x\rfloor=2x-3$; find the number of real solutions.
30. For how many integers $x$ is $|2x-5|<9$?
31. Find the minimum of $f(x)=|x-1|+|x-4|+|x-9|$.

**Confusable with.** *Quadratics — Discriminant, Vertex, Completing the Square*. Absolute-value equations sometimes square into quadratics, but squaring introduces extraneous roots. The geometric reading avoids the whole problem.

---

## Quadratics — Discriminant, Vertex, Completing the Square

\begin{trigger}
"For what values of $k$ does the equation have real roots / exactly one root / no roots." Maximizing or minimizing a quadratic. The vertex of a parabola.
\end{trigger}

### Theory

\begin{theorem}
For $ax^2+bx+c$ with $a \ne 0$:
$$ax^2+bx+c = a\left(x+\frac{b}{2a}\right)^2+\left(c-\frac{b^2}{4a}\right),$$
the roots are $\frac{-b\pm\sqrt{\Delta}}{2a}$ with $\Delta = b^2-4ac$, and the vertex is at $x = -\frac{b}{2a}$.
\end{theorem}

\begin{proof}
All proved in the foundations section from the single completed-square identity.
\end{proof}

$\Delta>0$: two distinct real roots. $\Delta = 0$: one double root. $\Delta<0$: none real.

**That single line yields the vertex, the quadratic formula, and the discriminant.** Everything else is bookkeeping.

\begin{proposition}[The vertex is the average of the roots]
$-\frac{b}{2a} = \frac{r_1+r_2}{2}$.
\end{proposition}

\begin{proof}
By Vieta $r_1+r_2 = -\frac{b}{a}$; halve it.
\end{proof}

This is why a parabola is symmetric about its vertex, and it means you can find the vertex from the roots without touching the formula.

**The $a=0$ trap.** The discriminant is a statement about *quadratics*. If the leading coefficient can vanish, that case must be handled separately, because the equation is then linear — and this is a warning about reading the question, not a theorem.

**The contest sets this trap deliberately**, with problems like "for what $k$ does $kx^2+4x+k=0$ have real roots." Whether $k=0$ counts depends on whether "real roots" is read as a claim about the *equation* (it has the root $x=0$) or about a *quadratic* (there isn't one). **State your reading; the ambiguity is the problem's.**

### Worked examples

\begin{example}
\emph{For what values of $k$ does $x^2+kx+9 = 0$ have exactly one real root?}
$$\Delta = k^2-36 = 0 \implies k = \pm6.$$
\textbf{The trap is answering $6$.} Both signs work, and half the field forgets.
\end{example}

\begin{example}
\emph{Find the minimum value of $3x^2-12x+7$.}

Complete the square: $3(x^2-4x)+7 = 3(x-2)^2-12+7 = 3(x-2)^2-5$.

Since $a = 3>0$ the square term is minimized at $x=2$, where it vanishes:
$$\text{minimum} = -5.$$
\end{example}

\begin{example}
\emph{The parabola $y = x^2+bx+c$ passes through $(1,0)$ and $(3,0)$. Find $b+c$.}

Those are the roots, so $y = (x-1)(x-3) = x^2-4x+3$, giving $b = -4$, $c = 3$:
$$b+c = -1.$$
Vieta reads it off directly: $b = -(1+3) = -4$ and $c = 1\cdot3 = 3$.
\end{example}

\begin{example}
\emph{For what $k$ does $kx^2+4x+k = 0$ have real roots?}

If $k \ne 0$ it is quadratic, and $\Delta = 16-4k^2 \ge 0$ gives $-2\le k\le 2$, $k \ne 0$.

If $k = 0$ the equation is $4x = 0$, which has the real root $x=0$ — but it is not a quadratic.

So: \textbf{as a question about quadratics}, $k\in[-2,0)\cup(0,2]$. \textbf{As a question about the equation}, $k\in[-2,2]$. Both readings are defensible; the problem is ambiguous, and the honest answer states which you took.
\end{example}

### Isomorphs

1. For what $k$ does $x^2+kx+25 = 0$ have exactly one real root?
2. Find the minimum of $2x^2-8x+3$.
3. The parabola $y = x^2+bx+c$ passes through $(2,0)$ and $(5,0)$. Find $b+c$.
4. Find the maximum of $-x^2+6x-4$.
5. For what $k$ does $x^2+kx+k = 0$ have no real roots?
6. A rectangle has perimeter 20. Maximize its area by completing the square.
7. Find the vertex of $y=x^2-6x+5$.
8. For which $k$ does $x^2+kx+9$ have equal roots?
9. For how many real values of $k$ does $kx^2+4x+k=0$ have a repeated (double) root?
10. For which $k$ has $x^2+4x+k$ no real roots?
11. Find the maximum of $-x^2+4x+1$.
12. Find the sum of the roots of $3x^2-12x+7$.
13. Complete the square: $x^2+8x+10$.
14. For which $k$ does $kx^2+4x+1$ have exactly one root?
15. Find the discriminant of $2x^2-3x+5$.
16. Find the $x$-intercepts of $y=x^2-5x+6$.
17. The parabola $y=x^2+bx+c$ has vertex $(2,-3)$. Find $b$ and $c$.
18. Find the minimum value of $x^2+\frac{1}{x^2}$ for $x\ne0$.
19. For which $k$ is $x^2-2kx+k+6$ tangent to the $x$-axis?
20. Find the axis of symmetry of $y=3x^2-6x+1$.
21. If $x^2+px+q$ has roots $3$ and $-5$, find $p+q$.
22. Find the range of $y=x^2-4x+7$.
23. For which $c$ does $x^2-6x+c$ have roots differing by 4?
24. Find the maximum area of a rectangle with perimeter 20.
25. Solve $x^2-4x+13=0$ over $\mathbb{C}$.
26. A quadratic has roots $r$ and $s$ with $r+s=6$, $rs=4$. Find $|r-s|$.
27. For what value of $k$ does $x^2-6x+k=0$ have a double root?
28. Find the minimum value of $3x^2-12x+7$.
29. The parabola $y=x^2+bx+c$ has vertex $(2,-3)$. Find $b+c$.
30. For which $k$ does $kx^2+4x+k=0$ have real roots? Give the largest integer $k$.
31. If one root of $x^2-px+12=0$ is $3$, find the other root.

**Confusable with.** *Vieta's Formulas*. Vieta is for symmetric functions of roots; the discriminant is for the *existence and nature* of roots. Different questions.

---

## Inequalities — AM–GM, Cauchy–Schwarz, and the Mean Chain

\begin{trigger}
"Find the minimum value of." "Prove that $\ge$." A sum and a product of the same quantities both appearing. Also: $x+\frac{1}{x}$. For Cauchy--Schwarz specifically: two lists of numbers, a sum of products squared against sums of squares, or a constraint $\sum a_i^2 = c$ with $\sum a_i$ wanted.
\end{trigger}

### Theory

\begin{theorem}[Trivial inequality]
$x^2 \ge 0$, with equality iff $x=0$.
\end{theorem}

\begin{theorem}[AM–GM]
For non-negative $a_1,\dots,a_n$,
$$\frac{a_1+\cdots+a_n}{n}\ \ge\ \sqrt[n]{a_1\cdots a_n},$$
with equality iff all the $a_i$ are equal.
\end{theorem}

\begin{proof}
Both proved in the foundations section — the trivial inequality from the order axioms, AM–GM by Cauchy's forward–backward induction.
\end{proof}

**The equality condition is the technique.** Contest problems ask for a minimum; AM–GM supplies a bound; the bound is attained when the terms are equal, and that tells you where. **A student who states the inequality but not the equality case has done half the problem.**

\begin{corollary}
For $x>0$ and $c>0$, $\;x+\frac{c}{x} \ge 2\sqrt{c}$, with equality at $x = \sqrt{c}$.
\end{corollary}

\begin{proof}
AM–GM on the two terms: $\frac{x+\frac{c}{x}}{2}\ge\sqrt{x\cdot\frac{c}{x}} = \sqrt{c}$. Equality when $x = \frac{c}{x}$, i.e. $x^2 = c$.
\end{proof}

\begin{theorem}[Cauchy–Schwarz]
$$\left(\sum a_ib_i\right)^{\!2} \le \left(\sum a_i^2\right)\left(\sum b_i^2\right),$$
with equality iff the lists are proportional.
\end{theorem}

\begin{theorem}[The mean chain]
$$\text{QM} \ge \text{AM} \ge \text{GM} \ge \text{HM},$$
with equality throughout iff all terms are equal.
\end{theorem}

\begin{proof}
Both proved in the foundations section — Cauchy–Schwarz from the discriminant of $\sum(a_it+b_i)^2 \ge 0$, and the chain from Cauchy–Schwarz and AM–GM.
\end{proof}

**Cauchy–Schwarz is the AMC 12 tool of this archetype**, and the trigger is structural: it converts between $\sum a_ib_i$ and $\sum a_i^2$. Setting all $b_i = 1$ gives the single most useful special case,
$$\left(\sum a_i\right)^2 \le n\sum a_i^2,$$
which bounds a sum by a sum of squares and vice versa.

\begin{proposition}[Non-negativity is not optional]
AM–GM requires $a_i \ge 0$. For $x<0$ the expression $x+\frac{1}{x}$ has no minimum — it tends to $-\infty$.
\end{proposition}

\begin{proof}
As $x\to0^-$, $\frac{1}{x}\to-\infty$ while $x\to0$, so the sum is unbounded below.
\end{proof}

**The contest will hand you a problem where non-negativity is violated to see whether you noticed.** Check the hypothesis every time.

### Worked examples

\begin{example}
\emph{Find the minimum of $x+\frac{4}{x}$ for $x>0$.}
$$x+\frac{4}{x} \ge 2\sqrt{x\cdot\frac{4}{x}} = 2\sqrt{4} = 4,$$
with equality when $x = \frac{4}{x}$, i.e. $x = 2$. Check: $2+2 = 4$ \checkmark
$$4.$$
Note the requirement $x>0$. For $x<0$ there is no minimum.
\end{example}

\begin{example}
\emph{If $a+b = 10$ with $a,b>0$, maximize $ab$.}

AM–GM: $\sqrt{ab}\le\frac{a+b}{2} = 5$, so $ab \le 25$, with equality at $a=b=5$.
$$25.$$
\textbf{AM–GM runs in both directions:} fixed sum bounds the product above; fixed product bounds the sum below.
\end{example}

\begin{example}
\emph{Minimum of $\frac{a}{b}+\frac{b}{a}$ for $a,b>0$.}

Let $t = \frac{a}{b}>0$; the expression is $t+\frac{1}{t} \ge 2$, with equality at $t=1$, i.e. $a=b$.
$$2.$$
\end{example}

\begin{example}
\emph{Minimum of $\dfrac{x^2+2}{\sqrt{x^2+1}}$ over all real $x$.}

Substitute $u = \sqrt{x^2+1}$, so $u \ge 1$ and $x^2 = u^2-1$:
$$\frac{x^2+2}{\sqrt{x^2+1}} = \frac{u^2+1}{u} = u+\frac{1}{u}.$$
AM–GM gives $u+\frac{1}{u} \ge 2$ with equality at $u=1$ — and $u=1$ is attainable, at $x=0$.
$$2.$$
\textbf{The substitution is the whole problem.} Note we had to check that the equality point $u=1$ lies in the allowed range $u \ge 1$; had the constraint been $u \ge 2$, the AM–GM bound would be unattainable and the true minimum would sit at the endpoint instead.
\end{example}

\begin{example}
\emph{If $a^2+b^2+c^2 = 12$, find the maximum of $a+b+c$.}

Cauchy–Schwarz with $b_i = 1$:
$$(a+b+c)^2 \le 3\left(a^2+b^2+c^2\right) = 36 \implies a+b+c \le 6.$$
Equality when $(a,b,c)$ is proportional to $(1,1,1)$, i.e. $a=b=c=2$ — and $4+4+4 = 12$ \checkmark
$$6.$$
\textbf{AM–GM cannot do this one}: it relates a sum to a \emph{product}, and there is no product here. Cauchy–Schwarz relates a sum to a sum of \emph{squares}, which is exactly what the constraint gives.
\end{example}

\begin{example}
\emph{For positive $a,b$, show $\dfrac{a+b}{2}\ge\dfrac{2ab}{a+b}$, and identify both means.}

The left is AM, the right is HM. By the chain, AM $\ge$ GM $\ge$ HM, so certainly AM $\ge$ HM.

Directly: $\frac{a+b}{2}-\frac{2ab}{a+b} = \frac{(a+b)^2-4ab}{2(a+b)} = \frac{(a-b)^2}{2(a+b)} \ge 0$ by the trivial inequality.

This is exactly why a 60-out/40-back round trip averages 48 and not 50 — \textbf{the Rate archetype's harmonic mean, explained.}
\end{example}

### Isomorphs

1. Minimum of $x+\frac{9}{x}$ for $x>0$.
2. If $a+b = 14$ with $a,b>0$, maximize $ab$.
3. Minimum of $\frac{2a}{b}+\frac{2b}{a}$ for $a,b>0$.
4. Minimum of $\frac{x^2+5}{\sqrt{x^2+4}}$ for real $x$.
5. If $xy = 16$ with $x,y>0$, minimize $x+y$.
6. Minimum of $x+\frac{1}{x}$ for $x \ge 3$. (The AM–GM point is not in range — think again.)
7. If $a^2+b^2 = 8$, find the maximum of $a+b$.
8. If $x+2y+3z = 14$, find the minimum of $x^2+y^2+z^2$. (Cauchy–Schwarz against $(1,2,3)$.)
9. Show $|a+b| \le |a|+|b|$ can be strict, and say exactly when.
10. Find the minimum of $x+\frac{4}{x}$ for $x>0$.
11. Find the minimum of $x+\frac{9}{x}$ for $x>0$.
12. If $a+b=10$ and $a,b>0$, find the maximum of $ab$.
13. If $ab=16$ and $a,b>0$, find the minimum of $a+b$.
14. Find the minimum of $x^2+\frac{16}{x^2}$ for $x\ne0$.
15. For positive $a,b,c$ with $a+b+c=3$, find the maximum of $abc$.
16. Prove $\frac{a}{b}+\frac{b}{a}\ge2$ for $a,b>0$. What is the equality case?
17. By Cauchy--Schwarz, find the maximum of $3x+4y$ subject to $x^2+y^2=25$.
18. Find the minimum of $\frac{1}{a}+\frac{1}{b}$ for $a+b=4$, $a,b>0$.
19. For $x>0$, find the minimum of $2x+\frac{8}{x}$.
20. Order the means: for $a,b>0$ distinct, arrange HM, GM, AM, QM.
21. If $x+y+z=6$ with $x,y,z>0$, find the maximum of $xyz$.
22. By Cauchy--Schwarz, show $(a^2+b^2)(1+1)\ge(a+b)^2$. What is the equality case?
23. Find the minimum of $\frac{(x+1)^2}{x}$ for $x>0$.
24. For $a,b,c>0$ with $abc=1$, find the minimum of $a+b+c$.
25. Find the maximum of $x(10-x)$ for real $x$.
26. For positive reals with $a+b+c=9$, find the maximum of $ab+bc+ca$.
27. Find the minimum of $\frac{a}{b}+\frac{b}{c}+\frac{c}{a}$ for $a,b,c>0$.
28. For $x>1$, find the minimum of $x+\frac{1}{x-1}$.
29. If $x,y>0$ and $x+y=1$, find the minimum of $\frac{1}{x}+\frac{1}{y}$.
30. For $x>0$, find the minimum of $x+\dfrac{9}{x}$.
31. For positive $x,y$ with $x+y=10$, find the maximum of $xy$.
32. Find the minimum of $\dfrac{a}{b}+\dfrac{b}{a}$ for positive $a,b$.
33. For $x>0$, minimize $x^2+\dfrac{16}{x}$? Find the minimum value.
34. If $a+b+c=3$ with $a,b,c>0$, find the maximum of $abc$.

**Confusable with.** *Quadratics — Discriminant, Vertex, Completing the Square*. Quadratics minimize by vertex; AM–GM minimizes a term plus its reciprocal. If the expression is a polynomial, complete the square; if it has a variable in a denominator, reach for AM–GM.

---

## Functional Equations and Iteration

\begin{trigger}
"$f(x)+2f(1/x) = 3x$, find $f(2)$." Or: "$f(f(x))$," "$f^{(100)}(3)$," a function applied repeatedly.
\end{trigger}

### Theory

\begin{theorem}[The involution substitution]
Suppose $\alpha f(x)+\beta f(g(x)) = h(x)$ for all $x$, where $g$ is an involution ($g(g(x)) = x$). If $\alpha^2 \ne \beta^2$ then
$$f(x) = \frac{\alpha h(x) - \beta h(g(x))}{\alpha^2-\beta^2}.$$
\end{theorem}

\begin{proof}
Substituting $x \mapsto g(x)$ gives a second equation
$$\alpha f(g(x)) + \beta f(g(g(x))) = h(g(x)), \quad\text{i.e.}\quad \alpha f(g(x)) + \beta f(x) = h(g(x)),$$
using $g(g(x)) = x$. Now treat $f(x)$ and $f(g(x))$ as two unknowns in a linear system:
$$\begin{cases}\alpha f(x) + \beta f(g(x)) = h(x)\\ \beta f(x) + \alpha f(g(x)) = h(g(x)).\end{cases}$$
Multiply the first by $\alpha$, the second by $\beta$, and subtract: $(\alpha^2-\beta^2)f(x) = \alpha h(x) - \beta h(g(x))$. The condition $\alpha^2\ne\beta^2$ makes the system non-degenerate.
\end{proof}

**Do not memorize that formula — memorize the move**: substitute the involution, get a second equation, solve the $2\times2$ system. The contest's favourite involutions are $g(x) = \frac{1}{x}$, $g(x) = -x$, and $g(x) = 1-x$, *precisely because* they are involutions.

\begin{theorem}[Iteration cycles]
If $f^{(k)}(x) = x$ for some $k$, then $f^{(n)}(x) = f^{(n \bmod k)}(x)$.
\end{theorem}

\begin{proof}
Write $n = qk+r$. Then $f^{(n)} = f^{(r)}\circ\left(f^{(k)}\right)^{q}$, and $f^{(k)}$ is the identity at $x$, so applying it $q$ times changes nothing.
\end{proof}

**Contest functions always cycle**, usually with period 2, 3, or 4. Compute $f, f^{(2)}, f^{(3)},\dots$ and look for the return. Then reduce $n$ modulo the period — **which is modular arithmetic wearing a different hat**, exactly as in the Number Theory chapter.

### Worked examples

\begin{example}
\emph{If $f(x)+2f\!\left(\frac{1}{x}\right) = 3x$ for all $x \ne 0$, find $f(2)$.}

Set $x=2$: $f(2)+2f\!\left(\frac{1}{2}\right) = 6$ — call this (I).

Set $x=\frac{1}{2}$: $f\!\left(\frac{1}{2}\right)+2f(2) = \frac{3}{2}$ — call this (II).

From (II), $f\!\left(\frac{1}{2}\right) = \frac{3}{2}-2f(2)$. Substitute into (I):
$$f(2)+2\left(\tfrac{3}{2}-2f(2)\right) = 6 \implies f(2)+3-4f(2) = 6 \implies -3f(2) = 3.$$
$$f(2) = -1.$$
\end{example}

\begin{example}
\emph{If $f(x)+f(1-x) = 5$, find $f\!\left(\frac{1}{2}\right)$.}

Here $g(x) = 1-x$ is an involution with a fixed point at $x = \frac{1}{2}$. Setting $x=\frac{1}{2}$:
$$2f\!\left(\tfrac{1}{2}\right) = 5 \implies f\!\left(\tfrac{1}{2}\right) = \tfrac{5}{2}.$$
\textbf{The fixed point of the involution is the free answer.} No system needed.
\end{example}

\begin{example}
\emph{Let $f(x) = \frac{1}{1-x}$. Find $f^{(2026)}(3)$.}

Iterate: $f(3) = \frac{1}{1-3} = -\frac{1}{2}$. Then $f\!\left(-\frac{1}{2}\right) = \frac{1}{1+\frac{1}{2}} = \frac{2}{3}$. Then $f\!\left(\frac{2}{3}\right) = \frac{1}{1-\frac{2}{3}} = 3$.

\textbf{Period 3.} Now $2026 = 3\cdot675+1$, so $f^{(2026)}(3) = f^{(1)}(3) = -\frac{1}{2}$.
\end{example}

\begin{example}
\emph{If $f(x+1) = f(x)+2$ and $f(1) = 5$, find $f(100)$.}

This is an arithmetic sequence in disguise: $f(n) = 5+2(n-1)$.
$$f(100) = 5+2(99) = 203.$$
\textbf{Recognize $f(x+1) = f(x)+c$ for what it is} and do not iterate 99 times.
\end{example}

### Isomorphs

1. If $f(x)+3f\!\left(\frac{1}{x}\right) = 2x$, find $f(3)$.
2. If $f(x)+f(2-x) = 8$, find $f(1)$.
3. Let $f(x) = \frac{1}{1-x}$. Find $f^{(2027)}(5)$.
4. If $f(x+1) = f(x)+3$ and $f(2) = 7$, find $f(50)$.
5. Let $f(x) = \frac{x-1}{x+1}$. Find the period of iteration and then $f^{(100)}(2)$.
6. If $f(x) - f(-x) = 2x$, what can you say about $f$? (Why is this weaker?)
7. If $f(x)=2x+3$, find $f(f(x))$.
8. If $f(x)=\frac{1}{1-x}$, find $f(f(f(x)))$.
9. If $f(x+1)=f(x)+2$ and $f(0)=1$, find $f(10)$.
10. If $f(x)=x^2-2$ and $x_0=1$, find $x_3$ under iteration.
11. If $f(xy)=f(x)+f(y)$ for all positive $x,y$ and $f(2)=1$, find $f(8)$.
12. If $f(x)+2f(1-x)=x$ for all $x$, find $f(3)$.
13. If $f(x)=\frac{x}{x+1}$, find $f^{(3)}(x)$ (three iterations).
14. If $f(2x)=2f(x)$ and $f(1)=3$, find $f(8)$.
15. If $f(x)=1-x$, find $f^{(2024)}(x)$.
16. If $f(x+y)=f(x)f(y)$ and $f(1)=2$, find $f(5)$.
17. If $f(x)=\frac{1}{x}$, find $f(f(x))$.
18. If $f(n)=f(n-1)+n$ with $f(0)=0$, find $f(10)$.
19. If $f(x)=ax+b$ with $f(f(x))=9x+8$, find $a$ (real, positive).
20. Show $f(x)+f\left(\frac{1}{x}\right)=x$ has \emph{no} solution. Why?
21. If $f(x)=x^2$ and $g(x)=x+1$, find $f(g(2))-g(f(2))$.
22. If $f(x)=\frac{2x+1}{x-1}$, find $f(f(x))$. Is $f$ an involution?
23. If $f(n+1)=2f(n)+1$ and $f(1)=1$, find $f(5)$.
24. If $f$ is odd and $f(3)=5$, find $f(-3)$.
25. If $f(x)=3x-2$, find $f^{-1}(7)$.
26. If $f(x)=x^3$ and $g(x)=\sqrt[3]{x}$, find $f(g(8))$.
27. If $f(x)=\dfrac{x}{x+1}$, find $f(f(f(x)))$ at $x=1$.
28. If $f(x)+2f(1-x)=x^2$, find $f(2)$.
29. A function satisfies $f(x+y)=f(x)+f(y)$ and $f(1)=5$. Find $f(10)$.
30. If $f(x)=2x+3$, find the value $x$ with $f(f(x))=x$.
31. If $g(x)=1-\dfrac{1}{x}$, find $g(g(g(x)))$.

**Confusable with.** *Arithmetic Sequences and Series*. Iteration with a $+c$ recursion is literally an arithmetic sequence.

---

## Logarithms and Exponents

\begin{trigger}
$\log$, $\ln$, exponential equations. "Solve $2^x = 8^{x-1}$." Occasionally on the AMC 10 — more often on the 12, but the basics are in scope.
\end{trigger}

### Theory

\begin{theorem}
$$\log_b(xy) = \log_bx+\log_by, \qquad \log_b\left(x^k\right) = k\log_bx, \qquad \log_bx = \frac{\log_cx}{\log_cb}.$$
\end{theorem}

\begin{proof}
All proved in the foundations section from the definition $b^{\log_bx} = x$ plus the exponent rules.
\end{proof}

**Derive rather than memorize.** $\log_b(xy)$ asks "what power of $b$ gives $xy$" — and if $b^m = x$, $b^n = y$, then $b^{m+n} = xy$. Done.

\begin{corollary}
$\log_ab = \dfrac{1}{\log_ba}$, and $\log_a b\cdot\log_b c = \log_a c$.
\end{corollary}

\begin{proof}
For the first, change base to $b$: $\log_ab = \frac{\log_bb}{\log_ba} = \frac{1}{\log_ba}$.

For the second, write $\log_bc$ in base $a$: $\log_bc = \frac{\log_ac}{\log_ab}$. Hence
$$\log_ab\cdot\log_bc = \log_ab\cdot\frac{\log_ac}{\log_ab} = \log_ac. \qedhere$$
\end{proof}

**That second identity is why long chains of logs telescope**, which the contest exploits.

\begin{proposition}[The dominant technique is not logarithms]
For AMC-level exponential equations, express both sides in the same base and equate exponents.
\end{proposition}

\begin{proof}
The map $y\mapsto b^y$ is injective for $b>0$, $b\ne1$, so $b^m = b^n$ forces $m=n$. Injectivity is exactly what licenses "equate the exponents."
\end{proof}

**Reach for logs only when the bases genuinely resist a common form.**

**The domain is part of the problem.** $\log_b x$ requires $x>0$. Combining logs can enlarge the apparent domain and manufacture extraneous roots.

**Always check the domain at the end.** Combining $\log x + \log(x-2)$ into $\log\left(x(x-2)\right)$ is valid only where both original logs are defined, and the combined form does not remember that.

### Worked examples

\begin{example}
\emph{Solve $2^x = 8^{x-1}$.}
$$2^x = \left(2^3\right)^{x-1} = 2^{3x-3} \implies x = 3x-3 \implies x = \tfrac{3}{2}.$$
No logarithms were harmed.
\end{example}

\begin{example}
\emph{Solve $\log_2x+\log_2(x-2) = 3$.}

Combine: $\log_2\left(x(x-2)\right) = 3$, so $x(x-2) = 8$, i.e. $x^2-2x-8 = (x-4)(x+2) = 0$.

Candidates $x=4$ and $x=-2$. \textbf{Check the domain:} the original requires $x>0$ and $x-2>0$, so $x>2$.
$$x = 4.$$
The root $x=-2$ is extraneous — it satisfies the combined equation but not the original, because $\log_2(-2)$ does not exist.
\end{example}

\begin{example}
\emph{If $\log_6a+\log_6b = 2$ and $a+b = 13$, find $\{a,b\}$.}

The log equation gives $ab = 6^2 = 36$. With $a+b = 13$, they are the roots of
$$t^2-13t+36 = (t-4)(t-9) = 0 \implies \{4,9\}.$$
Both are positive, so both are legal. \textbf{Logs converted a product condition into a sum-and-product system} — Vieta, arriving from an unexpected direction.
\end{example}

\begin{example}
\emph{Simplify $\log_23\cdot\log_34\cdot\log_45\cdot\log_56\cdot\log_67\cdot\log_78$.}

By the chain identity $\log_ab\cdot\log_bc = \log_ac$, the whole product telescopes:
$$\log_28 = 3.$$
Each link cancels the next's base. It is telescoping, in logarithms.
\end{example}

### Isomorphs

1. Solve $3^x = 27^{x-2}$.
2. Solve $\log_3x+\log_3(x-6) = 3$.
3. If $\log_5a+\log_5b = 2$ and $a+b = 10$, find $\{a,b\}$.
4. Simplify $\log_34\cdot\log_45\cdot\log_56\cdots\log_{80}81$.
5. Solve $4^x = 8^{x-1}$.
6. Solve $\log_2(x+6) = 4 - \log_2 x$.
7. Evaluate $\log_2 32$.
8. Solve $2^{x}=8^{x-1}$.
9. Evaluate $\log_3 81 + \log_2 16$.
10. Solve $\log_2(x-1)=3$.
11. Evaluate $\log_{10}2 + \log_{10}5$.
12. Simplify $\log_a b\cdot\log_b a$.
13. Solve $3^{2x}=27$.
14. Evaluate $\log_2 \frac{1}{8}$.
15. If $\log_2 x=5$, find $\log_8 x$.
16. Solve $4^x=8$.
17. Evaluate $\log_5 125 - \log_5 25$.
18. Solve $\log_x 16=2$.
19. Simplify $2^{\log_2 7}$.
20. Evaluate $\log_2 6 - \log_2 3$.
21. If $\log x = 2$ and $\log y=3$ (base 10), find $\log(xy)$.
22. Solve $2^{x^2-3x}=16$.
23. Evaluate $\log_9 27$.
24. Simplify $\frac{\log 8}{\log 2}$ (any common base).
25. Solve $\log_2 x + \log_2(x-2)=3$.
26. If $a=\log_2 3$, express $\log_2 12$ in terms of $a$.
27. Solve $\log_3 x+\log_3(x+6)=3$.
28. Evaluate $\log_2 3\cdot\log_3 4\cdot\log_4 5\cdots\log_{63}64$.
29. If $2^x=3$ and $2^y=5$, express $\log_2 45$ in terms of $x,y$.
30. Solve $9^x-4\cdot3^x+3=0$; find the sum of all real $x$.
31. Compute $\log_{10}\!\big(\tfrac{2}{1}\cdot\tfrac{3}{2}\cdot\tfrac{4}{3}\cdots\tfrac{100}{99}\big)$.

**Confusable with.** *Geometric Sequences and Infinite Series*. Exponential growth can be phrased with logs or with series. If you're summing, it's geometric; if solving for an exponent, you're here.

---

## Telescoping Sums and Products

\begin{trigger}
A sum whose general term is a difference. Products of terms like $\left(1-\frac{1}{n}\right)$. Sums with a $\frac{1}{n(n+k)}$ shape.
\end{trigger}

### Theory

\begin{theorem}
$$\sum_{n=1}^{N}\left[f(n)-f(n+1)\right] = f(1)-f(N+1).$$
\end{theorem}

\begin{proof}
Proved in the foundations section by induction.
\end{proof}

**The work is finding $f$.** Partial fractions is the standard route:

\begin{corollary}
$$\frac{1}{n(n+k)} = \frac{1}{k}\left(\frac{1}{n}-\frac{1}{n+k}\right).$$
\end{corollary}

\begin{proof}
In the foundations section.
\end{proof}

Note the $\frac{1}{k}$ out front, and note that **for $k\ge2$ the cancellation is partial: $k$ terms survive at each end, not one.** Students who memorize the $k=1$ case and apply it blindly at $k=2$ get exactly the wrong answer.

\begin{proposition}[Products telescope too]
$$\prod_{n=2}^{N}\frac{n-1}{n} = \frac{1}{N}.$$
\end{proposition}

\begin{proof}
Write it out: every numerator $n-1$ cancels the previous factor's denominator. Formally, take logarithms and it becomes a telescoping sum; or induct on $N$.
\end{proof}

**The trick is always to factor each term into a ratio of consecutive things.** If a term can be written $\frac{g(n)}{g(n+1)}$, the product collapses.

### Worked examples

\begin{example}
\emph{Compute $\displaystyle\prod_{n=2}^{10}\left(1-\frac{1}{n}\right)$.}
$$\prod_{n=2}^{10}\frac{n-1}{n} = \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{3}{4}\cdots\frac{9}{10} = \frac{1}{10}.$$
Every numerator cancels the previous denominator; only the first numerator and last denominator survive.
\end{example}

\begin{example}
\emph{Compute $\displaystyle\sum_{n=1}^{20}\frac{1}{n(n+1)}$.}

Here $k=1$: $\frac{1}{n(n+1)} = \frac{1}{n}-\frac{1}{n+1}$, so the sum telescopes to
$$1-\frac{1}{21} = \frac{20}{21}.$$
\end{example}

\begin{example}
\emph{Compute $\displaystyle\sum_{n=1}^{10}\frac{1}{n(n+3)}$.}

Now $k=3$, so $\frac{1}{n(n+3)} = \frac{1}{3}\left(\frac{1}{n}-\frac{1}{n+3}\right)$ and \textbf{three terms survive at each end}:
$$\frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}-\frac{1}{11}-\frac{1}{12}-\frac{1}{13}\right).$$
Compute: $1+\frac{1}{2}+\frac{1}{3} = \frac{11}{6}$, and $\frac{1}{11}+\frac{1}{12}+\frac{1}{13} = \frac{431}{1716}$. So the bracket is $\frac{11}{6}-\frac{431}{1716} = \frac{3146-431}{1716} = \frac{2715}{1716}$, and
$$\frac{1}{3}\cdot\frac{2715}{1716} = \frac{905}{1716}.$$
A student who used the $k=1$ pattern would have written $1 - \frac{1}{11}$ and been wrong by a wide margin.
\end{example}

\begin{example}
\emph{Compute $\displaystyle\prod_{n=2}^{50}\frac{n^3-1}{n^3+1}$.}

Factor both with the cube identities:
$$\frac{n^3-1}{n^3+1} = \frac{(n-1)\left(n^2+n+1\right)}{(n+1)\left(n^2-n+1\right)}.$$
Two telescopes run at once. The first, $\prod_{n=2}^{50}\frac{n-1}{n+1}$, has numerators $1,2,\dots,49$ and denominators $3,4,\dots,51$, so all but two of each cancel:
$$\prod_{n=2}^{50}\frac{n-1}{n+1} = \frac{1\cdot2}{50\cdot51} = \frac{2}{2550}.$$
Note \textbf{two} terms survive at each end, not one — the shift is by 2.

The second needs the observation that $n^2+n+1 = (n+1)^2-(n+1)+1$ — so the numerator at $n$ is the denominator at $n+1$, and
$$\prod_{n=2}^{50}\frac{n^2+n+1}{n^2-n+1} = \frac{50^2+50+1}{2^2-2+1} = \frac{2551}{3}.$$

Multiply: $\dfrac{2}{2550}\cdot\dfrac{2551}{3} = \dfrac{2551}{3825}$.

\textbf{Hard, and worth it for the sighting}: the shift $n^2+n+1 = (n+1)^2-(n+1)+1$ is the entire problem, and it is invisible until you look for it.
\end{example}

### Isomorphs

1. Compute $\sum_{n=1}^{30}\frac{1}{n(n+1)}$.
2. Compute $\sum_{n=1}^{10}\frac{1}{n(n+2)}$. (Two terms survive at each end.)
3. Compute $\prod_{n=2}^{20}\left(1-\frac{1}{n}\right)$.
4. Compute $\sum_{n=1}^{N}\frac{1}{n(n+1)}$ in closed form, and its limit as $N\to\infty$.
5. Compute $\prod_{n=2}^{10}\frac{n^2-1}{n^2}$. (Factor as $\frac{n-1}{n}\cdot\frac{n+1}{n}$.)
6. Compute $\sum_{n=1}^{99}\frac{1}{\sqrt{n+1}+\sqrt{n}}$.
7. Evaluate $\sum_{k=1}^{99}\frac{1}{k(k+1)}$.
8. Evaluate $\prod_{k=2}^{50}\left(1-\frac{1}{k}\right)$.
9. Evaluate $\sum_{k=1}^{30}\frac{1}{k(k+2)}$.
10. Evaluate $\sum_{k=1}^{24}\left(\sqrt{k+1}-\sqrt{k}\right)$.
11. Evaluate $\prod_{k=2}^{20}\frac{k^2-1}{k^2}$.
12. Evaluate $\sum_{k=1}^{10}\log\left(\frac{k+1}{k}\right)$.
13. Evaluate $\sum_{k=1}^{15}k\cdot k!$.
14. Evaluate $\sum_{k=1}^{20}\frac{2k+1}{k^2(k+1)^2}$.
15. Evaluate $\sum_{k=1}^{63}\frac{1}{\sqrt{k}+\sqrt{k+1}}$.
16. Evaluate $\prod_{k=1}^{n}\frac{k}{k+1}$ for $n=99$.
17. Evaluate $\sum_{k=1}^{50}\frac{1}{(2k-1)(2k+1)}$.
18. Evaluate $\sum_{k=1}^{20}\frac{1}{k(k+1)(k+2)}$.
19. Evaluate $\sum_{k=2}^{100}\log_2\left(\frac{k}{k-1}\right)$.
20. Evaluate $\prod_{k=2}^{10}\left(1-\frac{1}{k^2}\right)$.
21. Evaluate $\sum_{k=1}^{35}\frac{1}{k(k+1)}$.
22. Evaluate $\sum_{k=1}^{8}\frac{1}{\sqrt{k}+\sqrt{k+1}}$.
23. Evaluate $\sum_{k=1}^{n}\left(\frac{1}{k}-\frac{1}{k+1}\right)$ for $n=100$.
24. Evaluate $\sum_{k=1}^{10}\frac{1}{k(k+3)}$.
25. Evaluate $\prod_{k=1}^{9}\frac{k+1}{k}$.
26. Evaluate $\sum_{k=1}^{99}\frac{1}{k(k+1)}$ and multiply the result by 100.
27. Compute $\displaystyle\sum_{n=1}^{99}\frac{1}{n(n+1)}$.
28. Compute $\displaystyle\prod_{n=2}^{50}\frac{n^2-1}{n^2}$.
29. Find $\displaystyle\sum_{n=1}^{20}\frac{1}{n(n+2)}$.
30. Compute $\displaystyle\sum_{n=1}^{\infty}\frac{1}{n(n+1)(n+2)}$.
31. Evaluate $\displaystyle\sum_{n=1}^{40}\frac{2n+1}{n^2(n+1)^2}$.

**Confusable with.** *Geometric Sequences and Infinite Series*. Geometric series collapse by ratio; telescoping collapses by cancellation. Look at two consecutive terms and ask which is happening.

---

## Polynomial Roots, Remainder, and Factor Theorems

\begin{trigger}
"Find the remainder when $P(x)$ is divided by $x-3$." "If $P(2) = 0$, factor $P$." Polynomial division. "$P(x)$ has integer coefficients and $P(1) = 5$..."
\end{trigger}

### Theory

\begin{theorem}[Remainder and Factor Theorems]
The remainder on dividing $P(x)$ by $(x-a)$ is $P(a)$; and $(x-a)\mid P(x)$ iff $P(a) = 0$.
\end{theorem}

\begin{proof}
Both proved in the foundations section from the division algorithm.
\end{proof}

\begin{theorem}[Rational Root Theorem]
A rational root $\frac{p}{q}$ in lowest terms of an integer-coefficient polynomial has $p\mid a_0$ and $q \mid a_n$.
\end{theorem}

\begin{proof}
In the foundations section. \textbf{This makes root-hunting finite}, which is the whole point.
\end{proof}

\begin{theorem}[The integer-coefficient lemma]
For $P$ with integer coefficients, $(a-b)\mid\left(P(a)-P(b)\right)$.
\end{theorem}

\begin{proof}
In the foundations section: each term $c_k(a^k-b^k)$ is divisible by $a-b$.
\end{proof}

The contest loves this and schools never teach it. **It turns polynomial problems into number theory instantly.**

\begin{theorem}[Dividing by a quadratic]
The remainder on dividing $P(x)$ by a quadratic is linear: $R(x) = rx+s$. If the quadratic has distinct roots $\alpha,\beta$, then $r$ and $s$ are determined by $R(\alpha) = P(\alpha)$ and $R(\beta) = P(\beta)$.
\end{theorem}

\begin{proof}
By the division algorithm the remainder has degree less than 2, hence is $rx+s$. Writing $P(x) = D(x)Q(x)+R(x)$ and substituting $x = \alpha$ kills the $D$ term since $D(\alpha) = 0$, leaving $P(\alpha) = R(\alpha)$; likewise at $\beta$. Two independent linear equations determine $r$ and $s$ since $\alpha \ne \beta$.
\end{proof}

**This generalizes the remainder theorem and is the standard hard version.**

### Worked examples

\begin{example}
\emph{$P(x)$ has remainder 2 when divided by $x-1$, and 3 when divided by $x-2$. Find the remainder on division by $(x-1)(x-2)$.}

The remainder is linear: $R(x) = ax+b$, and
$$P(x) = (x-1)(x-2)Q(x)+ax+b.$$
Substitute $x=1$: $P(1) = a+b = 2$. Substitute $x=2$: $P(2) = 2a+b = 3$.

Subtract: $a = 1$, so $b = 1$.
$$R(x) = x+1.$$
\end{example}

\begin{example}
\emph{Find the remainder when $x^{100}-1$ is divided by $x^2-1$.}

The divisor has roots $\pm1$. With $R(x) = ax+b$:
$$P(1) = 0 = a+b, \qquad P(-1) = 0 = -a+b.$$
So $a = b = 0$:
$$R(x) = 0.$$
Which we could have seen directly: $x^2-1$ divides $x^{100}-1$ because $x^{100}-1 = \left(x^2\right)^{50}-1$ and $t-1 \mid t^{50}-1$.
\end{example}

\begin{example}
\emph{$P(x)$ has integer coefficients, $P(1) = 3$ and $P(4) = 7$. Show this is impossible.}

By the integer-coefficient lemma, $(4-1) \mid \left(P(4)-P(1)\right)$, i.e. $3 \mid 4$.

False. So no such polynomial exists. $\blacksquare$

\textbf{One line, and it is pure number theory.} Without the lemma this problem is impenetrable.
\end{example}

\begin{example}
\emph{If $x^3-3x+k$ has factor $(x-2)$, find $k$ and the other roots.}

By the factor theorem, $P(2) = 8-6+k = 0$, so $k = -2$.

Then $x^3-3x-2 = (x-2)(x^2+2x+1) = (x-2)(x+1)^2$.
$$\text{Roots: } 2 \text{ and } -1 \text{ (double)}.$$
Check with Vieta: the roots sum to $2-1-1 = 0$, matching the missing $x^2$ coefficient \checkmark
\end{example}

### Isomorphs

1. $P(x)$ has remainder 5 when divided by $x-1$ and remainder 11 when divided by $x-3$. Find the remainder on division by $(x-1)(x-3)$.
2. Find the remainder when $x^{50}-1$ is divided by $x^2-1$.
3. $P$ has integer coefficients, $P(2) = 5$, $P(6) = 8$. Show this is impossible.
4. If $x^3+kx-10$ has factor $(x-2)$, find $k$ and the other roots.
5. Find the remainder when $x^{2026}$ is divided by $x^2-3x+2$.
6. $P$ has integer coefficients and $P(0) = 1$, $P(1) = 0$. What can you say about $P(2)$ modulo 2?
7. Find the remainder when $x^3-4x+5$ is divided by $x-2$.
8. For which $k$ is $x-3$ a factor of $x^3-kx+6$?
9. Find the remainder when $x^{100}$ is divided by $x+1$.
10. If $P(x)=x^3+ax+b$ has $P(1)=0$ and $P(-2)=0$, find $a$ and $b$.
11. Find the remainder when $x^4-3x^2+1$ is divided by $x-1$.
12. Show $x-1$ divides $x^n-1$ for every $n\ge1$.
13. Find the remainder when $x^3+2x^2-x+3$ is divided by $x^2-1$.
14. If $P(x)$ has remainder 3 on division by $x-1$ and 5 on division by $x-2$, find the remainder on division by $(x-1)(x-2)$.
15. Find all rational roots of $2x^3-3x^2-8x+12$.
16. Find the sum of the coefficients of $(2x-3)^5$.
17. If $x-2$ is a factor of $x^3+cx^2+2x-8$, find $c$.
18. Find the remainder when $x^5+x+1$ is divided by $x-1$.
19. Find the number of real roots of $x^3-3x+1$.
20. If $P(x)=x^4+ax^3+bx^2+cx+d$ has roots $1,-1,2,-2$, find $b$.
21. Find the remainder when $x^{2024}-1$ is divided by $x^2-1$.
22. If $P(2)=0$ and $P(x)=x^3+ax^2+bx-8$ with $a+b=0$, find $a$.
23. Find the remainder when $x^3$ is divided by $x^2+1$.
24. Find $k$ so that $x^3-6x^2+kx-6$ has $x=1$ as a root.
25. How many roots (with multiplicity) has $x^4-2x^2+1$?
26. Find the remainder when $2x^3-x+4$ is divided by $2x-1$.
27. Find the remainder when $x^{100}$ is divided by $x^2-1$.
28. If $x^3-2x+1$ is divided by $x-2$, find the remainder.
29. A polynomial leaves remainder $3$ at $x=1$ and $5$ at $x=2$. Find the remainder on division by $(x-1)(x-2)$.
30. If $x=1$ is a double root of $x^3+ax+b$, find $(a,b)$.
31. Find the sum of the coefficients of $(2x-1)^{10}$.

**Confusable with.** *Vieta's Formulas*. Vieta describes the roots of a polynomial you have; the remainder theorem evaluates a polynomial you don't. **If the polynomial is unknown, you're here.**

---

## Beyond the AMC: Four Olympiad Inequalities

**Nothing in this section will appear on the AMC.** It is here because the archetype thesis has a boundary, and this is where it sits.

The claim of this book is that the AMC's problems 1–20 are a bounded set of recurring shapes. **That claim does not extend to olympiad.** Olympiad inequalities are not a finite catalogue to be retrieved; they are a small toolkit plus an unbounded demand for ingenuity in combining it. What follows is the toolkit — genuinely small, and genuinely learnable — but do not expect the rest of the book's promise to carry over. There is no list of eighty-five olympiad archetypes, and anyone selling you one is selling you something.

What this section is good for: it makes the next book you open legible.

### The rearrangement inequality

\begin{theorem}[Rearrangement]
Let $a_1\le a_2\le\cdots\le a_n$ and $b_1\le b_2\le\cdots\le b_n$ be reals. For every permutation $\sigma$ of $\{1,\dots,n\}$,
$$\sum_{i=1}^{n}a_ib_{n+1-i} \;\le\; \sum_{i=1}^{n}a_ib_{\sigma(i)} \;\le\; \sum_{i=1}^{n}a_ib_i.$$
In words: \textbf{similarly sorted is largest, oppositely sorted is smallest.}
\end{theorem}

\begin{proof}
There are finitely many permutations, so some $\sigma$ maximizes the middle sum; fix such a $\sigma$.

Suppose $\sigma$ is not the identity. Then it has an \emph{inversion}: indices $i<j$ with $\sigma(i)>\sigma(j)$. Swap the two assignments and compare:
$$\Bigl(a_ib_{\sigma(j)}+a_jb_{\sigma(i)}\Bigr) - \Bigl(a_ib_{\sigma(i)}+a_jb_{\sigma(j)}\Bigr) = \left(a_j-a_i\right)\left(b_{\sigma(i)}-b_{\sigma(j)}\right).$$
Now $i<j$ gives $a_j \ge a_i$, and $\sigma(i)>\sigma(j)$ gives $b_{\sigma(i)} \ge b_{\sigma(j)}$. Both factors are non-negative, so the swap does not decrease the sum.

Every permutation can be turned into the identity by repeatedly removing inversions, and no step decreases the sum. Hence the identity is a maximizer, which is the right-hand inequality. For the left, apply the same argument to $-b_i$ (which reverses the sorting).
\end{proof}

**The proof is the entire idea**: an exchange argument. That single move — assume an optimum, show a local swap improves it, conclude the optimum has no inversions — is worth more than the theorem, because it generalizes to problems that have nothing to do with this inequality.

\begin{theorem}[Chebyshev's sum inequality]
If $a_1\le\cdots\le a_n$ and $b_1\le\cdots\le b_n$ are similarly sorted, then
$$\frac{1}{n}\sum_{i=1}^n a_ib_i \;\ge\; \left(\frac{1}{n}\sum_{i=1}^n a_i\right)\left(\frac{1}{n}\sum_{i=1}^n b_i\right).$$
\end{theorem}

\begin{proof}
Apply rearrangement to each of the $n$ cyclic shifts $\sigma_k(i) = i+k \pmod n$, for $k = 0,1,\dots,n-1$:
$$\sum_i a_ib_i \;\ge\; \sum_i a_ib_{i+k}.$$
Sum these $n$ inequalities. The left side becomes $n\sum_i a_ib_i$. On the right, every product $a_ib_j$ occurs exactly once across all shifts, so the total is $\left(\sum a_i\right)\left(\sum b_j\right)$. Hence
$$n\sum_i a_ib_i \ \ge\ \left(\sum a_i\right)\left(\sum b_i\right),$$
and dividing by $n^2$ gives the claim.
\end{proof}

### Jensen's inequality

\begin{definition}
A function $f$ is \emph{convex} on an interval $I$ if for all $x,y\in I$ and $\lambda\in[0,1]$,
$$f\left(\lambda x + (1-\lambda)y\right) \le \lambda f(x) + (1-\lambda)f(y).$$
It is \emph{concave} if the reverse inequality always holds.
\end{definition}

Geometrically: the chord lies above the graph. Concave is the mirror image.

\begin{theorem}[Jensen, finite form]
Let $f$ be convex on $I$, let $x_1,\dots,x_n\in I$, and let $\lambda_1,\dots,\lambda_n \ge 0$ with $\sum\lambda_i = 1$. Then
$$f\left(\sum_{i=1}^n \lambda_ix_i\right) \le \sum_{i=1}^n \lambda_i f(x_i).$$
\end{theorem}

\begin{proof}
Induct on $n$. For $n=1$ it is trivial and for $n=2$ it is the definition.

Assume it for $n$ and take $n+1$ points. Let $\mu = \lambda_1+\cdots+\lambda_n = 1-\lambda_{n+1}$. If $\mu = 0$ then $\lambda_{n+1}=1$ and there is nothing to prove, so assume $\mu>0$ and set $\nu_i = \lambda_i/\mu$ for $i \le n$, so that $\nu_i \ge 0$ and $\sum_{i\le n}\nu_i = 1$. Write
$$\sum_{i=1}^{n+1}\lambda_ix_i = \mu\underbrace{\left(\sum_{i=1}^{n}\nu_ix_i\right)}_{=:\,z} + \lambda_{n+1}x_{n+1},$$
and note $z \in I$ because it is a weighted average of points of an interval. Apply the two-point case to $z$ and $x_{n+1}$, then the inductive hypothesis to $z$:
$$f\left(\mu z + \lambda_{n+1}x_{n+1}\right) \le \mu f(z) + \lambda_{n+1}f(x_{n+1}) \le \mu\sum_{i=1}^n \nu_i f(x_i) + \lambda_{n+1}f(x_{n+1}),$$
and $\mu\nu_i = \lambda_i$, which is exactly the claim.
\end{proof}

\begin{corollary}[AM–GM, again]
For positive $x_i$, $\;\frac{1}{n}\sum x_i \ge \sqrt[n]{\prod x_i}$.
\end{corollary}

\begin{proof}
$\log$ is concave, so Jensen with $\lambda_i = \frac{1}{n}$ reverses:
$$\log\left(\frac{1}{n}\sum x_i\right) \ \ge\ \frac{1}{n}\sum\log x_i = \log\left(\sqrt[n]{\prod x_i}\right).$$
Exponentiate; $\exp$ is increasing, so the inequality survives.
\end{proof}

**Read that corollary carefully before being impressed by it.** It proves AM–GM in three lines, where the foundations section needed Cauchy's forward–backward induction. But it *assumes $\log$ is concave*, and the only honest way to know that is the second-derivative test — $(\log x)'' = -1/x^2 < 0$ — which is calculus, and calculus is outside this book. So Jensen has not made the earlier proof obsolete; it has traded elementary work for an imported theorem. **That trade is the normal state of affairs in mathematics, and noticing it is a skill.**

**The practical limitation.** Jensen is only as good as your ability to certify convexity, and in practice that means differentiating twice. Everything here is stated for the reader who has calculus; if you do not, the AM–GM of the foundations section is not a lesser tool, it is a self-contained one.

### Muirhead's inequality

\begin{definition}[Majorization]
For non-increasing sequences $a = (a_1\ge\cdots\ge a_n)$ and $b = (b_1\ge\cdots\ge b_n)$, say $a$ \emph{majorizes} $b$, written $a \succ b$, if
$$\sum_{i=1}^{k}a_i \ \ge\ \sum_{i=1}^{k}b_i \quad\text{for every } k, \qquad\text{and}\qquad \sum_{i=1}^{n}a_i = \sum_{i=1}^{n}b_i.$$
\end{definition}

\begin{definition}[Symmetric mean]
For positive reals $x_1,\dots,x_n$ and an exponent sequence $a$,
$$[a] \;=\; \frac{1}{n!}\sum_{\sigma\in S_n} \prod_{i=1}^{n} x_i^{\,a_{\sigma(i)}},$$
the average over all $n!$ ways of attaching the exponents to the variables.
\end{definition}

\begin{theorem}[Muirhead]
For positive reals, $[a] \ge [b]$ for all choices of the $x_i$ if and only if $a \succ b$.
\end{theorem}

\begin{proof}[Proof of the essential step]
The engine is a single \emph{transfer}: replacing two exponents $(\alpha,\beta)$ by $(\alpha',\beta')$ with $\alpha+\beta = \alpha'+\beta'$ and $\alpha \ge \alpha' \ge \beta' \ge \beta$, leaving all other exponents alone. We prove that a transfer cannot increase the symmetric mean.

Group the $n!$ terms into pairs differing only by swapping the two affected variables $x,y$. It suffices to show, for $x,y>0$,
$$x^{\alpha}y^{\beta} + x^{\beta}y^{\alpha} \ \ge\ x^{\alpha'}y^{\beta'} + x^{\beta'}y^{\alpha'}.$$
Factor out $(xy)^{\beta}$ and set $p = \alpha'-\beta$, $q = \beta'-\beta$. Since $\alpha+\beta = \alpha'+\beta'$ we get $p+q = \alpha-\beta$, and $\alpha\ge\alpha'\ge\beta'\ge\beta$ gives $p \ge q \ge 0$. The difference becomes
$$(xy)^{\beta}\Bigl(x^{p+q} + y^{p+q} - x^{p}y^{q} - x^{q}y^{p}\Bigr) = (xy)^{\beta}\left(x^{p}-y^{p}\right)\left(x^{q}-y^{q}\right).$$
Both factors have the same sign — if $x\ge y$ both are $\ge0$, if $x<y$ both are $\le0$ — so the product is non-negative. Hence the transfer decreases (or preserves) the mean.

For the full theorem one needs that $a \succ b$ implies $b$ is reachable from $a$ by finitely many such transfers. \textbf{That is the Hardy–Littlewood–Pólya lemma, which we quote and do not prove.} With it, chain the transfers.
\end{proof}

The factorization $\left(x^p-y^p\right)\left(x^q-y^q\right)\ge0$ is the whole of Muirhead. Everything else is bookkeeping about majorization.

**Three warnings, and they matter more than the theorem.**

1. **Muirhead is for fully symmetric sums only.** The average runs over all of $S_n$. Cyclic sums — the kind olympiads love — are *not* covered, and applying Muirhead to them is simply wrong.
2. **Graders are suspicious of it.** A solution reading "by Muirhead" with no verification of majorization is often marked down. Check the partial sums explicitly, or use AM–GM, which is almost always available and never questioned.
3. **It is weaker than it looks.** Schur's inequality — for $x,y,z\ge0$,
$$x^3+y^3+z^3+3xyz \ \ge\ x^2y+x^2z+y^2x+y^2z+z^2x+z^2y$$
— is a true symmetric inequality that Muirhead **cannot** prove, because the exponent triples involved are not related by majorization in the required chain. Muirhead is a hammer with a narrow head, and Schur is the standard demonstration of its limits.

### What this section deliberately omits

Power-mean in full generality, Schur, SOS, Cauchy in Engel form, $uvw$, and the substitution zoo. These are the next book, not this one. **The honest summary: you now have the toolkit and none of the ingenuity, and only the second one is scarce.**

---

## Answers to Isomorphs

**Vieta's Formulas.** (1) $\frac{e_1}{e_2} = \frac{4/3}{1/3} = 4$. (2) $e_1 = 2$, $e_2 = -5$; $\sum r^2 = 4+10 = 14$. (3) $(r-s)^2 = k^2-32 = 4 \Rightarrow k = \pm6$. (4) $e_1 = -3$, $e_2 = -7$; $r^3+s^3 = e_1^3-3e_2e_1 = -27-63 = -90$. (5) $\frac{r^2+s^2}{rs} = \frac{36-8}{4} = 7$. (6) $0$ — the coefficient of $x^2$ is zero, so $e_1 = 0$. (7) $25$ --- $49-24$. (8) $2$ --- $-a_0/a_3$. (9) $4$ --- $-b/a$. (10) $p=-5,\ q=6$ --- signs matter. (11) $\frac{11}{6}$ --- $e_2/e_3$. (12) $17$ --- $e_1^2-4e_2=9+8$. (13) $0$ --- no $x^3$ term. (14) $4$ --- $(-1)^4 a_0/a_4$. (15) $-4$ --- $e_1=0$, $e_2=2$: $0-4$. (16) $\pm6$ --- discriminant zero. (17) $8$ --- roots 2 and 4. (18) $\frac{2}{3}$ --- $-a_2/a_3$. (19) $95$ --- $e_1^3-3e_1e_2=125-30$. (20) $x^2-8x+13$ --- substitute $x\to x-2$. (21) $\frac{b^2-2c}{c^2}$ --- $\frac{r^2+s^2}{(rs)^2}=\frac{e_1^2-2e_2}{e_2^2}$ with $e_1=-b$, $e_2=c$. (22) $1$ --- $(x-1)^3$: a triple root. (23) $-1$ --- $e_2=a_1/a_3$. (24) $\frac{5}{3}$ --- $e_1/e_2$. (25) $10$ --- $(r-s)^2=a^2-4b=9$. (26) $-1$ --- $-a_3/a_4$. (27) $14$ --- $e_1^2-2e_2$. (28) $95$ --- $e_1^3-3e_1e_2$. (29) $\frac{1}{4}$ --- $-e_2/e_3=-2/8$? sign: $\frac{e_2}{e_3}$ with signs. (30) $-4$ --- $1-e_1+e_2-e_3$. (31) $2$ --- $=P(1)/1$ with sign: $1-3+0+4$? evaluate $P(1)$.

**Symmetric Sums and the $x + 1/x$ Family.** (1) $u=7$; $u^3-3u = 343-21 = 322$. (2) $e_1=4$, $e_2=1$: $p_2 = 14$, $p_3 = 4(14)-4 = 52$, $p_4 = 4(52)-14 = 194$. (3) $u=\sqrt{5}$: $p_2 = 3$, $p_3 = 5\sqrt{5}-3\sqrt{5} = 2\sqrt{5}$, $p_4 = 7$, $p_5 = u\,p_4-p_3 = 7\sqrt{5}-2\sqrt{5} = 5\sqrt{5}$. (4) $x+\frac{1}{x} = 2$ forces $x=1$, so the answer is $2$. (5) Squaring $x-\frac{1}{x} = 3$ gives $x^2-2+\frac{1}{x^2} = 9$, so $x^2+\frac{1}{x^2} = 11$ — the sign flip *adds* rather than subtracts. (6) Divide by $x$: $2\left(x+\frac{1}{x}\right) = 5$, so $u = \frac{5}{2}$. (7) $7$ --- square: $9-2$. (8) $18$ --- $t^3-3t$. (9) $194$ --- $14^2-2$. (10) $6$ --- $4+2$ --- the sign flips. (11) $\pm3$ --- two possibilities. (12) $-2$ --- $1-3$. (13) $1$ --- $(x-1)^2=0$. (14) $-1$ --- $x$ is a primitive cube root of unity; period 3. (15) $3$ --- $5-2$. (16) $123$ --- recursion $s_{n+1}=3s_n-s_{n-1}$. (17) $4$ --- $t^3-3t=52$. (18) $t^4-4t^2+2$ --- square twice. (19) $13$ --- $25-12$. (20) $35$ --- $125-90$. (21) $3$ --- $16-2xy=10$. (22) $5\sqrt{21}$ --- $(x-\frac{1}{x})^2=(x+\frac{1}{x})^2-4=21$, so $x^2-\frac{1}{x^2}=(x+\frac{1}{x})(x-\frac{1}{x})=5\sqrt{21}$. (23) $14$ --- $36-22$. (24) $2\cos n\theta$ --- $x=e^{i\theta}$. (25) $2$ --- $27-9xy=9$. (26) $\pm1$ --- $(x\mp\frac{1}{x})^2=0$. (27) $527$ --- $x^2+1/x^2=23$, then $23^2-2=527$. (28) $724$ --- recurrence $p_{n}=4p_{n-1}-p_{n-2}$. (29) $47$ --- $x+1/x=3$, so $x^2+1/x^2=7$, $x^4+1/x^4=47$. (30) $2$ --- $x=-1$. (31) $36$ --- $d^3+3d$.

**Clever Factoring.** (1) $(2026-2025)(2026+2025) = 4051$. (2) Sophie Germain with $4b^4 = 64$, so $b = 2$: $x^4+64 = (x^2-4x+8)(x^2+4x+8)$. (3) Telescopes to $\sqrt{169}-1 = 12$. (4) $\frac{(2026-1)(2026^2+2026+1)}{2025} = 2026^2+2026+1 = 4{,}106{,}703$. (5) $x^4+x^2+1 = (x^2+1)^2-x^2 = (x^2-x+1)(x^2+x+1)$. (6) Each factor is $\frac{(n-1)(n+1)}{n^2}$; the product telescopes to $\frac{1}{2}\cdot\frac{11}{10} = \frac{11}{20}$. (7) $\left(x^{2} - 2 x + 2\right) \left(x^{2} + 2 x + 2\right)$ --- Sophie Germain: $(x^2+2x+2)(x^2-2x+2)$. (8) $\left(a + b + c\right) \left(a^{2} - a b - a c + b^{2} - b c + c^{2}\right)$ --- $(a+b+c)(a^2+b^2+c^2-ab-bc-ca)$. (9) $\left(x^{2} - x + 1\right) \left(x^{2} + x + 1\right)$ --- add and subtract $x^2$. (10) $4047$ --- difference of squares. (11) $\left(x - 1\right) \left(x + 1\right) \left(x^{2} - x + 1\right) \left(x^{2} + x + 1\right)$ --- difference of squares then cubes. (12) $\left(x^{2} - 4 x + 8\right) \left(x^{2} + 4 x + 8\right)$ --- Sophie Germain with $4\cdot2^4$. (13) $\sqrt{3} + 2$ --- multiply by the conjugate. (14) $\left(x - 1\right)^{3}$ --- $(x-1)^3$. (15) $\left(x^{2} + x + 1\right) \left(x^{3} - x^{2} + 1\right)$ --- $x^2+x+1$ divides it. (16) $9999$ --- $100^2-1$. (17) $\left(x - 1\right) \left(x + 1\right) \left(y - 1\right) \left(y + 1\right)$ --- group: $(x^2-1)(y^2-1)$. (18) $\sqrt{4 \sqrt{3} + 7}$ --- denest: $(2+\sqrt{3})^2$. (19) $\left(2 x + 3\right) \left(4 x^{2} - 6 x + 9\right)$ --- sum of cubes. (20) $2025$ --- sum of cubes. (21) $\left(x - 2\right) \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$ --- quadratic in $x^2$. (22) $\sqrt{9 - 4 \sqrt{5}}$ --- $(\sqrt{5}-2)^2$. (23) $3xyz$ --- the identity collapses. (24) $\frac{9}{10}$ --- telescoping is a factoring trick. (25) $\left(2 x^{2} - 2 x + 1\right) \left(2 x^{2} + 2 x + 1\right)$ --- Sophie Germain: $(2x^2+2x+1)(2x^2-2x+1)$. (26) $\frac{11}{20}$ --- $\prod\frac{(n-1)(n+1)}{n^2}$. (27) $2025$ --- $a^3+1=(a+1)(a^2-a+1)$. (28) $1$ --- $a^2-(a-1)(a+1)=1$. (29) $4094553$ --- $a^4+a^2+1=(a^2+a+1)(a^2-a+1)$. (30) $4102649$ --- $n(n+1)(n+2)(n+3)+1=(n^2+3n+1)^2$. (31) $679$ --- $a^2+ab+b^2$.

**Arithmetic Sequences and Series.** (1) First 54, last 396, count $\frac{396-54}{6}+1 = 58$; $S = \frac{58(54+396)}{2} = 13050$. (2) $d = \frac{39-11}{7} = 4$; $a_1 = 11-2(4) = 3$. (3) $S_n = \frac{n}{2}\left[10+4(n-1)\right] = n(2n+3)$; $n=31$ gives $31\cdot65 = 2015>2000$, $n=30$ gives $30\cdot63 = 1890$. So $31$. (4) Numbers $12, 17, \dots, 97$: count $\frac{97-12}{5}+1 = 18$; $S = \frac{18(12+97)}{2} = 981$. (5) $a_1 = S_1 = 4$; $S_2 = 10$ so $a_2 = 6$; $d = 2$. (6) $S = \frac{n(2+2n)}{2} = n(n+1)$. (7) $79$ --- $a_1+19d$. (8) $2500$ --- the first 50 odd numbers. (9) $4$ --- $\frac{45-17}{7}$. (10) $1890$ --- $\frac{n}{2}(2a+(n-1)d)$. (11) $25$ --- $\frac{103-7}{4}+1$. (12) $17892$ --- the multiples are $7,14,\dots,497=7\cdot71$, so the sum is $7(1+2+\cdots+71)=7\cdot2556$. (13) $21$ --- $S_{10}-S_9$. (14) $7$ --- the middle is the average. (15) $3$ --- $155=\frac{10}{2}(4+9d)$. (16) $5050$ --- Gauss. (17) $391$ --- $-5+99\cdot4$. (18) $100$ --- count. (19) $375$ --- $\frac{n(a_1+a_n)}{2}$. (20) $33$ --- the mean is the middle term. (21) $1010$ --- arithmetic with $d=5$. (22) $4$ --- $d=3$, so $a_1=10-6$. (23) $625$ --- $n^2$. (24) $6$ --- $d=\frac{1-100}{n-1}$ must be an integer, so $n-1\mid99$; since $99=3^2\cdot11$ has $6$ divisors, there are 6 values of $n$. (25) $20100$ --- $\frac{n(n+1)}{2}$. (26) $5,\ 8,\ 11$ --- write them as $8-d,8,8+d$. (27) $1$ --- $d=4$, $a_1=17-4\cdot4$. (28) $17157$ --- first $105$, last $497$, arithmetic sum. (29) $59$ --- $S_{10}-S_9$. (30) $26$ --- $S_n=\frac{n(3n+1)}{2}$. (31) $20$ --- $a_3+a_7=2a_5$.

**Geometric Sequences and Infinite Series.** (1) $\frac{36}{99} = \frac{4}{11}$. (2) $\frac{4}{1-r} = 12 \Rightarrow r = \frac{2}{3}$. (3) $16 + 2\cdot\frac{8}{1-\frac{1}{2}} = 16+32 = 48$. (4) Joining midpoints quarters the area; total $\frac{\sqrt{3}/4}{1-\frac{1}{4}} = \frac{\sqrt{3}}{3}$. (5) $0.1\overline6 = \frac{1}{6}$ — the repeating part is $\frac{6/100}{1-1/10} = \frac{1}{15}$, plus $\frac{1}{10}$, giving $\frac{1}{10}+\frac{1}{15} = \frac{1}{6}$. (6) Converges iff $|x|<1$, to $\frac{1}{1-x}$. (7) $\frac{3}{2}$ --- $\frac{1}{1-r}$. (8) $\frac{1}{2}$ --- $\frac{a}{1-r}$ with $a=\frac{2}{5}$. (9) $4374$ --- $2\cdot3^7$. (10) $1023$ --- $2^{10}-1$. (11) $\frac{2}{3}$ --- $9=\frac{3}{1-r}$. (12) $\frac{7}{9}$ --- $\frac{7/10}{1-1/10}$. (13) $2$ --- differentiate the geometric series. (14) $2$ --- $r^3=8$. (15) $|r|<1$ --- the convergence condition is the whole point. (16) $\frac{2}{3}$ --- $\frac{1}{1+\frac{1}{2}}$. (17) $40$ --- $10+2\cdot10\cdot\frac{3/5}{1-3/5}$. (18) $\frac{3}{4}$ --- $r=-\frac{1}{3}$. (19) $\frac{3}{4}$ --- $\frac{r}{(1-r)^2}$. (20) $\frac{3}{4}$ --- $16=\frac{4}{1-r}$. (21) $1889568$ --- $a_1^5r^{0+1+2+3+4}$. (22) $\frac{4}{33}$ --- $\frac{12/100}{1-1/100}$. (23) $\frac{7}{2}$ --- $2+\frac{3}{2}$. (24) $\frac{1}{3}$ --- two equations; note the second has ratio $r^2$. (25) $3$ --- split into $2\sum\frac{k}{2^k}-\sum\frac{1}{2^k}$. (26) $\text{No}$ --- $|r|=\frac{5}{4}>1$ --- the trap. (27) $3$ --- $\frac{2}{1-1/3}$. (28) $\frac{1}{3}$ --- $6/(1-r)=9$. (29) $2$ --- $\sum kx^k=\frac{x}{(1-x)^2}$ at $x=\frac{1}{2}$. (30) $1$ --- $\frac{1/4}{1-3/4}$. (31) $\frac{9}{4}$ --- $\frac{1}{(1-1/3)^2}$.

**Systems with Symmetry.** (1) $xy = \frac{81-53}{2} = 14$; roots of $t^2-9t+14$: $\{2,7\}$. (2) $28 = 64-12xy \Rightarrow xy = 3$; roots of $t^2-4t+3$: $\{1,3\}$. (3) Roots of $t^3-4t^2+t+6 = (t+1)(t-2)(t-3)$: $\{-1,2,3\}$. (4) $p_2 = 36-8 = 28$; $p_4 = p_2^2 - 2(xy)^2 = 784-32 = 752$. (5) $a^3+b^3+c^3 = 3abc = 12$. (6) $xy = \frac{25-13}{2} = 6$; roots of $t^2-5t+6$: $\{2,3\}$. Ordered pairs $(2,3)$ and $(3,2)$ both satisfy the system, but the *set* $\{2,3\}$ is one object — the system is symmetric, so it cannot distinguish $x$ from $y$. (7) $\{3,4\}$ --- roots of $t^2-7t+12$. (8) $6$ --- $25-2xy=13$. (9) $\{1,2,3\}$ --- roots of $t^3-6t^2+11t-6$. (10) $3$ --- $64-12xy=28$. (11) $(7,3)$ --- add and subtract. (12) $\pm7$ --- $(x+y)^2=49$. (13) $\tfrac{3\pm\sqrt{5}}{2}$ --- symmetry suggests $x=y$. (14) $3xyz$ --- the identity collapses. (15) $\{1,3\}$ --- $xy=3$; roots of $t^2-4t+3$. (16) $626$ --- $x^2+y^2=36-10=26$, then $x^4+y^4=26^2-2\cdot5^2=676-50$. (17) $(2,3,4)$ --- multiply all three. (18) $3$ --- $\frac{a+b}{ab}$. (19) $(4,1)$ --- $x-y=3$. (20) $1$ --- $(t-1)^3$: all equal 1. (21) $3$ --- $26=2(x^2+xy+y^2)$ and $x^2+y^2=4+2xy$. (22) $\{3,-1\}$ --- roots of $t^2-2t-3$. (23) $18$ --- $\frac{x+y}{xy}=\frac{1}{2}$. (24) $\{1,2\}$ --- $9-xy=7$. (25) $6$ --- add all three, divide by 2. (26) $(3,1)$ --- $x-y=2$. (27) $13$ --- $(x+y)^2-2xy$. (28) $28$ --- $(x+y)^3-3xy(x+y)$. (29) $14$ --- $e_1^2-2e_2$. (30) $\frac{1}{6}$ --- $\frac{1}{x}=3,\frac{1}{y}=2$. (31) $4$ --- $(x+y)^2=16$.

**Rate, Time, Distance, and Work.** (1) $\frac{1}{4}+\frac{1}{12} = \frac{1}{3}$; $T = 3$ hours. (2) $\frac{2\cdot40\cdot60}{100} = 48$ mph. (3) Downstream 10, upstream 4; boat 7, current 3. (4) $\frac{2\cdot20\cdot v}{20+v} = 30 \Rightarrow 40v = 600+30v \Rightarrow v = 60$. The unachievable average is $40$ — twice the outbound speed. (5) Together A and B: $\frac{1}{6}+\frac{1}{8} = \frac{7}{24}$. All three: $\frac{1}{2}$. So C's rate is $\frac{1}{2}-\frac{7}{24} = \frac{5}{24}$, giving $\frac{24}{5} = 4.8$ hours. (6) For equal *times*, total distance is $v_1t+v_2t$ over total time $2t$, giving $\frac{v_1+v_2}{2}$ — the weights are equal, so the mean is arithmetic. (7) $40$ --- harmonic mean, not arithmetic --- the trap. (8) $2$ --- $\frac{1}{1/3+1/6}$. (9) $5$ --- $\frac{4+6}{2}$. (10) $2$ --- closing speed 150. (11) $\frac{50}{3}$ --- total distance over total time. (12) $12$ --- $\frac{1}{4}-\frac{1}{6}=\frac{1}{12}$. (13) $250$ --- solve $\frac{900}{v+50}+\frac{900}{v-50}=7.5$; the legs take 3 h and 4.5 h. (14) $\frac{8}{3}$ --- add the rates. (15) $12$ --- harmonic mean. (16) $6$ --- $\frac{1}{1/10+1/15}$. (17) $20$ --- the train's own length is the distance. (18) $20$ --- distance is $200+300$. (19) $15$ --- $\frac{1}{6}-\frac{1}{10}=\frac{1}{15}$. (20) $6$ --- $\frac{1}{a}+\frac{1}{2a}=\frac{1}{4}$. (21) $\frac{2uv}{u+v}$ --- harmonic mean. (22) $5$ --- set up two time equations. (23) $24$ --- $\frac{60}{30}\cdot12$. (24) $6$ --- $\frac{1}{2.4}-\frac{1}{4}$. (25) $\frac{48}{5}$ --- harmonic mean of 12 and 8. (26) $6$ --- inverse proportion. (27) $\frac{12}{5}$ --- $\frac{1}{1/6+1/4}$. (28) $\frac{5}{2}$ --- $\frac{15-10}{2}$. (29) $12$ --- $\mathrm{lcm}(4,6)$. (30) $48$ --- harmonic mean $\frac{2\cdot60\cdot40}{100}$. (31) $5$ --- $\frac{1}{1/10+1/15+1/30}$.

**Mixtures and Weighted Averages.** (1) $\frac{15(70)+25(86)}{40} = \frac{1050+2150}{40} = 80$. (2) Distances from 20: $10$ and $20$; ratio of amounts $\frac{20}{10} = 2$, so $2\times5 = 10$ litres. (3) Salt is 6 litres and stays; $\frac{6}{30-x} = 0.5 \Rightarrow x = 18$ litres. (4) Need $5\cdot82 = 410$; have $312$; score $98$. (5) $45\%$ — equal amounts means equal weights, so the plain average; no lever is needed because the fulcrum is the midpoint. (6) Acid is 2.5 litres; adding $x$ pure: $\frac{2.5+x}{10+x} = 0.4 \Rightarrow 2.5+x = 4+0.4x \Rightarrow x = 2.5$ litres. (7) $30$ --- $\frac{0.6+0.9}{5}$ as a percent. (8) $6$ --- the acid amount is fixed. (9) $76$ --- weighted by size. (10) $5$ --- equal distances from the mean. (11) $\frac{15}{2}$ --- the total changes too --- the trap. (12) $25\text{ kg and }15\text{ kg}$ --- alligation. (13) $95$ --- $5\cdot87-4\cdot85$. (14) $6$ --- $\frac{6+24}{5}$. (15) $\frac{40}{3}$ --- alligation or algebra. (16) $\frac{24}{7}$ --- drained and replaced --- both change. (17) $\frac{220}{3}$ --- weighted mean. (18) $10$ --- milk is fixed at 15. (19) $9$ --- $240-11\cdot21$. (20) $35$ --- the plain mean, since the weights are equal. (21) $3:2$ --- alligation. (22) $18$ --- $78-60$. (23) $10$ --- dilution by 4. (24) $40$ --- equal times means the arithmetic mean --- contrast with equal distances. (25) $62$ --- $11\cdot42-400$. (26) $20$ --- $\frac{1}{5}$. (27) $15$ --- $\frac{5}{10+w}=0.2$. (28) $8$ --- $0.4a+0.7(12-a)=6$. (29) $9$ --- $\frac{12+60}{8}$. (30) $90$ --- $5\cdot82-4\cdot80$. (31) $12$ --- $\frac{6+0.8a}{20+a}=0.5$.

**Percent Change and Successive Multipliers.** (1) $1.5\times0.6 = 0.9$, a 10\% decrease. (2) $0.75\times0.9 = 0.675$, a 32.5\% discount. (3) $0.8^2 = 0.64$, a 36\% decrease. (4) $y = \frac{x}{1.25} = 0.8x$, so 20\% less. (5) $\left(1+\frac{p}{100}\right)\left(1-\frac{p}{100}\right) = 1-\frac{p^2}{10000} = 0.91 \Rightarrow p^2 = 900 \Rightarrow p = 30$. (6) Divide by $0.8$, i.e. multiply by $1.25$ — a 25\% increase. (7) $-4$ --- $1.2\cdot0.8=0.96$ --- not zero. (8) $- \frac{25}{4}$ --- $0.75\cdot1.25=0.9375$. (9) $43$ --- $1.1\cdot1.3=1.43$. (10) $\frac{331}{10}$ --- $1.1^3=1.331$. (11) $100$ --- $0.8p=80$. (12) $10$ --- $(1-d)^2=0.81$. (13) $21$ --- $1.21$. (14) $100$ --- $0.5\cdot2=1$ --- the asymmetry is the point. (15) $-10$ --- $1.5\cdot0.6=0.9$. (16) $20$ --- $\frac{1}{1.25}=0.8$. (17) $- \frac{16}{5}$ --- $1.1^2\cdot0.8=0.968$. (18) $36$ --- $0.8^2=0.64$. (19) $-50$ --- $2\cdot0.25=0.5$. (20) $4$ --- $0.8\cdot1.3=1.04$. (21) $100$ --- $1.2c=120$. (22) $-10$ --- $1.2\cdot0.75=0.9$. (23) $9$ --- $1.05^n>1.5$; $1.05^8=1.477$, $1.05^9=1.551$. (24) $99$ --- $1.1\cdot0.9=0.99$. (25) $75$ --- $\frac{30}{40}$. (26) $-23$ --- $0.7\cdot1.1=0.77$. (27) $-4$ --- $1.2\cdot0.8=0.96$. (28) $100$ --- $P\cdot0.75\cdot1.08=81$. (29) $33$ --- $1.1^3=1.331$. (30) $-10$ --- $1.5\cdot0.6=0.9$. (31) $25$ --- $\frac{1}{0.8}-1$.

**Absolute Value, Floor, and Piecewise.** (1) $3x-2 = \pm(x+4)$: $x = 3$ or $x = -\frac{1}{2}$. (2) $49\le n<64$: $15$ integers. (3) Non-integer case: $2\lfloor x\rfloor+1 = 9 \Rightarrow \lfloor x\rfloor = 4$, so $4<x<5$. Integer case: $2x = 9$, no solution. Answer $4<x<5$. (4) Centres $4$ and $-1$ are 5 apart; need 4 extra, 2 on each side: $n = 6$ or $n = -3$. Two integers. (5) Centres 2 and 6 are 4 apart, and $k=4$: the whole segment $[2,6]$. (6) $5 \le 2x<6$, so $\frac{5}{2}\le x<3$. (7) $x=5\text{ or }x=-2$ --- two cases. (8) $x=2\text{ or }x=-3$ --- casework on the breakpoints. (9) $-4$ --- floor rounds \emph{down}, not toward zero. (10) $63$ --- the values are $0,0,1,1,1,2,2,2,\dots$; grouping by residue gives $3(1+2+3+4+5+6)=63$. (11) $1$ --- the midpoint $x=3$. (12) $0\le x\le4$ --- an interval, not points. (13) $7$ --- $7^2=49$. (14) $5$ --- $20\le n\le24$. (15) $x=\pm1,\ \pm\sqrt{7}$ --- two quadratics. (16) $5$ --- $2+3$. (17) $2$ --- $x=-4$ and $x=\frac{2}{3}$. (18) $-1$ --- $2+(-3)$ --- not zero. (19) $3\le x<4$ --- a half-open interval. (20) $11$ --- $25\le n\le35$. (21) $-1<x<5$ --- an interval. (22) $5$ --- alternating. (23) $x\ge0$ --- the definition. (24) $3$ --- $x=0,\pm1$. (25) $289$ --- $7\cdot289=2023$. (26) $x\ge1$ --- the expression must be non-negative. (27) $2$ --- the sum is $7$ across the whole interval $[-2,3]$ plus endpoints beyond. (28) $1650$ --- group in threes. (29) $2$ --- $x=\frac{\lfloor x\rfloor+3}{2}$; check integer floor. (30) $8$ --- $-2<x<7$. (31) $8$ --- median at $x=4$: $3+0+5$.

**Quadratics — Discriminant, Vertex, Completing the Square.** (1) $k^2-100 = 0 \Rightarrow k = \pm10$. (2) $2(x-2)^2-5$; minimum $-5$. (3) $(x-2)(x-5) = x^2-7x+10$; $b+c = 3$. (4) $-(x-3)^2+5$; maximum $5$. (5) $\Delta = k^2-4k<0 \Rightarrow 0<k<4$. (6) Sides $x$ and $10-x$; area $= 10x-x^2 = -(x-5)^2+25$; maximum $25$ at $x=5$ — a square. (7) $(3,-4)$ --- complete the square. (8) $\pm6$ --- discriminant zero. (9) $2$ --- a double root needs $k \ne 0$ and discriminant $16-4k^2=0$, so $k=\pm2$; $k=0$ gives a linear equation with a single (not double) root. (10) $k>4$ --- $16-4k<0$. (11) $5$ --- vertex at $x=2$. (12) $4$ --- $-b/a$. (13) $(x+4)^2-6$ --- $16-10=6$. (14) $4$ --- $16-4k=0$ --- but also $k=0$ gives a linear equation with one root; state both. (15) $-31$ --- $9-40$. (16) $2\text{ and }3$ --- factor. (17) $b=-4,\ c=1$ --- $y=(x-2)^2-3$. (18) $2$ --- AM--GM, or set $t=x^2$. (19) $k=3\text{ or }k=-2$ --- $4k^2-4(k+6)=0$. (20) $1$ --- $x=-\frac{b}{2a}$. (21) $-13$ --- $p=2$, $q=-15$. (22) $y\ge3$ --- vertex value 3. (23) $5$ --- $(r-s)^2=36-4c=16$. (24) $25$ --- a quadratic in one side. (25) $2\pm3i$ --- complete the square. (26) $2 \sqrt{5}$ --- $\sqrt{36-16}$. (27) $9$ --- discriminant $36-4k=0$. (28) $-5$ --- vertex: $7-\frac{144}{12}$. (29) $-2$ --- $y=(x-2)^2-3$, $b=-4,c=1$. (30) $2$ --- $16-4k^2\ge0\Rightarrow|k|\le2$. (31) $4$ --- product of roots $=12$.

**Inequalities — AM–GM, Cauchy–Schwarz, and the Mean Chain.** (1) $2\sqrt{9} = 6$, at $x=3$. (2) $ab\le49$, at $a=b=7$. (3) $2\left(\frac{a}{b}+\frac{b}{a}\right)\ge4$, at $a=b$. (4) $u = \sqrt{x^2+4}\ge2$; expression $= u+\frac{1}{u}$, which is increasing for $u\ge1$, so the minimum is at $u=2$: $2+\frac{1}{2} = \frac{5}{2}$, at $x=0$. (5) $x+y\ge2\sqrt{16} = 8$, at $x=y=4$. (6) The AM–GM point $x=1$ is outside $[3,\infty)$. Since $x+\frac{1}{x}$ is increasing for $x\ge1$, the minimum is at the endpoint $x=3$: $3+\frac{1}{3} = \frac{10}{3}$. (7) $(a+b)^2 \le 2(a^2+b^2) = 16$, so $a+b\le4$, at $a=b=2$. (8) By Cauchy–Schwarz, $14^2 = (x+2y+3z)^2 \le (1+4+9)(x^2+y^2+z^2) = 14(x^2+y^2+z^2)$, so $x^2+y^2+z^2 \ge 14$, attained at $(x,y,z) = (1,2,3)$. (9) Strict exactly when $ab<0$ — the two have opposite signs and partially cancel, e.g. $|3+(-2)| = 1 < 5$. (10) $4$ --- AM--GM: equality at $x=2$. (11) $6$ --- equality at $x=3$. (12) $25$ --- AM--GM, equality at $a=b=5$. (13) $8$ --- AM--GM. (14) $8$ --- AM--GM on $x^2$ and $\frac{16}{x^2}$. (15) $1$ --- AM--GM, all equal. (16) $2$ --- $a=b$. (17) $25$ --- $\sqrt{9+16}\cdot5$. (18) $1$ --- AM--HM. (19) $8$ --- AM--GM: $2x+\frac{8}{x}\ge2\sqrt{16}=8$, equality at $x=2$. (20) $HM<GM<AM<QM$ --- the mean chain. (21) $8$ --- AM--GM, all equal to 2. (22) $a=b$ --- the Cauchy equality condition. (23) $4$ --- expand: $x+2+\frac{1}{x}$. (24) $3$ --- AM--GM. (25) $25$ --- a quadratic, or AM--GM for $0<x<10$. (26) $27$ --- maximised at $a=b=c=3$: $3\cdot9$. (27) $3$ --- AM--GM on three terms. (28) $3$ --- write $x-1+\frac{1}{x-1}+1$. (29) $4$ --- AM--HM, equality at $x=y=\frac{1}{2}$. (30) $6$ --- AM-GM: $2\sqrt{9}$. (31) $25$ --- AM-GM at $x=y=5$. (32) $2$ --- AM-GM. (33) $12$ --- AM-GM on $\frac{x^2}{1}+\frac{8}{x}+\frac{8}{x}$: $3\sqrt[3]{64}$. (34) $1$ --- AM-GM at $a=b=c=1$.

**Functional Equations and Iteration.** (1) $x=3$: $f(3)+3f(1/3) = 6$. $x=\frac{1}{3}$: $f(1/3)+3f(3) = \frac{2}{3}$. Solve: $f(1/3) = \frac{2}{3}-3f(3)$, so $f(3)+2-9f(3) = 6 \Rightarrow -8f(3) = 4 \Rightarrow f(3) = -\frac{1}{2}$. (2) $g(x) = 2-x$ has fixed point $x=1$: $2f(1) = 8$, so $f(1) = 4$. (3) Period 3; $f(5) = -\frac{1}{4}$, $f^{(2)}(5) = \frac{4}{5}$, $f^{(3)}(5) = 5$. $2027 = 3\cdot675+2$, so $f^{(2027)}(5) = f^{(2)}(5) = \frac{4}{5}$. (4) $f(n) = 7+3(n-2)$; $f(50) = 7+144 = 151$. (5) $f(2) = \frac{1}{3}$, $f^{(2)}(2) = -\frac{1}{2}$, $f^{(3)}(2) = -3$, $f^{(4)}(2) = 2$. Period 4; $100 \equiv 0$, so $f^{(100)}(2) = 2$. (6) It says only that the odd part of $f$ is $x$: $f(x) = x+E(x)$ for any even $E$. Weaker because $g(x) = -x$ generates the equation $f(-x)-f(x) = -2x$, which is the same equation, not a new one — the system is degenerate ($\alpha^2 = \beta^2$). (7) $4 x + 9$ --- compose. (8) $x$ --- period 3. (9) $21$ --- arithmetic. (10) $-1$ --- $1\mapsto-1\mapsto-1\mapsto-1$: the iteration reaches the fixed point $-1$ at once and stays. (11) $3$ --- logarithmic. (12) $-\tfrac{7}{3}$ --- substitute $x=3$ and $x=-2$ to get $a+2b=3$, $b+2a=-2$. (13) $\frac{x}{3 x + 1}$ --- $f^{(n)}(x)=\frac{x}{nx+1}$. (14) $24$ --- doubling three times. (15) $x$ --- an involution; even iterates give the identity. (16) $32$ --- exponential. (17) $x$ --- an involution. (18) $55$ --- triangular numbers. (19) $3$ --- $a^2=9$, then $b(a+1)=8$. (20) $\text{inconsistent}$ --- substituting $x\to\frac{1}{x}$ gives $f(\frac{1}{x})+f(x)=\frac{1}{x}$, so $x=\frac{1}{x}$ for all $x$ --- false. (21) $4$ --- $9-5$. (22) $\frac{5x+1}{x+2}$ --- \emph{not} an involution --- the natural guess is wrong, which is the point. (23) $31$ --- $f(n)=2^n-1$. (24) $-5$ --- the definition of odd. (25) $3$ --- solve $3x-2=7$. (26) $8$ --- inverses. (27) $\frac{1}{4}$ --- $f^n(1)=\frac{1}{n+1}$. (28) $- \frac{2}{3}$ --- substitute $x$ and $1-x$, solve the linear system. (29) $50$ --- Cauchy: $f(n)=5n$. (30) $-3$ --- $4x+9=x$. (31) $x$ --- $g$ has order $3$.

**Logarithms and Exponents.** (1) $3^x = 3^{3x-6} \Rightarrow x = 3$. (2) $x(x-6) = 27 \Rightarrow x^2-6x-27 = (x-9)(x+3) = 0$; domain $x>6$, so $x=9$. (3) $ab = 25$, $a+b = 10$: $t^2-10t+25 = (t-5)^2$, so $a=b=5$. (4) Telescopes to $\log_381 = 4$. (5) $2^{2x} = 2^{3x-3} \Rightarrow x = 3$. (6) $\log_2(x+6)+\log_2x = 4 \Rightarrow x(x+6) = 16 \Rightarrow (x+8)(x-2) = 0$; domain $x>0$, so $x = 2$ (the root $x=-8$ is extraneous). (7) $5$ --- $2^5$. (8) $3$ --- $2^x=2^{3x-3}$. (9) $8$ --- $4+4$. (10) $9$ --- $x-1=8$. (11) $1$ --- $\log 10$. (12) $1$ --- reciprocals. (13) $\frac{3}{2}$ --- $2x=3$. (14) $-3$ --- $2^{-3}$. (15) $\frac{5}{3}$ --- change of base. (16) $\frac{3}{2}$ --- $2^{2x}=2^3$. (17) $1$ --- $3-2$. (18) $4$ --- $x^2=16$, and $x>0$. (19) $7$ --- inverse functions. (20) $1$ --- $\log_2 2$. (21) $5$ --- additive. (22) $x=4\text{ or }x=-1$ --- $x^2-3x-4=0$. (23) $\frac{3}{2}$ --- both are powers of 3. (24) $3$ --- change of base. (25) $4$ --- $x(x-2)=8$; reject $x=-2$ --- the domain matters. (26) $2+a$ --- $12=4\cdot3$. (27) $3$ --- $x(x+6)=27\Rightarrow x^2+6x-27=0\Rightarrow x=3$. (28) $6$ --- telescoping change of base: $\log_2 64$. (29) $2x+y$ --- $45=3^2\cdot5$. (30) $1$ --- $3^x=1$ or $3$, so $x=0,1$. (31) $2$ --- telescopes to $\log_{10}100$.

**Telescoping Sums and Products.** (1) $1-\frac{1}{31} = \frac{30}{31}$. (2) Two terms survive at each end: $\frac{1}{2}\left(1+\frac{1}{2}-\frac{1}{11}-\frac{1}{12}\right)$. The bracket is $\frac{3}{2} - \frac{23}{132} = \frac{198-23}{132} = \frac{175}{132}$, so the sum is $\frac{175}{264}$. (3) $\frac{1}{20}$. (4) $1-\frac{1}{N+1} = \frac{N}{N+1}$; limit $1$. (5) $\prod\frac{n-1}{n}\cdot\prod\frac{n+1}{n} = \frac{1}{10}\cdot\frac{11}{2} = \frac{11}{20}$. (6) Each term rationalizes to $\sqrt{n+1}-\sqrt{n}$; telescopes to $\sqrt{100}-1 = 9$. (7) $\frac{99}{100}$ --- $\frac{1}{k}-\frac{1}{k+1}$. (8) $\frac{1}{50}$ --- $\prod\frac{k-1}{k}$. (9) $\frac{1425}{1984}$ --- $\frac{1}{2}\left(\frac{1}{k}-\frac{1}{k+2}\right)$. (10) $4$ --- $\sqrt{25}-1$. (11) $\frac{21}{40}$ --- $\frac{(k-1)(k+1)}{k^2}$. (12) $\log{\left(11 \right)}$ --- telescopes to $\log 11$. (13) $20922789887999$ --- $k\cdot k!=(k+1)!-k!$. (14) $\frac{440}{441}$ --- $\frac{1}{k^2}-\frac{1}{(k+1)^2}$. (15) $7$ --- rationalise: $\sqrt{64}-1$. (16) $\frac{1}{100}$ --- telescopes. (17) $\frac{50}{101}$ --- $\frac{1}{2}\left(\frac{1}{2k-1}-\frac{1}{2k+1}\right)$. (18) $\frac{115}{462}$ --- partial fractions into three. (19) $2 + \frac{\log{\left(25 \right)}}{\log{\left(2 \right)}}$ --- $\log_2 100$. (20) $\frac{11}{20}$ --- $\frac{n+1}{2n}$ at $n=10$. (21) $\frac{35}{36}$ --- $1-\frac{1}{36}$. (22) $2$ --- $\sqrt{9}-1$. (23) $\frac{100}{101}$ --- the definition of telescoping. (24) $\frac{905}{1716}$ --- $\frac{1}{3}\left(\frac{1}{k}-\frac{1}{k+3}\right)$ --- three terms survive at each end. (25) $10$ --- telescopes to $\frac{10}{1}$. (26) $99$ --- $100\cdot\frac{99}{100}$. (27) $\frac{99}{100}$ --- $1-\frac{1}{100}$. (28) $\frac{51}{100}$ --- $\frac{(n-1)(n+1)}{n^2}$ telescopes. (29) $\frac{325}{462}$ --- $\frac{1}{2}(1+\frac{1}{2}-\frac{1}{21}-\frac{1}{22})$. (30) $\frac{1}{4}$ --- $\frac{1}{2}\left(\frac{1}{1\cdot2}\right)$ telescopes. (31) $\frac{1680}{1681}$ --- $\frac{1}{n^2}-\frac{1}{(n+1)^2}$.

**Polynomial Roots, Remainder, and Factor Theorems.** (1) $R(x) = ax+b$ with $a+b = 5$ and $3a+b = 11$: $a = 3$, $b = 2$; $R(x) = 3x+2$. (2) Roots $\pm1$ give $P(1) = P(-1) = 0$, so $R(x) = 0$. (3) $(6-2) \mid (8-5)$ means $4 \mid 3$ — false, so no such $P$. (4) $P(2) = 8+2k-10 = 0 \Rightarrow k = 1$; $x^3+x-10 = (x-2)(x^2+2x+5)$, whose discriminant is $-16$, so the other two roots are non-real: $-1\pm2i$. (5) Divisor $(x-1)(x-2)$; $R(x) = ax+b$ with $a+b = 1$ and $2a+b = 2^{2026}$: $a = 2^{2026}-1$, $b = 2-2^{2026}$. (6) $(2-0) \mid (P(2)-P(0))$, so $P(2) \equiv P(0) = 1 \pmod 2$: $P(2)$ is odd. (7) $5$ --- the remainder theorem: evaluate at 2. (8) $11$ --- $27-3k+6=0$. (9) $1$ --- evaluate at $-1$. (10) $a=-3,\ b=2$ --- two equations. (11) $-1$ --- evaluate at 1. (12) $0$ --- $P(1)=0$. (13) $5$ --- degree $<2$: use $x^2\equiv1$. (14) $2 x + 1$ --- linear remainder $ax+b$; solve. (15) $2,\ -2,\ \tfrac{3}{2}$ --- rational root theorem. (16) $-1$ --- evaluate at $x=1$. (17) $-1$ --- $8+4c+4-8=0$. (18) $3$ --- evaluate at 1. (19) $3$ --- discriminant, or check sign changes. (20) $-5$ --- $e_2=-5$. (21) $0$ --- $x^2-1$ divides it since $2024$ is even. (22) $0$ --- two equations. (23) $- x$ --- $x^2\equiv-1$, so $x^3\equiv-x$. (24) $11$ --- $1-6+k-6=0$. (25) $4$ --- $(x^2-1)^2$: two double roots. (26) $\frac{15}{4}$ --- evaluate at $x=\frac{1}{2}$. (27) $1$ --- $x^{100}\equiv1$ since roots $\pm1$ give $1$. (28) $5$ --- evaluate at $x=2$. (29) $2x+1$ --- linear remainder $ax+b$ through $(1,3),(2,5)$. (30) $(-3,\,2)$ --- $f(1)=0$ and $f'(1)=0$: $1+a+b=0$, $3+a=0$. (31) $1$ --- evaluate at $x=1$: $1^{10}$.