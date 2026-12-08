\newpage

# Complex Numbers

Six archetypes, and a foundation beneath them.

**This chapter does not appear on the AMC 10 either.** It is the second of the two bodies of material the AMC 12 adds, and like trigonometry it is worth a problem or two directly — plus a larger number where a complex-number argument demolishes a problem that looks like it belongs to another chapter entirely.

That is the real reason to learn it. The headline is not "compute $(1+i)^{10}$." It is that **multiplication by a complex number is a rotation**, which means every rotation problem in the plane is secretly an arithmetic problem. Regular polygons, rotational symmetry, sums of vectors at equal angles — all of it collapses. The identity $\cos\frac{2\pi}{7}+\cos\frac{4\pi}{7}+\cos\frac{6\pi}{7} = -\frac{1}{2}$ took half a page of telescoping in the Trigonometry chapter; here it will take three lines, because the roots of unity sum to zero and you take the real part.

There is a second, quieter payoff. Complex numbers finish the polynomial theory the Algebra chapter had to leave open. "How many roots does this cubic have?" has an unsatisfying answer over $\mathbb{R}$ and a clean one over $\mathbb{C}$: exactly three, always, counted with multiplicity. Vieta's formulas then apply to *every* polynomial rather than only the cooperative ones.

The chapter is short because the contest's demands are narrow. You need the arithmetic, polar form, De Moivre, roots of unity, and the rotation picture. That is nearly all of it.

---

## Foundations

### Construction

\begin{definition}
A \emph{complex number} is an expression $z = a+bi$ with $a,b\in\mathbb{R}$ and $i$ a symbol satisfying $i^2 = -1$. We call $a = \operatorname{Re}z$ and $b = \operatorname{Im}z$. Addition and multiplication are defined by
$$(a+bi)+(c+di) = (a+c)+(b+d)i, \qquad (a+bi)(c+di) = (ac-bd)+(ad+bc)i.$$
\end{definition}

The multiplication rule is not an extra axiom — it is forced. Expand $(a+bi)(c+di)$ by the distributive law and replace $i^2$ by $-1$:
$$ac + adi + bci + bd\,i^2 = (ac-bd)+(ad+bc)i.$$
So $\mathbb{C}$ is what you get by insisting that $\mathbb{R}$ keep its arithmetic laws while a square root of $-1$ is adjoined. Nothing is being smuggled in.

\begin{definition}
The \emph{conjugate} of $z = a+bi$ is $\bar z = a-bi$. The \emph{modulus} is $|z| = \sqrt{a^2+b^2}$.
\end{definition}

\begin{theorem}[Fundamental properties of the conjugate]
$$\overline{z+w} = \bar z+\bar w, \qquad \overline{zw} = \bar z\,\bar w, \qquad z\bar z = |z|^2, \qquad z\in\mathbb{R} \iff z = \bar z.$$
\end{theorem}

\begin{proof}
The first is immediate from the definition of addition.

For the second, write $z = a+bi$, $w = c+di$. Then $\overline{zw} = (ac-bd)-(ad+bc)i$, while
$$\bar z\bar w = (a-bi)(c-di) = (ac-bd)+(-ad-bc)i,$$
which is the same.

Third: $z\bar z = (a+bi)(a-bi) = a^2 - (bi)^2 = a^2+b^2 = |z|^2$.

Fourth: $z = \bar z$ says $bi = -bi$, i.e. $b = 0$.
\end{proof}

The third identity is the workhorse. **It converts a modulus — which involves a square root — into a product**, and products are what algebra can handle. Every division of complex numbers is this identity in disguise.

\begin{corollary}[Division]
For $w \ne 0$, $\displaystyle \frac{z}{w} = \frac{z\bar w}{|w|^2}$.
\end{corollary}

\begin{proof}
Multiply numerator and denominator by $\bar w$ and use $w\bar w = |w|^2$, which is a positive real.
\end{proof}

\begin{theorem}[Multiplicativity of the modulus]
$|zw| = |z||w|$.
\end{theorem}

\begin{proof}
$|zw|^2 = zw\overline{zw} = zw\bar z\bar w = (z\bar z)(w\bar w) = |z|^2|w|^2$, using commutativity. Take non-negative square roots.
\end{proof}

### The plane

Identify $z = a+bi$ with the point $(a,b)$. Then $|z|$ is the distance from the origin, $\bar z$ is the reflection across the real axis, and addition is vector addition. **Every complex number is a point, and every complex equation is a locus.** That translation is the source of most of the chapter's power.

\begin{proposition}[Distance]
$|z-w|$ is the distance between the points $z$ and $w$.
\end{proposition}

\begin{proof}
$z - w = (a-c)+(b-d)i$, whose modulus is $\sqrt{(a-c)^2+(b-d)^2}$ — the distance formula.
\end{proof}

So $|z - 3| = 2$ is a circle of radius 2 centred at 3, and $|z-a| = |z-b|$ is the perpendicular bisector of the segment joining $a$ and $b$. Circle and line problems from the Geometry chapter transfer verbatim.

---

## Modulus, Conjugate, and the Algebra of $\mathbb{C}$

\begin{trigger}
$i$ appearing in an expression. A fraction with a complex denominator. $|z|$. "Find the real part." A locus condition like $|z-1| = |z+2|$.
\end{trigger}

### Theory

\begin{proposition}[Powers of $i$ cycle with period 4]
$$i^1 = i,\quad i^2 = -1,\quad i^3 = -i,\quad i^4 = 1,$$
and hence $i^n$ depends only on $n \bmod 4$.
\end{proposition}

\begin{proof}
$i^4 = (i^2)^2 = (-1)^2 = 1$, so $i^{n+4} = i^n\cdot i^4 = i^n$. The four listed values follow by direct computation.
\end{proof}

This is **cyclicity of powers from the Number Theory chapter**, with modulus 4. To compute $i^{2026}$, reduce $2026 \bmod 4 = 2$, giving $-1$. Identical machinery, different setting.

\begin{proposition}[Rationalizing]
To simplify $\frac{z}{w}$, multiply above and below by $\bar w$.
\end{proposition}

\begin{proof}
The corollary in the foundations chapter.
\end{proof}

\begin{proposition}[Common loci]
$|z - c| = r$ is the circle of radius $r$ centred at $c$. $|z-a| = |z-b|$ is the perpendicular bisector of $ab$. $\operatorname{Re}z = k$ is a vertical line.
\end{proposition}

\begin{proof}
Each restates a geometric definition using $|z-w| = \operatorname{dist}(z,w)$.
\end{proof}

### Worked examples

\begin{example}
\emph{Compute $i^{2026}$.}

$2026 = 4\cdot506+2$, so $i^{2026} = i^2 = -1$.
\end{example}

\begin{example}
\emph{Simplify $\dfrac{3+2i}{1-i}$.}

Multiply by $\frac{1+i}{1+i}$:
$$\frac{(3+2i)(1+i)}{(1-i)(1+i)} = \frac{3+3i+2i+2i^2}{1+1} = \frac{1+5i}{2} = \frac{1}{2} + \frac{5}{2} i.$$
\end{example}

\begin{example}
\emph{If $|z| = 5$ and $z + \bar z = 6$, find $z$.}

$z+\bar z = 2\operatorname{Re}z = 6$, so $\operatorname{Re}z = 3$. Then $|z|^2 = 9 + (\operatorname{Im}z)^2 = 25$, giving $\operatorname{Im}z = \pm4$.
$$z = 3+4i \quad\text{or}\quad z = 3-4i.$$
\end{example}

\begin{example}
\emph{Describe the set of $z$ with $|z-1| = |z+i|$, and find where it meets the real axis.}

It is the perpendicular bisector of the segment from $1$ to $-i$, i.e. from $(1,0)$ to $(0,-1)$.

Algebraically, with $z = x+yi$: $(x-1)^2+y^2 = x^2+(y+1)^2$, which simplifies to $-2x+1 = 2y+1$, i.e. $y = -x$.

It meets the real axis at the origin. And indeed the midpoint of $(1,0)$ and $(0,-1)$ is $\left(\frac{1}{2},-\frac{1}{2}\right)$, which lies on $y=-x$ \checkmark
\end{example}

### Isomorphs

1. Compute $i^{2027}+i^{2028}$.
2. Simplify $\dfrac{2-i}{3+i}$.
3. If $|z|=13$ and $\operatorname{Re}z = 5$, find the possible $z$.
4. Describe $\{z : |z-2| = |z-2i|\}$.
5. Compute $(1+i)^2$ and $(1+i)^4$. Use them to find $(1+i)^{20}$.
6. If $z\bar z + z + \bar z = 3$, describe the locus. (Complete the square.)
7. Find $|3+4i|$.
8. Simplify $\frac{1+i}{1-i}$.
9. Find $|(1+i)^{10}|$.
10. If $z=2-3i$, find $z\bar z$.
11. Find all $z$ with $z^2=-9$.
12. Find $|z|$ where $z=\frac{3+4i}{1-2i}$.
13. Simplify $i^{2024}$.
14. Find $\left|\frac{1+2i}{3-i}\right|$.
15. If $|z|=1$, prove $\frac{1}{z}=\bar z$, and verify for $z=\frac{3+4i}{5}$.
16. Find the real part of $(2+i)^3$.
17. Find $z$ satisfying $z+2\bar z=9-3i$.
18. Find $|2-i|^4$.
19. Simplify $(1+i)^2$.
20. Describe all $z$ with $|z|=|z-2|$.
21. Simplify $\frac{1}{i}$.
22. If $z=1+i$, find $z^4$.
23. Find the imaginary part of $\frac{1}{2+3i}$.
24. If $|z_1|=3$ and $|z_2|=4$, find $|z_1z_2|$.
25. Solve $z^2+2z+5=0$.
26. Find $\overline{(1+2i)(3-i)}$.
27. If $|z|=2$ and $|z-1|=2$, find $|z+1|$.
28. Find all $z$ with $z^2 = \overline{z}$, and state how many there are.
29. Compute $\left|\dfrac{(3+4i)^2}{(1-i)^3}\right|$.
30. If $z+\frac{1}{z} = 1$, find $z^{2025}+\dfrac{1}{z^{2025}}$.
31. Find the number of ordered pairs of reals $(a,b)$ with $(a+bi)^2 = 3+4i$.

**Confusable with.** *Cyclicity of Powers*. Powers of $i$ cycle mod 4 for the same reason units digits cycle mod 4 — it is the order of an element. If you understood one, you already understand the other.

---

## Polar Form and De Moivre

\begin{trigger}
A large power of a complex number: $(1+i)^{20}$. A rotation. An angle attached to a complex number. Anything where expanding by the binomial theorem would be insane.
\end{trigger}

### Theory

\begin{theorem}[Polar form]
Every non-zero $z$ can be written
$$z = r(\cos\theta+i\sin\theta), \qquad r = |z| > 0,$$
where $\theta$ is determined modulo $2\pi$ and called the argument.
\end{theorem}

\begin{definition}[The $\operatorname{cis}$ abbreviation]
Write $\operatorname{cis}\theta$ for $\cos\theta + i\sin\theta$ — the name is simply the initials of \emph{cosine}, \emph{i}, \emph{sine}. So the polar form reads $z = r\operatorname{cis}\theta$, and $\operatorname{cis}$ is not a function with independent content: it is an abbreviation, used here only because $\cos\theta+i\sin\theta$ appears too often to write out.
\end{definition}

\begin{proof}
Write $z = a+bi$ and set $r = |z| = \sqrt{a^2+b^2}$. Then $\left(\frac{a}{r}\right)^2+\left(\frac{b}{r}\right)^2 = 1$, so $\left(\frac{a}{r},\frac{b}{r}\right)$ lies on the unit circle and is therefore $(\cos\theta,\sin\theta)$ for some $\theta$, unique modulo $2\pi$, by the unit-circle definition from the Trigonometry chapter.
\end{proof}

\begin{theorem}[Multiplication in polar form]
If $z = r(\cos\alpha+i\sin\alpha)$ and $w = s(\cos\beta+i\sin\beta)$, then
$$zw = rs\left(\cos(\alpha+\beta)+i\sin(\alpha+\beta)\right).$$
\end{theorem}

\begin{proof}
Multiply out:
$$zw = rs\left[(\cos\alpha\cos\beta - \sin\alpha\sin\beta) + i(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\right].$$
The two brackets are exactly the angle-addition formulas for $\cos(\alpha+\beta)$ and $\sin(\alpha+\beta)$.
\end{proof}

**Stop and look at what just happened.** The angle-addition formulas — which took a page of unit-circle geometry to prove — are precisely the statement that complex multiplication adds arguments. The two facts are the same fact. This is the deepest connection in the AMC 12 syllabus, and it is why the two new chapters belong next to each other.

**Multiply moduli, add arguments.** That sentence is the whole theorem, and it is the sentence to retrieve.

\begin{theorem}[De Moivre]
For every integer $n$,
$$\left(\cos\theta+i\sin\theta\right)^n = \cos n\theta + i\sin n\theta.$$
\end{theorem}

\begin{proof}
For $n\ge0$, induct. Base $n=0$: both sides are 1. Step: assuming the claim for $n$,
$$(\cos\theta+i\sin\theta)^{n+1} = (\cos n\theta+i\sin n\theta)(\cos\theta+i\sin\theta) = \cos(n+1)\theta + i\sin(n+1)\theta$$
by the multiplication theorem.

For $n<0$: note $(\cos\theta+i\sin\theta)(\cos\theta - i\sin\theta) = \cos^2\theta+\sin^2\theta = 1$, so the inverse of $\cos\theta+i\sin\theta$ is $\cos(-\theta)+i\sin(-\theta)$. Apply the positive case to $-n$.
\end{proof}

\begin{corollary}[Multiple-angle formulas for free]
Expanding $(\cos\theta+i\sin\theta)^n$ by the binomial theorem and comparing real and imaginary parts yields formulas for $\cos n\theta$ and $\sin n\theta$.
\end{corollary}

\begin{proof}
Both sides of De Moivre are complex numbers; two complex numbers are equal exactly when their real and imaginary parts agree.
\end{proof}

For $n=3$: $(\cos\theta+i\sin\theta)^3 = \cos^3\theta + 3i\cos^2\theta\sin\theta - 3\cos\theta\sin^2\theta - i\sin^3\theta$. Comparing real parts, $\cos3\theta = \cos^3\theta - 3\cos\theta\sin^2\theta = 4\cos^3\theta - 3\cos\theta$. That derivation is faster than the trigonometric one, and it never had to be memorized.

### Worked examples

\begin{example}
\emph{Write $1+i$ in polar form.}

$|1+i| = \sqrt{2}$, and $(1,1)$ is at angle $45^\circ$:
$$1+i = \sqrt{2}\left(\cos45^\circ+i\sin45^\circ\right).$$
\end{example}

\begin{example}
\emph{Compute $(1+i)^{20}$.}

By De Moivre,
$$(1+i)^{20} = \left(\sqrt{2}\right)^{20}\left(\cos(20\cdot45^\circ) + i\sin(20\cdot45^\circ)\right) = 2^{10}\left(\cos900^\circ+i\sin900^\circ\right).$$
$900^\circ = 2\cdot360^\circ+180^\circ$, so $\cos900^\circ = -1$ and $\sin900^\circ = 0$:
$$(1+i)^{20} = -1024.$$
Sanity check without De Moivre: $(1+i)^2 = 2i$, so $(1+i)^{20} = (2i)^{10} = 2^{10}i^{10} = 1024\cdot i^2 = -1024$ \checkmark
\end{example}

\begin{example}
\emph{Compute $\left(\frac{1+i\sqrt{3}}{2}\right)^{6}$.}

The modulus is $\sqrt{\frac{1}{4}+\frac{3}{4}} = 1$ and the argument is $60^\circ$. So the number is $\cos60^\circ+i\sin60^\circ$, and
$$\left(\cos60^\circ+i\sin60^\circ\right)^6 = \cos360^\circ+i\sin360^\circ = 1.$$
\end{example}

\begin{example}
\emph{Find all $z$ with $z^3 = 8i$.}

Write $8i = 8(\cos90^\circ+i\sin90^\circ)$. A cube root has modulus $8^{1/3} = 2$ and argument $\frac{90^\circ+360^\circ k}{3} = 30^\circ+120^\circ k$ for $k=0,1,2$:
$$z = 2(\cos30^\circ+i\sin30^\circ) = \sqrt{3}+i,$$
$$z = 2(\cos150^\circ+i\sin150^\circ) = -\sqrt{3}+i,$$
$$z = 2(\cos270^\circ+i\sin270^\circ) = -2i.$$
Check the first: $(\sqrt{3}+i)^3$. We have $(\sqrt{3}+i)^2 = 3+2\sqrt{3} i - 1 = 2+2\sqrt{3}i$, and $(2+2\sqrt{3}i)(\sqrt{3}+i) = 2\sqrt{3}+2i+6i+2\sqrt{3}i^2 = 2\sqrt{3} - 2\sqrt{3} + 8i = 8i$ \checkmark

\textbf{The $+360^\circ k$ is where the other roots live.} A student who divides the argument once and stops finds one root of three. Every $n$-th root problem has exactly $n$ answers.
\end{example}

### Isomorphs

1. Write $-1+i\sqrt{3}$ in polar form.
2. Compute $(1-i)^{16}$.
3. Compute $\left(\frac{\sqrt{3}+i}{2}\right)^{12}$.
4. Find all $z$ with $z^4 = -4$.
5. Use De Moivre to derive $\sin3\theta$ in terms of $\sin\theta$.
6. Compute $(1+i)^{2026}$.
7. Write $1+i$ in polar form.
8. Find $(1+i)^{20}$.
9. Find $\left(\frac{1+i\sqrt{3}}{2}\right)^{6}$.
10. Find all cube roots of 8.
11. Find $(\sqrt{3}+i)^{12}$.
12. Find the argument of $-1+i$.
13. Find $(2\operatorname{cis}30^\circ)^3$.
14. Find all fourth roots of $-4$.
15. Find $(1-i)^8$.
16. Give the modulus and argument of $-2i$.
17. Find $\left(\operatorname{cis}\tfrac{\pi}{5}\right)^{10}$.
18. Use De Moivre to express $\cos3\theta$ in terms of $\cos\theta$.
19. Find $(1+i\sqrt{3})^{5}$.
20. Find the three cube roots of $-27$.
21. Find $|(3+4i)^{10}|$.
22. Find $\left(\frac{\sqrt{2}}{2}+\frac{\sqrt{2}}{2}i\right)^{8}$.
23. Use De Moivre to express $\sin3\theta$ in terms of $\sin\theta$.
24. Find the two square roots of $i$.
25. Find $(2+2i)^6$.
26. Find the smallest positive integer $n$ for which $(1+i)^n$ is real.
27. Write $(1+i)^{10}$ in the form $a+bi$.
28. Find the real part of $(1+i\sqrt{3})^{12}$.
29. Compute $\left(\dfrac{1+i}{1-i}\right)^{2026}$.
30. If $z=2\operatorname{cis}40^\circ$, find $z^3$ in the form $r\operatorname{cis}\theta$ with $0\le\theta<360^\circ$.
31. Find the smallest positive integer $n$ with $(\sqrt{3}+i)^n$ real.

**Confusable with.** *The Binomial Theorem and Coefficient Extraction*. You *could* expand $(1+i)^{20}$ binomially. De Moivre exists so you never do. If the exponent exceeds about 3, go polar.

---

## Roots of Unity

\begin{trigger}
$z^n = 1$. A sum like $1+\omega+\omega^2+\cdots$. Regular polygons inscribed in a circle. $\cos\frac{2\pi}{n}$ appearing in a sum.
\end{trigger}

### Theory

\begin{definition}
The $n$-th roots of unity are the solutions of $z^n = 1$.
\end{definition}

\begin{theorem}
There are exactly $n$ of them, namely
$$\omega_k = \cos\frac{2\pi k}{n} + i\sin\frac{2\pi k}{n}, \qquad k = 0,1,\dots,n-1,$$
and they are the vertices of a regular $n$-gon inscribed in the unit circle, one vertex at 1.
\end{theorem}

\begin{proof}
If $z^n=1$ then $|z|^n = |z^n| = 1$, and since $|z|>0$ is real, $|z|=1$. So $z = \cos\theta+i\sin\theta$, and by De Moivre $z^n = \cos n\theta + i\sin n\theta = 1$ requires $n\theta \equiv 0 \pmod{2\pi}$, i.e. $\theta = \frac{2\pi k}{n}$. Distinct values in $[0,2\pi)$ arise exactly for $k = 0,\dots,n-1$.

These points are equally spaced by angle $\frac{2\pi}{n}$ on the unit circle, which is the definition of a regular $n$-gon's vertices.
\end{proof}

\begin{theorem}[The roots of unity sum to zero]
For $n\ge2$,
$$\sum_{k=0}^{n-1}\omega_k = 0.$$
\end{theorem}

\begin{proof}
Let $\omega = \omega_1 \ne 1$. Then $\omega_k = \omega^k$ by De Moivre, so the sum is a geometric series:
$$\sum_{k=0}^{n-1}\omega^k = \frac{\omega^n - 1}{\omega - 1} = \frac{1-1}{\omega-1} = 0,$$
using $\omega^n = 1$ and $\omega \ne 1$.
\end{proof}

A second proof, worth giving because it explains rather than verifies: the roots are the vertices of a regular polygon centred at the origin, so their centroid is the origin, so their sum is zero. **Symmetry, not computation** — the instinct from the Counting chapter.

\begin{corollary}[Vieta, instantly]
$z^n - 1 = \prod_{k=0}^{n-1}(z-\omega_k)$, so the sum of the roots is $0$ (for $n \ge 2$) and their product is $(-1)^{n+1}$.
\end{corollary}

\begin{proof}
The polynomial $z^n-1$ has the $n$ distinct roots $\omega_k$ and leading coefficient 1, so it factors as claimed. Now apply Vieta's formulas from the Algebra chapter: the coefficient of $z^{n-1}$ is 0, and the constant term is $-1$.
\end{proof}

\begin{corollary}[Real-part sums]
$$\sum_{k=0}^{n-1}\cos\frac{2\pi k}{n} = 0 \qquad\text{and}\qquad \sum_{k=0}^{n-1}\sin\frac{2\pi k}{n} = 0.$$
\end{corollary}

\begin{proof}
Take real and imaginary parts of the previous theorem.
\end{proof}

**This is the archetype's payload.** Any sum of cosines at equally spaced angles is the real part of a sum of roots of unity, and therefore almost always zero or something trivially close to it. Compare the half-page telescoping proof in the Trigonometry chapter.

### Worked examples

\begin{example}
\emph{Find all solutions of $z^4 = 1$.}

$z = \cos\frac{2\pi k}{4}+i\sin\frac{2\pi k}{4}$ for $k=0,1,2,3$: namely $1, i, -1, -i$. Their sum is 0 \checkmark
\end{example}

\begin{example}
\emph{Compute $\cos\frac{2\pi}{7}+\cos\frac{4\pi}{7}+\cos\frac{6\pi}{7}$.}

The seventh roots of unity sum to 0:
$$1 + \sum_{k=1}^{6}\left(\cos\tfrac{2\pi k}{7} + i\sin\tfrac{2\pi k}{7}\right) = 0.$$
Taking real parts, $\sum_{k=1}^{6}\cos\frac{2\pi k}{7} = -1$. Now pair $k$ with $7-k$: $\cos\frac{2\pi(7-k)}{7} = \cos\left(2\pi - \frac{2\pi k}{7}\right) = \cos\frac{2\pi k}{7}$. So the six terms are the three we want, each counted twice:
$$2\left(\cos\tfrac{2\pi}{7}+\cos\tfrac{4\pi}{7}+\cos\tfrac{6\pi}{7}\right) = -1 \implies \text{sum} = -\tfrac{1}{2}.$$

Three lines. The Trigonometry chapter needed a conjured multiplier and a telescoping cascade for the same result. \textbf{When equally spaced angles appear, reach for roots of unity.}
\end{example}

\begin{example}
\emph{If $\omega \ne 1$ satisfies $\omega^3 = 1$, compute $(1+\omega)(1+\omega^2)$.}

Since $1+\omega+\omega^2 = 0$, we have $1+\omega = -\omega^2$ and $1+\omega^2 = -\omega$. So
$$(1+\omega)(1+\omega^2) = \omega^3 = 1.$$
\end{example}

\begin{example}
\emph{Compute $\displaystyle\prod_{k=1}^{6}\left(2 - \omega_k\right)$ where $\omega_k$ are the non-trivial 7th roots of unity.}

We know $z^7 - 1 = \prod_{k=0}^{6}(z-\omega_k) = (z-1)\prod_{k=1}^{6}(z-\omega_k)$. So
$$\prod_{k=1}^{6}(z-\omega_k) = \frac{z^7-1}{z-1} = 1+z+\cdots+z^6.$$
Evaluate at $z=2$:
$$\prod_{k=1}^{6}(2-\omega_k) = 1+2+4+\cdots+64 = 127.$$
\textbf{Evaluating a factored polynomial at a point} is the move — the product was never computed factor by factor. That is the factor-theorem instinct from the Algebra chapter.
\end{example}

### Isomorphs

1. Find all solutions of $z^6=1$.
2. Compute $\cos\frac{2\pi}{5}+\cos\frac{4\pi}{5}+\cos\frac{6\pi}{5}+\cos\frac{8\pi}{5}$.
3. If $\omega\ne1$ and $\omega^3=1$, compute $\omega^{2026}+\omega^{2027}$.
4. Compute $\prod_{k=1}^{4}(3-\omega_k)$ for the non-trivial 5th roots of unity.
5. If $\omega \ne 1$ and $\omega^5 = 1$, compute $(1-\omega)(1-\omega^2)(1-\omega^3)(1-\omega^4)$.
6. Show that $1+\omega+\omega^2+\cdots+\omega^{n-1} = 0$ for any primitive $n$-th root of unity.
7. Let $\omega\ne1$ satisfy $\omega^3=1$. Find $1+\omega+\omega^2$.
8. Find $\omega^{2024}$ where $\omega=e^{2\pi i/3}$.
9. Evaluate $\sum_{k=0}^{6}e^{2\pi ik/7}$.
10. Find the sum of the 10th roots of unity.
11. Find the product of the 10th roots of unity.
12. How many $z$ satisfy $z^{12}=1$ and $z^4\ne1$?
13. Find the sum of the primitive 6th roots of unity.
14. Let $\omega=e^{2\pi i/5}$. Evaluate $(1-\omega)(1-\omega^2)(1-\omega^3)(1-\omega^4)$.
15. Find all $z$ with $z^6=1$ and $\operatorname{Im}(z)>0$.
16. Evaluate $\sum_{k=0}^{5}\omega^{2k}$ where $\omega=e^{2\pi i/6}$.
17. Find the number of solutions to $z^{20}=1$ with $z^5=1$.
18. If $\omega^3=1$, $\omega\ne1$, evaluate $(1+\omega)(1+\omega^2)$.
19. Find $\sum_{k=1}^{6}\left(e^{2\pi ik/7}\right)^2$.
20. Factor $z^4+z^3+z^2+z+1$ over $\mathbb{C}$ --- what are its roots?
21. Evaluate $\prod_{k=1}^{n-1}\left(1-e^{2\pi ik/n}\right)$ for $n=7$.
22. If $\omega^3=1$, $\omega\ne1$, find $\omega^{100}+\omega^{200}$.
23. How many 24th roots of unity are also 18th roots of unity?
24. Find the sum of all $z$ with $z^8=1$ and $z^2\ne1$.
25. If $\omega=e^{2\pi i/7}$, evaluate $\omega+\omega^2+\omega^4$ plus its conjugate.
26. Find the smallest $n>0$ with $\left(\frac{-1+i\sqrt{3}}{2}\right)^n=1$.
27. Let $\omega=e^{2\pi i/7}$. Compute $\displaystyle\sum_{k=0}^{6}\omega^{2k}$.
28. Let $\omega=e^{2\pi i/5}$. Evaluate $\displaystyle\prod_{k=1}^{4}(1-\omega^k)$.
29. Find $\displaystyle\sum_{k=0}^{5}(1+\zeta^k)$ where $\zeta=e^{2\pi i/6}$.
30. How many 12th roots of unity are also primitive 4th roots of unity?
31. Let $\omega=e^{2\pi i/9}$. Compute $\displaystyle\sum_{k=0}^{8}\omega^{3k}$.

**Confusable with.** *Geometric Sequences and Infinite Series*. The sum of the roots of unity *is* a geometric series — that was the proof. The novelty is only that the ratio is complex.

---

## Complex Multiplication as Rotation

\begin{trigger}
A rotation in the plane. A regular polygon's vertices. "The point is rotated $90^\circ$ about..." An equilateral triangle with two vertices known.
\end{trigger}

### Theory

\begin{theorem}[Rotation]
Multiplication by $\cos\theta+i\sin\theta$ rotates the plane counterclockwise by $\theta$ about the origin.
\end{theorem}

\begin{proof}
By the multiplication theorem, multiplying $z$ by a number of modulus 1 and argument $\theta$ preserves $|z|$ and increases $\arg z$ by $\theta$. A map preserving distance from the origin and adding a constant to every argument is exactly rotation about the origin.
\end{proof}

\begin{corollary}[Rotation about an arbitrary point]
Rotation by $\theta$ about the point $c$ is
$$z \longmapsto c + (z-c)\left(\cos\theta+i\sin\theta\right).$$
\end{corollary}

\begin{proof}
Translate $c$ to the origin ($z\mapsto z-c$), rotate, translate back.
\end{proof}

**This is the formula the archetype is for.** Rotation problems in coordinate geometry are miserable with rotation matrices and trivial with this. Multiplication by $i$ alone is a $90^\circ$ rotation, which handles most contest cases with no trigonometry at all.

\begin{proposition}[Equilateral triangles]
Points $a, b, c$ form an equilateral triangle if and only if $c$ is obtained by rotating $b$ about $a$ by $\pm60^\circ$:
$$c = a + (b-a)\left(\cos60^\circ\pm i\sin60^\circ\right) = a+(b-a)\left(\tfrac{1}{2}\pm\tfrac{\sqrt{3}}{2}i\right).$$
\end{proposition}

\begin{proof}
Rotation preserves length, so $|c-a| = |b-a|$, and the angle at $a$ is $60^\circ$ by construction. A triangle with two equal sides meeting at $60^\circ$ is equilateral. Conversely, in an equilateral triangle $c$ is at distance $|b-a|$ from $a$ at angle $\pm60^\circ$ from $b$.
\end{proof}

\begin{proposition}[Regular polygons]
The vertices of a regular $n$-gon centred at $c$ with one vertex at $v$ are
$$c + (v-c)\,\omega^k, \qquad k=0,\dots,n-1,$$
where $\omega = \cos\frac{2\pi}{n}+i\sin\frac{2\pi}{n}$.
\end{proposition}

\begin{proof}
Each successive vertex is the previous one rotated about the centre by $\frac{2\pi}{n}$, which by the corollary is multiplication by $\omega$ after translating $c$ to the origin.
\end{proof}

### Worked examples

\begin{example}
\emph{The point $(3,4)$ is rotated $90^\circ$ counterclockwise about the origin. Find its image.}

$z = 3+4i$; multiply by $i$:
$$iz = i(3+4i) = 3i - 4 = -4+3i \implies (-4,3).$$
\end{example}

\begin{example}
\emph{The point $(5,2)$ is rotated $90^\circ$ counterclockwise about the point $(1,1)$. Find its image.}

$z = 5+2i$, $c = 1+i$:
$$c + (z-c)i = (1+i) + (4+i)i = 1+i+4i-1 = 5i \implies (0,5).$$
Check by hand: the vector from $c$ to $z$ is $(4,1)$; rotating $90^\circ$ counterclockwise gives $(-1,4)$; adding to $(1,1)$ gives $(0,5)$ \checkmark
\end{example}

\begin{example}
\emph{Two vertices of an equilateral triangle are $0$ and $2$. Find the third.}

Rotate $2$ about $0$ by $60^\circ$:
$$c = 2\left(\tfrac{1}{2}+\tfrac{\sqrt{3}}{2}i\right) = 1+\sqrt{3} i \implies \left(1,\sqrt{3}\right).$$
The other choice, $-60^\circ$, gives $\left(1,-\sqrt{3}\right)$. Both are valid; a triangle has two possible third vertices.

Check: $|1+\sqrt{3}i| = \sqrt{1+3} = 2$ \checkmark and $|1+\sqrt{3}i - 2| = |-1+\sqrt{3}i| = 2$ \checkmark
\end{example}

\begin{example}
\emph{A square has consecutive vertices $A = 1+2i$ and $B = 4+3i$. Find the other two.}

Going counterclockwise, $C$ is obtained by rotating $A$ about $B$ by $-90^\circ$ — equivalently, $C = B + (B-A)i$:
$$C = (4+3i) + (3+i)i = 4+3i+3i-1 = 3+6i.$$
$$D = A + (B-A)i = (1+2i)+(3i-1) = 5i.$$
Check: $|AB| = |3+i| = \sqrt{10}$, $|BC| = |{-1}+3i| = \sqrt{10}$, $|CD| = |-3-i| = \sqrt{10}$, $|DA| = |1-3i| = \sqrt{10}$ \checkmark and the diagonals $|AC| = |2+4i| = \sqrt{20}$, $|BD| = |-4+2i| = \sqrt{20}$ \checkmark

Four vertices of a square from two, in two lines of arithmetic. The coordinate-geometry route is ten times longer.
\end{example}

### Isomorphs

1. Rotate $(1,0)$ by $90^\circ$ counterclockwise about the origin.
2. Rotate $(4,1)$ by $90^\circ$ counterclockwise about $(2,2)$.
3. Two vertices of an equilateral triangle are $0$ and $1+i$. Find both possible third vertices.
4. A square has consecutive vertices $0$ and $2+i$. Find the other two.
5. Rotate $(2,0)$ by $60^\circ$ counterclockwise about the origin.
6. Show that the centroid of the vertices of a regular $n$-gon is its centre.
7. The point $3+4i$ is rotated $90^\circ$ counterclockwise about the origin. Find the image.
8. Rotate $1+i$ by $45^\circ$ counterclockwise about the origin.
9. The point $2+3i$ is rotated $180^\circ$ about the origin. Find the image.
10. Rotate $5$ by $90^\circ$ about the point $1+i$. Find the image.
11. Rotate $4+2i$ by $90^\circ$ counterclockwise about $1+i$.
12. An equilateral triangle has vertices $0$, $z$ and $w$. If $z=1$, find both possible $w$.
13. Multiply $2+i$ by $i$. Describe the geometric effect.
14. Find the image of $1$ under rotation by $120^\circ$ about the origin.
15. The complex number $z$ satisfies $|z|=2$ and $\arg z=\frac{\pi}{6}$. Find $iz$.
16. Square $1+i$ and describe the effect on modulus and argument.
17. A square has adjacent vertices $1+i$ and $4+i$. Find the other two, given the square lies above.
18. Rotate $i$ by $-90^\circ$ about the origin.
19. A $90^\circ$ rotation sends $0\mapsto2$ and $2\mapsto 2+2i$. Find its centre.
20. Find $(1+i)(1-i)$ and explain why the rotations cancel.
21. The vertices of an equilateral triangle are $0$, $3$, and $w$ with $\operatorname{Im}(w)>0$. Find $w$.
22. Rotate $2i$ by $30^\circ$ counterclockwise about the origin.
23. Find the image of $3+4i$ under a $270^\circ$ counterclockwise rotation about the origin.
24. If $z$ is rotated $60^\circ$ six times about the origin, what is the result?
25. A regular hexagon has centre 0 and one vertex at 2. Find the vertex adjacent to it, counterclockwise.
26. Multiply $3$ by $\operatorname{cis}90^\circ$ twice. What is the result, and why?
27. The point $3+2i$ is rotated $90^\circ$ counterclockwise about $1+i$. Find its image.
28. Rotate $5+i$ by $60^\circ$ counterclockwise about the origin; give the exact image.
29. An equilateral triangle has two vertices at $0$ and $6$. Find the third vertex with positive imaginary part.
30. The square $ABCD$ has center $3+3i$ and vertex $A=1+i$. Find the vertex $B$ obtained by rotating $A$ about the center by $+90^\circ$.
31. A regular hexagon is centered at the origin with one vertex at $2$. Find the vertex adjacent to it (counterclockwise).

**Confusable with.** *Transformations and the Reflection Trick*. Both handle plane motions. Reflections are *not* complex multiplication — they involve conjugation, since $z\mapsto\bar z$ reflects across the real axis. Rotations multiply; reflections conjugate.

---

## Real Polynomials and Conjugate Root Pairs

\begin{trigger}
A polynomial with real coefficients and a complex root given. "One root is $2+3i$; find the others." A cubic with only one real root.
\end{trigger}

### Theory

\begin{theorem}[Conjugate Root Theorem]
If $P$ has real coefficients and $P(z) = 0$, then $P(\bar z) = 0$.
\end{theorem}

\begin{proof}
Write $P(x) = \sum a_k x^k$ with every $a_k\in\mathbb{R}$. Then
$$P(\bar z) = \sum a_k \bar z^{\,k} = \sum \overline{a_k}\,\overline{z^k} = \overline{\sum a_k z^k} = \overline{P(z)} = \bar 0 = 0,$$
using $\overline{a_k} = a_k$ (real), multiplicativity and additivity of conjugation.
\end{proof}

**Complex roots of real polynomials come in pairs.** Two consequences worth having automatic:

\begin{corollary}
A real polynomial of odd degree has at least one real root.
\end{corollary}

\begin{proof}
By the Fundamental Theorem of Algebra it has $\deg P$ roots with multiplicity. The non-real ones pair off, contributing an even count. An odd total therefore leaves at least one real root.
\end{proof}

\begin{corollary}
If $z = a+bi$ with $b\ne0$ is a root of a real polynomial $P$, then $x^2 - 2ax + (a^2+b^2)$ divides $P$.
\end{corollary}

\begin{proof}
Both $z$ and $\bar z$ are roots, so $(x-z)(x-\bar z)$ divides $P$ by the factor theorem. Expand:
$$(x-z)(x-\bar z) = x^2 - (z+\bar z)x + z\bar z = x^2 - 2ax + |z|^2,$$
which has real coefficients.
\end{proof}

That quadratic is the useful object: it lets you divide a complex root out of a real polynomial without ever doing complex arithmetic.

\begin{theorem}[Fundamental Theorem of Algebra]
Every non-constant polynomial with complex coefficients has a complex root; hence a degree-$n$ polynomial has exactly $n$ roots with multiplicity.
\end{theorem}

\begin{proof}
This is the one theorem in the book whose proof cannot be made self-contained, and it is worth being precise about why rather than waving at "machinery". The argument below is d'Alembert's, and it is elementary except for a single imported fact, stated here as a lemma and not proved.

\begin{lemma}[Extreme Value Theorem — quoted, not proved]
A continuous real-valued function on a closed bounded subset of the plane attains a minimum value there.
\end{lemma}

Let $p(z) = a_nz^n+\cdots+a_0$ with $n\ge1$ and $a_n \ne 0$.

\emph{Step 1: the minimum exists.} For $|z| = R$ large, the leading term dominates: dividing by $z^n$,
$$|p(z)| \ \ge\ |z|^n\left(|a_n| - \frac{|a_{n-1}|}{|z|} - \cdots - \frac{|a_0|}{|z|^n}\right),$$
and the bracket tends to $|a_n|>0$, so $|p(z)| \to \infty$ as $|z|\to\infty$. Choose $R$ with $|p(z)| > |p(0)|$ whenever $|z| > R$. On the closed disc $|z|\le R$ the function $|p|$ is continuous, so by the lemma it attains a minimum at some $z_0$ — and by the choice of $R$ that minimum is global over all of $\mathbb{C}$.

\emph{Step 2: a nonzero minimum is impossible.} Suppose $p(z_0)\ne0$. Replacing $p(z)$ by $p(z+z_0)$ we may assume $z_0=0$, so $c_0 = p(0)\ne0$. Write
$$p(z) = c_0 + c_kz^k + c_{k+1}z^{k+1}+\cdots+c_nz^n,$$
where $c_k$ is the first nonzero coefficient after $c_0$; such a $k \ge 1$ exists because $p$ is non-constant.

Here is where the chapter's own machinery does the work. \textbf{Every complex number has a $k$-th root} — by De Moivre, $\rho^{1/k}\operatorname{cis}\frac{\theta}{k}$ is one for $\rho\operatorname{cis}\theta$. So choose $w$ with
$$w^k = -\frac{c_0}{c_k}.$$
Now walk from the origin in the direction of $w$: for small $t>0$ put $z = tw$. Then $c_kt^kw^k = -c_0t^k$, so
$$p(tw) = c_0\left(1-t^k\right) + \underbrace{c_{k+1}t^{k+1}w^{k+1}+\cdots+c_nt^nw^n}_{\text{call it } E(t)}.$$
Every term of $E(t)$ carries at least $t^{k+1}$, so there is a constant $C$ with $|E(t)| \le Ct^{k+1}$ for $0<t\le1$. Taking absolute values and using the triangle inequality, for $0<t<1$,
$$|p(tw)| \ \le\ |c_0|\left(1-t^k\right) + Ct^{k+1} \ =\ |c_0| - t^k\left(|c_0| - Ct\right).$$
Choose $t$ small enough that $Ct < |c_0|$. Then the bracket is positive and $|p(tw)| < |c_0| = |p(0)|$ — contradicting minimality.

So $p(z_0)=0$. Dividing by $z-z_0$ and inducting on the degree gives exactly $n$ roots with multiplicity.
\end{proof}

**What was actually assumed, and why it cannot be avoided.** The proof is honest arithmetic except for the Extreme Value Theorem, and no rearrangement removes that debt. The reason is structural rather than a failure of ingenuity: **the theorem is false over $\mathbb{Q}[i]$**, where $x^2-2$ has no root, and $\mathbb{Q}[i]$ satisfies every *algebraic* law that $\mathbb{C}$ does. What separates them is that $\mathbb{R}$ is complete and $\mathbb{Q}$ is not. So completeness must enter every proof somewhere, and it enters this one through the Extreme Value Theorem. Gauss's proofs hide it in a topological claim about curves crossing; the complex-analysis proof hides it in Liouville's theorem; the Galois-theoretic proof still needs the Intermediate Value Theorem to get real roots of odd-degree real polynomials. **There is no purely algebraic proof, because the statement is not purely algebraic.**

That is a strictly better position than quoting the whole theorem. The debt has gone from *"every non-constant complex polynomial has a root"* — deep, surprising, and doing enormous work in this chapter — down to *"a continuous function on a closed disc attains its minimum"*, which is believable on sight and is the one thing about the real numbers that this book cannot build.

### Worked examples

\begin{example}
\emph{A quadratic with real coefficients has root $3+4i$. Find it (monic).}

The other root is $3-4i$. Sum $=6$, product $= 9+16 = 25$:
$$x^2 - 6x+25.$$
\end{example}

\begin{example}
\emph{A cubic with real coefficients has roots $2$ and $1-i$. Find it (monic).}

The third root is $1+i$. The complex pair contributes $x^2-2x+2$:
$$(x-2)(x^2-2x+2) = x^3 - 4x^2+6x-4.$$
Check with Vieta: sum of roots $= 2+1-i+1+i = 4$ \checkmark matches $-(-4)$.
\end{example}

\begin{example}
\emph{$x^4 - 4x^3+ 8x^2 - 16x+16$ has $2i$ as a root. Factor it completely.}

Since coefficients are real, $-2i$ is also a root, so $x^2+4$ divides it. Divide:
$$x^4-4x^3+8x^2-16x+16 = (x^2+4)(x^2-4x+4) = (x^2+4)(x-2)^2.$$
Roots: $\pm2i$ and $2$ (twice). Four roots with multiplicity \checkmark
\end{example}

\begin{example}
\emph{$P$ is monic with real coefficients, degree 4, and roots include $1+2i$ and $3$. If $P(0) = 30$, find $P$.}

Roots: $1\pm2i$, $3$, and a fourth real root $r$. The complex pair gives $x^2-2x+5$, so
$$P(x) = (x^2-2x+5)(x-3)(x-r).$$
Then $P(0) = 5\cdot(-3)\cdot(-r) = 15r = 30$, so $r=2$:
$$P(x) = (x^2-2x+5)(x-3)(x-2) = x^4 - 7x^3+ 21x^2 - 37x+30.$$
Check: $P(0) = 30$ \checkmark
\end{example}

### Isomorphs

1. A monic quadratic with real coefficients has root $1-5i$. Find it.
2. A monic cubic with real coefficients has roots $-1$ and $2+i$. Find it.
3. $x^4+x^3-3x^2+ ax + b$ has $i$ as a root and real coefficients. Find $a$ and $b$.
4. Factor $x^4 - 2x^3+ 6x^2 - 2x + 5$ given that $i$ is a root.
5. A real cubic has exactly one real root. What can you say about the other two?
6. Explain why $x^3 - 1$ has one real and two non-real roots, and identify them.
7. A real cubic has roots $2$ and $1+i$. Find the third root.
8. Find the monic real quadratic with $3-2i$ as a root.
9. A real quartic has $i$ and $2+i$ among its roots. Find all four.
10. Can a real cubic have exactly two non-real roots? Justify.
11. Find the monic real quartic with roots $1\pm i$ and $2\pm i$.
12. If $x^3+ax^2+bx+c$ has real coefficients with roots $1$ and $2+3i$, find $a$.
13. A real polynomial has roots $1$, $2$ and $1+2i$. What is its least possible degree, and what root is forced?
14. Find the monic real cubic with roots $-1$ and $2-i$.
15. How many non-real roots can a real quintic have?
16. If $x^2+px+q$ is real with root $2i$, find $p$ and $q$.
17. A real polynomial has $1+i$ as a double root. What is its least possible degree?
18. Find the monic real polynomial of least degree with roots $\sqrt{2}$ and $i$.
19. If a real quartic has roots $r,\bar r,s,\bar s$ with $|r|=|s|=1$, find the product of the roots.
20. A real cubic has real root $r$ and non-real roots $a\pm bi$. Express the sum of all roots.
21. Find the monic real quadratic whose roots have sum 4 and product 13.
22. Prove that if $z$ is a root of a real polynomial then so is $\bar z$. Exactly where is realness used?
23. Find all roots of $x^4+1$ and group them into conjugate pairs.
24. A real cubic has roots summing to 6, two of which are $2\pm i$. Find the third.
25. If $P$ is real and $P(i)=0$, what real factor must $P$ have?
26. Show no real $a$ makes $2+i$ a root of $x^3-3x^2+ax-5$. Why?
27. A monic real cubic has roots $2$ and $1-2i$. Find its constant term.
28. A real polynomial of least degree has $3i$ and $2-i$ as roots. Find its degree.
29. A monic real quartic has roots $1\pm i$ and $2\pm i$. Find the coefficient of $x^3$.
30. If $x=1+i$ is a root of $x^4+ax^2+b$ with $a,b$ real, find $(a,b)$.
31. A real cubic has $x=i$ as a root and $f(0)=5$. Find $f(2)$.

**Confusable with.** *Polynomial Roots, Remainder, and Factor Theorems*. The factor theorem is the engine; this archetype supplies the extra fact that real coefficients force roots to pair. Without that fact you cannot get started.

---

## Sums Over Roots and Symmetric Functions

\begin{trigger}
"Find the sum of all roots," where some are complex. A sum of powers of roots. $\sum \frac{1}{r_i}$. Vieta with an equation that does not factor over $\mathbb{R}$.
\end{trigger}

### Theory

\begin{theorem}[Vieta over $\mathbb{C}$]
If $P(x) = x^n + a_{n-1}x^{n-1}+\cdots+a_0$ has roots $r_1,\dots,r_n$ in $\mathbb{C}$ with multiplicity, then
$$\sum r_i = -a_{n-1}, \qquad \sum_{i<j}r_ir_j = a_{n-2},\qquad \dots, \qquad \prod r_i = (-1)^n a_0.$$
\end{theorem}

\begin{proof}
By the Fundamental Theorem of Algebra, $P(x) = \prod_{i=1}^{n}(x-r_i)$. Expand the product: the coefficient of $x^{n-k}$ is $(-1)^k$ times the sum of all products of $k$ distinct roots, which is the $k$-th elementary symmetric function. Equate coefficients.
\end{proof}

This is the Algebra chapter's Vieta, now unconditional. Over $\mathbb{R}$ we had to hope the roots existed; over $\mathbb{C}$ they always do.

\begin{proposition}[Reciprocal sums]
$$\sum_i \frac{1}{r_i} = \frac{e_{n-1}}{e_n},$$
where $e_k$ denotes the $k$-th elementary symmetric function of the roots.
\end{proposition}

\begin{proof}
Put the sum over a common denominator $\prod r_i = e_n$. The numerator is $\sum_i\prod_{j\ne i}r_j$, which is exactly $e_{n-1}$.
\end{proof}

**Do not memorize a sign here** — derive it. The reliable route: $\sum\frac{1}{r_i} = \frac{e_{n-1}}{e_n}$, then read $e_{n-1}$ and $e_n$ off the coefficients with the signs from Vieta.

\begin{theorem}[Newton's sums]
Let $p_k = \sum_i r_i^k$ and let $e_k$ be the elementary symmetric functions. Then for a monic degree-$n$ polynomial,
$$p_1 = e_1, \qquad p_2 = e_1p_1 - 2e_2, \qquad p_3 = e_1p_2 - e_2p_1+3e_3,$$
and in general $p_k = e_1p_{k-1} - e_2p_{k-2}+\cdots+(-1)^{k}k\,e_k$ for $k\le n$.
\end{theorem}

We state Newton's sums without proof — the general identity needs a generating-function argument that would cost more pages than it saves. For contest purposes the first three lines are enough, and they can be re-derived directly:

\begin{proposition}
$p_2 = e_1^2 - 2e_2$.
\end{proposition}

\begin{proof}
$\left(\sum r_i\right)^2 = \sum r_i^2 + 2\sum_{i<j}r_ir_j$, i.e. $e_1^2 = p_2+2e_2$.
\end{proof}

That derivation is the $x+\frac{1}{x}$ trick from the Algebra chapter at full generality, and it is why that archetype was worth learning: **power sums and symmetric sums convert into each other, and Vieta hands you the symmetric sums for free.**

### Worked examples

\begin{example}
\emph{The roots of $x^3 - 2x^2+3x - 4$ are $r,s,t$. Find $r+s+t$ and $rs+rt+st$ and $rst$.}

Directly from Vieta: $e_1 = 2$, $e_2 = 3$, $e_3 = 4$.

Two of these roots are non-real — the cubic has one real root — and it does not matter in the least.
\end{example}

\begin{example}
\emph{Same cubic. Find $r^2+s^2+t^2$.}
$$p_2 = e_1^2 - 2e_2 = 4 - 6 = -2.$$
A sum of squares is negative, which is impossible for reals and perfectly ordinary for complex numbers. That is a good moment to make a student pause.
\end{example}

\begin{example}
\emph{Same cubic. Find $\frac{1}{r}+\frac{1}{s}+\frac{1}{t}$.}
$$\frac{e_2}{e_3} = \frac{3}{4}.$$
\end{example}

\begin{example}
\emph{The roots of $x^4 = 1$ are the fourth roots of unity. Verify Vieta and compute $\sum r_i^3$.}

$x^4 - 1$ has $e_1 = 0$, $e_2 = 0$, $e_3 = 0$, $e_4 = -1$ (since the constant term is $-1$ and $(-1)^4 e_4 = -1$).

Roots: $1, i, -1, -i$. Sum $=0$ \checkmark Product, step by step: $1\cdot i = i$, then $i\cdot(-1) = -i$, then $-i\cdot(-i) = i^2 = -1$. So the product is $-1 = e_4$ \checkmark

$\sum r_i^3 = 1 + i^3 + (-1)^3 + (-i)^3 = 1 - i - 1 + i = 0$.

Which the roots-of-unity theorem predicts: cubing permutes the fourth roots of unity (since $\gcd(3,4)=1$), so the sum is unchanged, and it is 0.
\end{example}

### Isomorphs

1. The roots of $x^3+x^2-2x+5$ are $r,s,t$. Find $e_1,e_2,e_3$.
2. Same cubic: find $r^2+s^2+t^2$.
3. Same cubic: find $\frac{1}{r}+\frac{1}{s}+\frac{1}{t}$.
4. The roots of $x^2+x+1$ are the non-trivial cube roots of unity. Verify Vieta directly.
5. If $r,s$ are roots of $x^2 - 3x+5$, find $r^3+s^3$.
6. The roots of $x^5=1$: compute $\sum_{k} r_k^2$ over all five roots.
7. If $r,s,t$ are roots of $x^3-6x^2+11x-6$, find $r+s+t$.
8. Same cubic: find $r^2+s^2+t^2$.
9. Same cubic: find $\frac{1}{r}+\frac{1}{s}+\frac{1}{t}$.
10. If $r,s$ are roots of $x^2-5x+3$, find $r^3+s^3$.
11. If $r,s,t$ are roots of $x^3+2x^2-5x-6$, find $rs+rt+st$.
12. Find $\sum r_i^2$ over the roots of $x^4-2x^3+3x^2-4x+5$.
13. If $r,s$ are roots of $x^2-3x+1$, find $r^2+s^2$.
14. If $r,s$ are roots of $x^2-3x+1$, find $\frac{r}{s}+\frac{s}{r}$.
15. For the roots of $x^3-x-1$, find $r^2+s^2+t^2$.
16. For the roots of $x^3-2x^2+3x-4$, find $\frac{1}{r}+\frac{1}{s}+\frac{1}{t}$.
17. If $\omega$ is a primitive cube root of unity, evaluate $\sum_{k=0}^{2}\omega^{2k}$.
18. For the roots of $x^2+x+1$, find $r^3+s^3$.
19. Find $\sum_{i<j}r_ir_j$ for $x^4+x^3+x^2+x+1$.
20. If $r,s,t$ are roots of $x^3-6x^2+11x-6$, find $(1+r)(1+s)(1+t)$.
21. For the roots of $x^3+px+q$, express $r^2+s^2+t^2$ in terms of $p$.
22. If $r,s$ are roots of $2x^2-7x+3$, find $r^2+s^2$.
23. For the roots of $x^3-1$, find $r^4+s^4+t^4$.
24. If $r,s,t$ are roots of $x^3-3x+1$, find $r^3+s^3+t^3$.
25. Find $\prod_i(1-r_i)$ for the roots of $x^4-1$.
26. For the roots of $x^2-4x+2$, find $r^4+s^4$.
27. Let $r,s,t$ be the roots of $x^3-2x^2+3x-4$. Find $r^2+s^2+t^2$.
28. Same cubic $x^3-2x^2+3x-4$: find $\dfrac{1}{r}+\dfrac{1}{s}+\dfrac{1}{t}$.
29. Same cubic: find $r^3+s^3+t^3$.
30. Let $r,s,t,u$ be the roots of $x^4-x^3-1$. Find $\displaystyle\sum \frac{1}{r}$ (sum of reciprocals).
31. If $r,s$ are roots of $x^2-6x+7$, find $r^4+s^4$.

**Confusable with.** *Vieta's Formulas*. Identical machinery. The only difference is that over $\mathbb{C}$ Vieta always applies, so you stop checking whether the roots are real — and you stop being surprised when a sum of squares comes out negative.

---

## Answers to Isomorphs
**Modulus, Conjugate, and the Algebra of $\mathbb{C}$.** (1) $2027\equiv3$, $2028\equiv0 \pmod 4$: $-i+1 = 1-i$. (2) $\frac{(2-i)(3-i)}{10} = \frac{6-2i-3i-1}{10} = \frac{5-5i}{10} = \frac{1-i}{2}$. (3) $25+y^2 = 169 \Rightarrow y=\pm12$: $z = 5\pm12i$. (4) The perpendicular bisector of the segment from $2$ to $2i$, which is the line $y=x$. (5) $(1+i)^2 = 2i$; $(1+i)^4 = (2i)^2 = -4$; $(1+i)^{20} = \left((1+i)^4\right)^5 = (-4)^5 = -1024$. (6) $z\bar z + z+\bar z = |z|^2 + 2\operatorname{Re}z = x^2+y^2+2x = 3$, i.e. $(x+1)^2+y^2 = 4$ — a circle of radius 2 centred at $-1$. (7) $5$ --- $\sqrt{9+16}$. (8) $i$ --- multiply above and below by $1+i$. (9) $32$ --- $|1+i|^{10}=(\sqrt{2})^{10}$. (10) $13$ --- $z\bar z=|z|^2$. (11) $\pm 3i$ --- square roots of a negative real. (12) $\sqrt{5}$ --- $\frac{5}{\sqrt{5}}$. (13) $1$ --- $2024\equiv0\pmod4$. (14) $\frac{\sqrt{2}}{2}$ --- $\frac{\sqrt{5}}{\sqrt{10}}$. (15) $\tfrac{3-4i}{5}$ --- $z\bar z=|z|^2=1$. (16) $2$ --- expand. (17) $3 + 3 i$ --- write $z=a+bi$: $3a=9$ and $-b=-3$. (18) $25$ --- $(\sqrt{5})^4$. (19) $2 i$ --- $1+2i+i^2$. (20) $\operatorname{Re}(z)=1$ --- the perpendicular bisector of $0$ and $2$. (21) $- i$ --- multiply by $\frac{-i}{-i}$. (22) $-4$ --- $((1+i)^2)^2=(2i)^2$. (23) $- \frac{3}{13}$ --- rationalise the denominator. (24) $12$ --- the modulus is multiplicative. (25) $-1\pm2i$ --- complete the square: $(z+1)^2=-4$. (26) $\left(1 - 2 i\right) \left(3 + i\right)$ --- conjugation is multiplicative. (27) $\sqrt{6}$ --- parallelogram law: $|z+1|^2+|z-1|^2=2|z|^2+2$. (28) $4$ --- one is $z=0$; for $z\ne0$, $|z|^3=1$ so $|z|=1$ and $z^3=1$ gives 3 more; total 4. (29) $\frac{25 \sqrt{2}}{4}$ --- $\frac{|3+4i|^2}{|1-i|^3}=\frac{25}{2\sqrt{2}}=\frac{25\sqrt{2}}{4}$. (30) $-2$ --- $z=e^{\pm i\pi/3}$, so the sum is $2\cos(675\pi)$. (31) $2$ --- a square root and its negative: $\pm(2+i)$.

**Polar Form and De Moivre.** (1) modulus 2, argument $120^\circ$: $2(\cos120^\circ+i\sin120^\circ)$. (2) $(1-i)^2 = -2i$, so $(1-i)^{16} = (-2i)^8 = 2^8 i^8 = 256$. (3) modulus 1, argument $30^\circ$: $\cos360^\circ+i\sin360^\circ = 1$. (4) $-4 = 4(\cos180^\circ+i\sin180^\circ)$; roots have modulus $\sqrt{2}$ and arguments $45^\circ,135^\circ,225^\circ,315^\circ$: $1+i, -1+i, -1-i, 1-i$. (5) Imaginary part of $(\cos\theta+i\sin\theta)^3$: $\sin3\theta = 3\cos^2\theta\sin\theta - \sin^3\theta = 3\sin\theta - 4\sin^3\theta$. (6) $(1+i)^2 = 2i$, so $(1+i)^{2026} = (2i)^{1013} = 2^{1013}i^{1013}$; $1013\equiv1\pmod 4$, so $= 2^{1013}i$. (7) $\sqrt{2}\operatorname{cis}\tfrac{\pi}{4}$ --- modulus $\sqrt{2}$, argument $\frac{\pi}{4}$. (8) $-1024$ --- $(\sqrt{2})^{20}\operatorname{cis}5\pi$. (9) $1$ --- modulus 1, argument $\frac{\pi}{3}$; six of them is $2\pi$. (10) $2,\ -1\pm i\sqrt{3}$ --- $2\operatorname{cis}\frac{2\pi k}{3}$. (11) $4096$ --- modulus 2, argument $\frac{\pi}{6}$. (12) $\frac{3 \pi}{4}$ --- second quadrant. (13) $8 i$ --- De Moivre gives $8\operatorname{cis}90^\circ$. (14) $\pm1\pm i$ --- $\sqrt{2}\operatorname{cis}\frac{\pi+2\pi k}{4}$. (15) $16$ --- $(\sqrt{2})^8\operatorname{cis}(-2\pi)$. (16) $2,\ -\tfrac{\pi}{2}$ --- negative imaginary axis. (17) $1$ --- $\operatorname{cis}2\pi=1$. (18) $4\cos^3\theta-3\cos\theta$ --- real part of $(\cos\theta+i\sin\theta)^3$. (19) $16 - 16 \sqrt{3} i$ --- modulus 2, argument $\frac{\pi}{3}$. (20) $-3,\ \tfrac{3}{2}\pm\tfrac{3\sqrt{3}}{2}i$ --- $3\operatorname{cis}\frac{\pi+2\pi k}{3}$. (21) $9765625$ --- $|z|^n=5^{10}$. (22) $1$ --- $\operatorname{cis}\frac{\pi}{4}$ raised to 8. (23) $3\sin\theta-4\sin^3\theta$ --- imaginary part. (24) $\pm\tfrac{\sqrt{2}}{2}(1+i)$ --- $\operatorname{cis}\frac{\pi}{4}$ and $\operatorname{cis}\frac{5\pi}{4}$. (25) $- 512 i$ --- modulus $2\sqrt{2}$, argument $\frac{\pi}{4}$. (26) $4$ --- the argument $\frac{n\pi}{4}$ must be a multiple of $\pi$. (27) $32 i$ --- $(\sqrt{2})^{10}e^{i10\pi/4}=32e^{i\pi/2}$. (28) $4096$ --- $2^{12}e^{i12\pi/3}=2^{12}$. (29) $-1$ --- $\frac{1+i}{1-i}=i$, and $i^{2026}=i^{2}$. (30) $8\operatorname{cis}120^\circ$ --- $r^3=8$, $3\cdot40=120$. (31) $6$ --- $\arg=30^\circ$; need $30n$ a multiple of $180$.

**Roots of Unity.** (1) $\cos\frac{2\pi k}{6}+i\sin\frac{2\pi k}{6}$ for $k=0..5$: $1, \frac{1}{2}+\frac{\sqrt{3}}{2}i, -\frac{1}{2}+\frac{\sqrt{3}}{2}i, -1, -\frac{1}{2}-\frac{\sqrt{3}}{2}i, \frac{1}{2} - \frac{\sqrt{3}}{2}i$. (2) The five 5th roots sum to 0; subtracting the $k=0$ term gives $-1$. (3) $2026\equiv1$, $2027\equiv2\pmod3$: $\omega+\omega^2 = -1$. (4) $\frac{3^5-1}{3-1} = \frac{242}{2} = 121$. (5) $\prod_{k=1}^{4}(1-\omega_k) = \left.\frac{z^5-1}{z-1}\right|_{z=1} = 1+1+1+1+1 = 5$. (6) Geometric series: $\frac{\omega^n-1}{\omega-1} = 0$ since $\omega^n=1$, $\omega\ne1$. (7) $0$ --- sum of all cube roots of unity. (8) $e^{- \frac{2 i \pi}{3}}$ --- $2024\equiv2\pmod3$. (9) $0$ --- all 7th roots sum to 0. (10) $0$ --- coefficient of $z^9$ in $z^{10}-1$ is 0. (11) $-1$ --- $(-1)^{10}\cdot(-1)=-1$. (12) $8$ --- $12-4$. (13) $1$ --- $\mu(6)=1$. (14) $5$ --- $\prod(x-\omega^k)=\frac{x^5-1}{x-1}$ at $x=1$. (15) $e^{i\pi/3},\ e^{2i\pi/3}$ --- two of the six. (16) $0$ --- $\omega^2$ is a primitive cube root. (17) $5$ --- $\gcd$ argument. (18) $1$ --- $=1+\omega+\omega^2+\omega^3$. (19) $-1$ --- the squares run over the nontrivial roots again. (20) $\text{the primitive 5th roots of unity}$ --- $\frac{z^5-1}{z-1}$. (21) $7$ --- equals $n$. (22) $-1$ --- $100\equiv1$, $200\equiv2$. (23) $6$ --- $\gcd(24,18)=6$. (24) $0$ --- $0-0$. (25) $-1$ --- the two Gauss periods sum to $-1$. (26) $3$ --- a primitive cube root. (27) $0$ --- $\omega^2$ is also a primitive 7th root; its powers sum to 0. (28) $5$ --- $\prod_{k=1}^{n-1}(1-\omega^k)=n$. (29) $6$ --- $\sum\zeta^k=0$, so the sum is $6\cdot1$. (30) $2$ --- $\pm i$. (31) $0$ --- $\omega^3$ is a primitive 3rd root; its 9 powers cycle and sum to $3\cdot0=0$.

**Complex Multiplication as Rotation.** (1) $i\cdot1 = i$, so $(0,1)$. (2) $z=4+i$, $c=2+2i$: $c+(z-c)i = (2+2i)+(2-i)i = 2+2i+2i+1 = 3+4i$, so $(3,4)$. (3) $(1+i)\left(\frac{1}{2}\pm\frac{\sqrt{3}}{2} i\right) = \frac{1\mp\sqrt{3}}{2} + \frac{1\pm\sqrt{3}}{2}i$, giving the two points $\left(\frac{1-\sqrt{3}}{2},\frac{1+\sqrt{3}}{2}\right)$ and $\left(\frac{1+\sqrt{3}}{2},\frac{1-\sqrt{3}}{2}\right)$. (4) With $A=0$, $B=2+i$: $C = B+Bi = 2+i+2i-1 = 1+3i$; $D = A+Bi = -1+2i$. (5) $2(\cos60^\circ+i\sin60^\circ) = 1+\sqrt{3} i$, so $\left(1,\sqrt{3}\right)$. (6) The vertices are $c+(v-c)\omega^k$; summing over $k$ gives $nc + (v-c)\sum\omega^k = nc$, since the roots of unity sum to 0. Divide by $n$. (7) $-4 + 3 i$ --- multiply by $i$. (8) $\sqrt{2} i$ --- multiply by $\operatorname{cis}45^\circ$. (9) $-2 - 3 i$ --- multiply by $-1$. (10) $2 + 5 i$ --- translate, rotate, translate back. (11) $4 i$ --- conjugation by a translation. (12) $e^{\pm i\pi/3}$ --- rotate $z$ by $\pm60^\circ$. (13) $-1 + 2 i$ --- rotation by $90^\circ$. (14) $- \frac{1}{2} + \frac{\sqrt{3} i}{2}$ --- $\operatorname{cis}120^\circ$. (15) $-1 + \sqrt{3} i$ --- rotation adds $\frac{\pi}{2}$ to the argument. (16) $2 i$ --- modulus squares, argument doubles. (17) $4+4i,\ 1+4i$ --- rotate the side by $90^\circ$. (18) $1$ --- multiply by $-i$. (19) $1 + i$ --- solve $i(z-c)+c$ at two points. (20) $2$ --- arguments $+\frac{\pi}{4}$ and $-\frac{\pi}{4}$. (21) $\frac{3}{2} + \frac{3 \sqrt{3} i}{2}$ --- rotate 3 by $60^\circ$. (22) $-1 + \sqrt{3} i$ --- multiply by $\operatorname{cis}30^\circ$. (23) $4 - 3 i$ --- multiply by $-i$. (24) $z$ --- $\operatorname{cis}360^\circ=1$. (25) $1 + \sqrt{3} i$ --- rotate by $60^\circ$. (26) $-3$ --- two $90^\circ$ turns is a half-turn. (27) $3 i$ --- $1+i + i\big((3+2i)-(1+i)\big)$. (28) $- \frac{\sqrt{3}}{2} + \frac{5}{2} + i \left(\frac{1}{2} + \frac{5 \sqrt{3}}{2}\right)$ --- multiply by $e^{i\pi/3}$. (29) $3 + 3 \sqrt{3} i$ --- rotate $6$ about $0$ by $60^\circ$. (30) $3 + i \left(-2 - 2 i\right) + 3 i$ --- $B = c + i(A-c)$. (31) $1 + \sqrt{3} i$ --- rotate $2$ by $60^\circ$.

**Real Polynomials and Conjugate Root Pairs.** (1) Roots $1\pm5i$: sum 2, product 26: $x^2-2x+26$. (2) Roots $-1, 2\pm i$: $(x+1)(x^2-4x+5) = x^3-3x^2+x+5$. (3) $i$ and $-i$ roots means $x^2+1$ divides; dividing, $x^4+x^3-3x^2+ax+b = (x^2+1)(x^2+x-4)$ requires $a = 1$, $b=-4$. (4) $i$ and $-i$ are roots, so $x^2+1$ divides: $x^4-2x^3+6x^2-2x+5 = (x^2+1)(x^2-2x+5)$. (5) They are a conjugate pair $a\pm bi$ with $b \ne 0$. (6) $x^3-1 = (x-1)(x^2+x+1)$; the quadratic has discriminant $-3<0$, so its roots are the non-real pair $\frac{-1\pm i\sqrt{3}}{2}$. (7) $1 - i$ --- non-real roots come in conjugate pairs. (8) $x^2-6x+13$ --- sum 6, product 13. (9) $\pm i,\ 2\pm i$ --- two conjugate pairs. (10) $\text{No}$ --- non-real roots pair up, so their count is even; a cubic has 1 or 3 real roots. (11) $x^{4} - 6 x^{3} + 15 x^{2} - 18 x + 10$ --- multiply the two real quadratics. (12) $-5$ --- sum of roots is $1+4=5$, and $a=-(r+s+t)$. (13) $1-2i,\ \deg\ge4$ --- the conjugate is forced. (14) $x^{3} - 3 x^{2} + x + 5$ --- $(x+1)(x^2-4x+5)$. (15) $0,\ 2\text{ or }4$ --- an even number, and at most 4. (16) $p=0,\ q=4$ --- roots $\pm2i$. (17) $4$ --- $1-i$ is also a double root. (18) $x^{4} - x^{2} - 2$ --- $\sqrt{2}$ forces $-\sqrt{2}$; $i$ forces $-i$. (19) $1$ --- $r\bar r\cdot s\bar s=|r|^2|s|^2$. (20) $r+2a$ --- the imaginary parts cancel. (21) $x^2-4x+13$ --- roots $2\pm3i$. (22) $\text{in }\overline{a_k}=a_k$ --- $\overline{P(z)}=\sum\overline{a_k}\bar z^k$ equals $P(\bar z)$ only when each $a_k$ is real. (23) $\tfrac{\sqrt{2}}{2}(\pm1\pm i)$ --- the primitive 8th roots of unity. (24) $2$ --- $6-4$. (25) $x^2+1$ --- $(x-i)(x+i)$. (26) $\text{none}$ --- the conjugate would be forced, and the resulting real cubic cannot also have constant term $-5$ --- check by expanding. (27) $-10$ --- third root $1+2i$; product of roots $=2\cdot5=10$, constant $=-10$. (28) $4$ --- each nonreal root drags in its conjugate: $\pm3i$, $2\pm i$. (29) $-6$ --- $-$(sum of roots) $=-(2+4)$. (30) $(0,\,4)$ --- the four roots are $\pm1\pm i$; the polynomial is $x^4+4$. (31) $15$ --- $f(x)=(x^2+1)(x-r)$, $f(0)=-r=5$, $r=-5$; $f(2)=5\cdot7$.

**Sums Over Roots and Symmetric Functions.** (1) $e_1 = -1$, $e_2 = -2$, $e_3 = -5$. (2) $p_2 = e_1^2-2e_2 = 1+4 = 5$. (3) $\frac{e_2}{e_3} = \frac{-2}{-5} = \frac{2}{5}$. (4) $e_1 = -1$, $e_2 = 1$; and $\omega+\omega^2 = -1$ \checkmark, $\omega\cdot\omega^2 = \omega^3 = 1$ \checkmark (5) $e_1 = 3$, $e_2 = 5$; $p_2 = 9-10 = -1$; $p_3 = e_1p_2 - e_2p_1 = 3(-1) - 5(3) = -18$. (6) Squaring permutes the five 5th roots of unity (as $\gcd(2,5)=1$), so the sum is unchanged: $0$. (7) $6$ --- Vieta: $e_1=6$. (8) $14$ --- $e_1^2-2e_2=36-22$. (9) $\frac{11}{6}$ --- $e_2/e_3$. (10) $80$ --- $e_1^3-3e_1e_2=125-45$. (11) $-5$ --- $e_2$ is the coefficient of $x$. (12) $-2$ --- $e_1^2-2e_2=4-6$ --- negative, since the roots are not all real. (13) $7$ --- $9-2$. (14) $7$ --- $\frac{r^2+s^2}{rs}=\frac{7}{1}$. (15) $2$ --- $e_1=0$, $e_2=-1$. (16) $\frac{3}{4}$ --- $e_2/e_3$. (17) $0$ --- $\omega^2$ is also primitive. (18) $2$ --- both are primitive cube roots of unity. (19) $1$ --- $e_2=1$ from the coefficients. (20) $24$ --- $=-P(-1)$ for a monic cubic. (21) $-2p$ --- $e_1=0$, so $p_2=-2e_2=-2p$. (22) $\frac{37}{4}$ --- $e_1=\frac{7}{2}$, $e_2=\frac{3}{2}$. (23) $0$ --- each root satisfies $r^3=1$, so $r^4=r$; hence the sum is $e_1=0$ --- the trap is answering 3. (24) $-3$ --- Newton: $p_3=e_1p_2-e_2p_1+3e_3$. (25) $0$ --- $1$ is itself a root. (26) $136$ --- $p_2=12$, then Newton again. (27) $-2$ --- $e_1^2-2e_2=4-6$. (28) $\frac{3}{4}$ --- $e_2/e_3$. (29) $\operatorname{CRootOf} {\left(x^{3} - 2 x^{2} + 3 x - 4, 0\right)}^{3} + \operatorname{CRootOf} {\left(x^{3} - 2 x^{2} + 3 x - 4, 2\right)}^{3} + \operatorname{CRootOf} {\left(x^{3} - 2 x^{2} + 3 x - 4, 1\right)}^{3}$ --- Newton's identity $p_3=e_1p_2-e_2p_1+3e_3$. (30) $0$ --- $-e_3/e_4 = -0/(-1)$. (31) $386$ --- $p_4=(r^2+s^2)^2-2(rs)^2=22^2-2\cdot49$.