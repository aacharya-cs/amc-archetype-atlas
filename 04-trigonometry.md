\newpage

# Trigonometry

Eight archetypes, and a foundation beneath them.

**This chapter does not appear on the AMC 10 at all.** Trigonometry is explicitly outside that syllabus, and a student preparing only for the AMC 10 should skip these pages entirely and lose nothing. On the AMC 12 it is unavoidable: trigonometry is one of the two genuinely new bodies of material the older contest adds, and it is worth perhaps two or three problems a year directly, plus a larger number where a trig identity is the shortcut past a geometry problem you could otherwise only grind.

That last point deserves emphasis, because it is where the score actually is. Most AMC 12 trigonometry is not "solve this trig equation." It is a *geometry* problem that becomes easy when you notice that the area is $\frac{1}{2} ab\sin C$, or that the circumradius is hiding in the law of sines. The trigger is often a geometric configuration, not a trigonometric one. A student who files trig under "that unit we did in school" will not retrieve it when a triangle problem appears — and that failure to retrieve is the whole thing this book exists to prevent.

The dependency runs the other way too. The law of sines is proved *from* the inscribed angle theorem in the Geometry chapter, and the law of cosines is the Pythagorean theorem with a correction term. Neither is new mathematics. They are the geometry you already have, with an angle made into a variable.

---

## Foundations

### The definition that makes everything work

School introduces sine as "opposite over hypotenuse," which is fine for acute angles in right triangles and useless for anything else — it cannot explain what $\sin 120^\circ$ means, since no right triangle has a $120^\circ$ angle. The contest needs the general definition.

\begin{definition}[Unit circle definition]
For a real number $\theta$, let $P_\theta$ be the point reached by travelling counterclockwise a distance $\theta$ along the unit circle $x^2+y^2=1$, starting from $(1,0)$. Define
$$\cos\theta = x\text{-coordinate of } P_\theta, \qquad \sin\theta = y\text{-coordinate of } P_\theta,$$
and $\tan\theta = \dfrac{\sin\theta}{\cos\theta}$ wherever $\cos\theta \ne 0$.
\end{definition}

\begin{proposition}[Consistency with the right-triangle definition]
For $0<\theta<\frac{\pi}{2}$, the unit-circle definition agrees with opposite-over-hypotenuse.
\end{proposition}

\begin{proof}
Drop a perpendicular from $P_\theta$ to the $x$-axis, forming a right triangle with hypotenuse $1$ (the radius), horizontal leg $x$, and vertical leg $y$. Its angle at the origin is $\theta$, so $\frac{\text{opposite}}{\text{hypotenuse}} = \frac{y}{1} = y = \sin\theta$, and likewise for cosine.
\end{proof}

\begin{theorem}[The Pythagorean identity]
$$\sin^2\theta + \cos^2\theta = 1 \qquad \text{for every real } \theta.$$
\end{theorem}

\begin{proof}
$P_\theta$ lies on the unit circle, whose equation is $x^2+y^2=1$. Substitute $x = \cos\theta$, $y = \sin\theta$.
\end{proof}

That is the entire proof. The identity is not a fact to memorize; it is the *equation of the circle*, rewritten. A student who sees this never forgets it and never mis-states it.

\begin{corollary}
$1 + \tan^2\theta = \sec^2\theta$ and $1+\cot^2\theta = \csc^2\theta$.
\end{corollary}

\begin{proof}
Divide $\sin^2+\cos^2 = 1$ through by $\cos^2\theta$ and by $\sin^2\theta$ respectively.
\end{proof}

\begin{proposition}[Symmetries]
For all $\theta$:
$$\sin(-\theta) = -\sin\theta, \quad \cos(-\theta) = \cos\theta, \quad \sin(\pi-\theta) = \sin\theta, \quad \cos(\pi-\theta) = -\cos\theta,$$
$$\sin(\theta+2\pi) = \sin\theta, \quad \cos(\theta+2\pi)=\cos\theta, \quad \sin\left(\tfrac{\pi}{2} - \theta\right) = \cos\theta.$$
\end{proposition}

\begin{proof}
Each is a geometric symmetry of the unit circle. Negating $\theta$ reflects $P_\theta$ across the $x$-axis, which negates $y$ and fixes $x$. Replacing $\theta$ by $\pi-\theta$ reflects across the $y$-axis. Adding $2\pi$ returns to the same point. Replacing $\theta$ by $\frac{\pi}{2}-\theta$ reflects across the line $y=x$, which swaps the coordinates.
\end{proof}

**Read those off the picture, never from memory.** Every one of them is a reflection, and a student who draws the circle recovers all seven in five seconds. A student who memorizes them will confuse $\sin(\pi-\theta)$ with $\sin(\pi+\theta)$ under time pressure, and the contest knows it.

### The exact values

\begin{theorem}
$$\sin 30^\circ = \tfrac{1}{2}, \quad \sin 45^\circ = \tfrac{\sqrt{2}}{2},\quad \sin 60^\circ = \tfrac{\sqrt{3}}{2},$$
with cosines reversed, and $\tan 30^\circ = \frac{\sqrt{3}}{3}$, $\tan45^\circ = 1$, $\tan 60^\circ = \sqrt{3}$.
\end{theorem}

\begin{proof}
These are the special right triangles from the Geometry chapter, read on the unit circle.

For $45^\circ$: the $45$–$45$–$90$ triangle has legs equal, so $x=y$ with $x^2+y^2=1$, giving $x=y=\frac{\sqrt{2}}{2}$.

For $30^\circ$ and $60^\circ$: take an equilateral triangle of side 1 and drop an altitude. It bisects the base, producing a right triangle with hypotenuse 1, short leg $\frac{1}{2}$ (opposite the $30^\circ$ angle), and long leg $\sqrt{1-\frac{1}{4}} = \frac{\sqrt{3}}{2}$ by the Pythagorean theorem.
\end{proof}

There is nothing else to memorize in this chapter's value table. Everything else follows from the symmetries.

---

## The Unit Circle and Exact Values

\begin{trigger}
A specific angle with a nice value: $30^\circ, 45^\circ, 60^\circ$ and their reflections. An answer choice containing $\sqrt{2}$ or $\sqrt{3}$. An angle outside $[0^\circ, 90^\circ]$ where school formulas break.
\end{trigger}

### Theory

\begin{proposition}[Reference angle]
For any $\theta$, $|\sin\theta| = \sin\theta_{\mathrm{ref}}$ and $|\cos\theta| = \cos\theta_{\mathrm{ref}}$, where $\theta_{\mathrm{ref}}\in[0^\circ,90^\circ]$ is the acute angle between the terminal ray and the $x$-axis. The signs are determined by the quadrant.
\end{proposition}

\begin{proof}
Reflecting $P_\theta$ into the first quadrant is a composition of the reflections above, each of which changes only signs, not absolute values.
\end{proof}

**The procedure:** reduce to a reference angle, look up the value, fix the sign from the quadrant. Two steps, no memorization of a 16-entry table.

Signs by quadrant: all positive in I; only sine in II; only tangent in III; only cosine in IV.

### Worked examples

\begin{example}
\emph{Compute $\sin 150^\circ$ and $\cos 150^\circ$.}

$150^\circ$ is in quadrant II; its reference angle is $180^\circ - 150^\circ = 30^\circ$. In quadrant II sine is positive, cosine negative:
$$\sin150^\circ = \tfrac{1}{2}, \qquad \cos150^\circ = -\tfrac{\sqrt{3}}{2}.$$
\end{example}

\begin{example}
\emph{Compute $\tan 225^\circ$.}

Reference angle $225^\circ-180^\circ = 45^\circ$; quadrant III, where tangent is positive.
$$\tan225^\circ = \tan45^\circ = 1.$$
\end{example}

\begin{example}
\emph{Compute $\cos\frac{7\pi}{6}$.}

$\frac{7\pi}{6} = \pi + \frac{\pi}{6}$, quadrant III, reference angle $\frac{\pi}{6} = 30^\circ$. Cosine is negative there:
$$\cos\tfrac{7\pi}{6} = -\tfrac{\sqrt{3}}{2}.$$
\end{example}

\begin{example}
\emph{Compute $\sin 1^\circ + \sin 2^\circ + \cdots + \sin 359^\circ + \sin 360^\circ$.}

Do not compute anything. Pair $\theta$ with $360^\circ - \theta$: by the symmetry $\sin(360^\circ - \theta) = -\sin\theta$, each pair cancels. The unpaired terms are $\theta = 180^\circ$ and $\theta=360^\circ$, both zero.
$$\text{Sum} = 0.$$
This is the bijection habit from the Counting chapter, applied to trigonometry. The symmetry \emph{is} the solution.
\end{example}

### Isomorphs

1. Compute $\sin 210^\circ$ and $\cos 210^\circ$.
2. Compute $\tan 300^\circ$.
3. Compute $\cos\frac{5\pi}{4}$.
4. Compute $\cos 0^\circ + \cos 1^\circ + \cdots + \cos 180^\circ$.
5. Simplify $\sin(\pi - \theta) + \cos\left(\frac{\pi}{2}+\theta\right)$.
6. Find $\sin\frac{7\pi}{6}$.
7. Find $\cos\frac{5\pi}{4}$.
8. Find $\tan\frac{2\pi}{3}$.
9. Find $\sin\frac{11\pi}{6}+\cos\frac{11\pi}{6}$.
10. Find $\cos 300^\circ$.
11. Evaluate $\sin\frac{\pi}{12}$ exactly.
12. Evaluate $\cos\frac{5\pi}{12}$ exactly.
13. Find $\sec\frac{4\pi}{3}$.
14. Find all $\theta\in[0,2\pi)$ with $\sin\theta=\frac{\sqrt{3}}{2}$.
15. Find $\cot\frac{3\pi}{4}$.
16. Evaluate $\sin^2\frac{\pi}{8}$ exactly.
17. Find $\tan\frac{\pi}{12}$ exactly.
18. Find $\cos\frac{2\pi}{5}$ exactly.
19. Evaluate $\sin\frac{\pi}{3}\cos\frac{\pi}{6}+\cos\frac{\pi}{3}\sin\frac{\pi}{6}$.
20. Find $\csc\frac{7\pi}{6}$.
21. Find the exact value of $\cos\frac{\pi}{5}$.
22. Evaluate $\tan\frac{\pi}{3}\cdot\tan\frac{\pi}{6}$.
23. Find all $\theta\in[0,2\pi)$ with $\cos\theta=-\frac{1}{2}$.
24. Find $\sin\frac{5\pi}{3}+\sin\frac{\pi}{3}$.
25. Evaluate $\sum_{k=0}^{3}\cos\frac{k\pi}{2}$.
26. Compute $\cos15^\circ$ in simplest radical form.
27. Evaluate $\tan\dfrac{5\pi}{12}$.
28. Find $\sin\dfrac{\pi}{12}+\cos\dfrac{\pi}{12}$.
29. Compute $\cos\dfrac{2\pi}{5}$ in radical form.
30. Evaluate $\sec\dfrac{7\pi}{6}+\csc\dfrac{5\pi}{3}$.

**Confusable with.** *Special Right Triangles*. The values are the same triangles; the difference is that trigonometry lets the angle be obtuse, reflex, or a variable. If the angle is acute and the figure is a triangle, stay in geometry — it's faster.

---

## The Pythagorean Identities

\begin{trigger}
$\sin^2$ and $\cos^2$ appearing together. A problem giving $\sin\theta$ and asking for $\cos\theta$. Anything with $\sec$ or $\tan^2$.
\end{trigger}

### Theory

\begin{theorem}
$$\sin^2\theta+\cos^2\theta = 1, \qquad 1+\tan^2\theta = \sec^2\theta, \qquad 1+\cot^2\theta = \csc^2\theta.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter — the first is the circle's equation, the others follow by division.
\end{proof}

\begin{proposition}[The sign ambiguity]
Knowing $\sin\theta$ determines $\cos\theta$ only up to sign: $\cos\theta = \pm\sqrt{1-\sin^2\theta}$. The sign requires quadrant information.
\end{proposition}

\begin{proof}
Both $(\cos\theta, \sin\theta)$ and $(-\cos\theta,\sin\theta)$ lie on the unit circle at the same height.
\end{proof}

**This is where the marks are lost.** A problem that says "$\sin\theta = \frac{3}{5}$ and $\theta$ is obtuse" is *telling you the sign*, and a student who reflexively writes $\cos\theta = \frac{4}{5}$ has thrown the problem away. When the quadrant is specified, it is specified for a reason.

\begin{proposition}[The symmetric-sum bridge]
$$(\sin\theta+\cos\theta)^2 = 1 + 2\sin\theta\cos\theta.$$
\end{proposition}

\begin{proof}
Expand and apply the Pythagorean identity.
\end{proof}

This is the $x + \frac{1}{x}$ trick from the Algebra chapter wearing a hat: it converts between the sum $\sin\theta+\cos\theta$ and the product $\sin\theta\cos\theta$ without ever finding $\theta$. Contest problems exploit it constantly, because $\theta$ is usually horrible and the symmetric functions are usually nice.

### Worked examples

\begin{example}
\emph{If $\sin\theta = \frac{3}{5}$ and $\theta$ is in quadrant II, find $\cos\theta$ and $\tan\theta$.}

$\cos^2\theta = 1-\frac{9}{25} = \frac{16}{25}$, so $\cos\theta = \pm\frac{4}{5}$. Quadrant II forces the negative:
$$\cos\theta = -\tfrac{4}{5}, \qquad \tan\theta = \frac{3/5}{-4/5} = -\tfrac{3}{4}.$$
\end{example}

\begin{example}
\emph{If $\sin\theta+\cos\theta = \frac{1}{2}$, find $\sin\theta\cos\theta$.}

Square: $\frac{1}{4} = 1 + 2\sin\theta\cos\theta$, so
$$\sin\theta\cos\theta = -\tfrac{3}{8}.$$
Note we never found $\theta$ — and indeed $\theta$ is not a nice angle. The symmetric function was the whole question.
\end{example}

\begin{example}
\emph{If $\sin\theta + \cos\theta = \frac{1}{2}$, find $\sin^3\theta+\cos^3\theta$.}

Let $s = \sin\theta+\cos\theta = \frac{1}{2}$ and $p = \sin\theta\cos\theta = -\frac{3}{8}$. Then
$$\sin^3\theta+\cos^3\theta = s^3 - 3ps = \tfrac{1}{8} - 3\left(-\tfrac{3}{8}\right)\left(\tfrac{1}{2}\right) = \tfrac{1}{8}+\tfrac{9}{16} = \tfrac{11}{16}.$$
Pure symmetric-sum machinery from the Algebra chapter, with $\sin\theta$ and $\cos\theta$ as the two variables. The trigonometry contributed exactly one fact: $s^2 - 2p = 1$.
\end{example}

\begin{example}
\emph{Simplify $\dfrac{1}{1+\sin\theta} + \dfrac{1}{1-\sin\theta}$.}

$$\frac{(1-\sin\theta)+(1+\sin\theta)}{(1+\sin\theta)(1-\sin\theta)} = \frac{2}{1-\sin^2\theta} = \frac{2}{\cos^2\theta} = 2\sec^2\theta.$$
The move — recognizing a difference of squares in the denominator — is the clever-factoring instinct from Algebra. The identity only enters at the last step.
\end{example}

### Isomorphs

1. If $\cos\theta = -\frac{5}{13}$ and $\theta$ is in quadrant III, find $\sin\theta$ and $\tan\theta$.
2. If $\sin\theta+\cos\theta = \frac{\sqrt{3}}{2}$, find $\sin\theta\cos\theta$.
3. If $\sin\theta\cos\theta = \frac{1}{4}$, find $(\sin\theta - \cos\theta)^2$.
4. Simplify $\dfrac{1-\cos^2\theta}{1+\cot^2\theta}$.
5. If $\tan\theta = 2$, find $\dfrac{\sin\theta}{\sin^3\theta+\cos^3\theta}$. (Divide through by $\cos^3\theta$.)
6. If $\sin\theta=\frac{3}{5}$ and $\theta$ is acute, find $\cos\theta$.
7. If $\tan\theta=\frac{5}{12}$ and $\theta$ is acute, find $\sin\theta$.
8. Simplify $\sin^4\theta-\cos^4\theta$.
9. Simplify $\frac{1-\cos^2\theta}{\sin\theta}$ for $\sin\theta\ne0$.
10. If $\sec\theta=\frac{13}{5}$ and $\theta$ is acute, find $\tan\theta$.
11. Simplify $\sec^2\theta-\tan^2\theta$.
12. If $\sin\theta+\cos\theta=\frac{7}{5}$, find $\sin\theta\cos\theta$.
13. Simplify $\csc^2\theta-\cot^2\theta$.
14. If $\cos\theta=-\frac{4}{5}$ and $\theta$ is in the second quadrant, find $\tan\theta$.
15. Simplify $(1+\tan^2\theta)\cos^2\theta$.
16. If $\sin\theta-\cos\theta=\frac{1}{5}$, find $\sin\theta\cos\theta$.
17. Simplify $\frac{\sin\theta}{1+\cos\theta}+\frac{1+\cos\theta}{\sin\theta}$.
18. If $\tan\theta=2$, find $\frac{\sin\theta\cos\theta}{1}$ given $\theta$ acute.
19. Simplify $\sin^2\theta\cos^2\theta(\sec^2\theta+\csc^2\theta)$.
20. If $\sin\theta=\frac{2}{3}$, find $\cos2\theta$.
21. Simplify $\frac{1}{1+\sin\theta}+\frac{1}{1-\sin\theta}$.
22. If $\cot\theta=\frac{7}{24}$ and $\theta$ acute, find $\csc\theta$.
23. Simplify $\tan\theta\csc\theta$.
24. If $\sin\theta\cos\theta=\frac{1}{3}$, find $(\sin\theta+\cos\theta)^2$.
25. Simplify $\sqrt{1-\sin^2\theta}$ for $\theta$ in the second quadrant.
26. If $\sin\theta+\cos\theta=\dfrac{1}{5}$ and $\theta\in(0,\pi)$, find $\sin\theta-\cos\theta$.
27. Simplify $\dfrac{1-\cos2x}{\sin2x}$ to a single trig function.
28. If $\tan\theta=2$, compute $\dfrac{\sin\theta+3\cos\theta}{2\sin\theta-\cos\theta}$.
29. If $\sec\theta-\tan\theta=4$, find $\sec\theta+\tan\theta$.
30. Find the maximum value of $3\sin x+4\cos x$.

**Confusable with.** *Symmetric Sums and the $x + 1/x$ Family*. When the problem gives $\sin\theta+\cos\theta$ and wants a power sum, it is an algebra problem wearing trigonometric clothing, and the only trig fact needed is $s^2-2p=1$.

---

## Angle Addition and the Double Angle

\begin{trigger}
$\sin(A+B)$, $\cos 2\theta$, $\tan(A-B)$. An angle that is a sum of nice angles, like $75^\circ = 45^\circ+30^\circ$. A doubled or halved angle.
\end{trigger}

### Theory

\begin{theorem}[Angle subtraction for cosine]
$$\cos(\alpha-\beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta.$$
\end{theorem}

\begin{proof}
Place $A = (\cos\alpha, \sin\alpha)$ and $B = (\cos\beta,\sin\beta)$ on the unit circle. Compute $|AB|^2$ two ways.

\emph{By the distance formula:}
$$|AB|^2 = (\cos\alpha-\cos\beta)^2 + (\sin\alpha-\sin\beta)^2 = 2 - 2(\cos\alpha\cos\beta+\sin\alpha\sin\beta),$$
expanding and using $\sin^2+\cos^2=1$ twice.

\emph{By the law of cosines} in triangle $AOB$, where $O$ is the origin and $OA = OB = 1$, with included angle $\alpha - \beta$:
$$|AB|^2 = 1^2+1^2 - 2\cos(\alpha-\beta) = 2 - 2\cos(\alpha-\beta).$$

Equate and cancel.
\end{proof}

\begin{corollary}[The rest of the family]
$$\cos(\alpha+\beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$$
$$\sin(\alpha\pm\beta) = \sin\alpha\cos\beta \pm \cos\alpha\sin\beta$$
$$\tan(\alpha\pm\beta) = \frac{\tan\alpha\pm\tan\beta}{1\mp\tan\alpha\tan\beta}$$
\end{corollary}

\begin{proof}
For the first, replace $\beta$ by $-\beta$ and use the symmetries.

For sine, use the co-function symmetry $\sin x = \cos\left(\frac{\pi}{2} - x\right)$:
$$\sin(\alpha+\beta) = \cos\left(\tfrac{\pi}{2} - \alpha-\beta\right) = \cos\left(\left(\tfrac{\pi}{2}-\alpha\right)-\beta\right) = \cos\left(\tfrac{\pi}{2}-\alpha\right)\cos\beta + \sin\left(\tfrac{\pi}{2}-\alpha\right)\sin\beta,$$
which is $\sin\alpha\cos\beta+\cos\alpha\sin\beta$.

For tangent, divide the sine formula by the cosine formula, then divide numerator and denominator by $\cos\alpha\cos\beta$.
\end{proof}

**One theorem, four corollaries.** Memorize the cosine-subtraction formula and derive the rest, or memorize four formulas and mix up the signs. The sign pattern that trips everyone: cosine *flips* the sign, sine *keeps* it.

\begin{corollary}[Double angle]
$$\sin2\theta = 2\sin\theta\cos\theta, \qquad \cos2\theta = \cos^2\theta - \sin^2\theta = 2\cos^2\theta - 1 = 1 - 2\sin^2\theta,$$
$$\tan2\theta = \frac{2\tan\theta}{1-\tan^2\theta}.$$
\end{corollary}

\begin{proof}
Set $\beta = \alpha$ in each addition formula. The three forms of $\cos2\theta$ follow by substituting $\sin^2 = 1-\cos^2$ or $\cos^2 = 1-\sin^2$.
\end{proof}

The three forms of $\cos2\theta$ exist so you can pick the one matching what you have. If the problem gives $\sin\theta$, use $1-2\sin^2\theta$ and never mention cosine.

\begin{corollary}[Half angle]
$$\cos^2\frac{\theta}{2} = \frac{1+\cos\theta}{2}, \qquad \sin^2\frac{\theta}{2} = \frac{1-\cos\theta}{2}.$$
\end{corollary}

\begin{proof}
Rearrange $\cos\theta = 2\cos^2\frac{\theta}{2} - 1$ and $\cos\theta = 1-2\sin^2\frac{\theta}{2}$.
\end{proof}

### Worked examples

\begin{example}
\emph{Compute $\sin 75^\circ$ exactly.}

$75^\circ = 45^\circ+30^\circ$:
$$\sin75^\circ = \sin45\cos30+\cos45\sin30 = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6}+\sqrt{2}}{4}.$$
Numerically $\approx 0.9659$, and $\sin75^\circ \approx 0.9659$ \checkmark
\end{example}

\begin{example}
\emph{If $\sin\theta = \frac{3}{5}$ with $\theta$ acute, find $\sin2\theta$ and $\cos2\theta$.}

$\cos\theta = \frac{4}{5}$ (acute, so positive).
$$\sin2\theta = 2\cdot\tfrac{3}{5}\cdot\tfrac{4}{5} = \tfrac{24}{25}, \qquad \cos2\theta = 1-2\left(\tfrac{3}{5}\right)^2 = 1-\tfrac{18}{25} = \tfrac{7}{25}.$$
Check: $\left(\frac{24}{25}\right)^2+\left(\frac{7}{25}\right)^2 = \frac{576+49}{625} = 1$ \checkmark
\end{example}

\begin{example}
\emph{Compute $\tan 15^\circ$ exactly.}

$$\tan15^\circ = \tan(45^\circ-30^\circ) = \frac{1 - \frac{\sqrt{3}}{3}}{1+\frac{\sqrt{3}}{3}} = \frac{3-\sqrt{3}}{3+\sqrt{3}} = \frac{(3-\sqrt{3})^2}{(3+\sqrt{3})(3-\sqrt{3})} = \frac{12-6\sqrt{3}}{6} = 2-\sqrt{3}.$$
Numerically $2-\sqrt{3}\approx 0.2679$ and $\tan15^\circ\approx0.2679$ \checkmark
\end{example}

\begin{example}
\emph{Prove that $\cos 20^\circ\cos40^\circ\cos80^\circ = \frac{1}{8}$.}

Multiply and divide by $\sin20^\circ$, then apply $\sin2\theta = 2\sin\theta\cos\theta$ repeatedly:
$$\cos20\cos40\cos80 = \frac{2\sin20\cos20\cos40\cos80}{2\sin20} = \frac{\sin40\cos40\cos80}{2\sin20} = \frac{\sin80\cos80}{4\sin20} = \frac{\sin160}{8\sin20}.$$
And $\sin160^\circ = \sin(180^\circ-160^\circ) = \sin20^\circ$, so the ratio is $\frac{1}{8}$. $\blacksquare$

The trick — introduce the factor that lets the double-angle formula cascade — is worth its own slot in memory. It is a telescoping product, from the Counting and Algebra chapters, driven by a trig identity.
\end{example}

### Isomorphs

1. Compute $\cos75^\circ$ exactly.
2. If $\cos\theta = \frac{5}{13}$ with $\theta$ acute, find $\sin2\theta$ and $\cos 2\theta$.
3. Compute $\tan75^\circ$ exactly.
4. Simplify $\sin3\theta$ in terms of $\sin\theta$. (Write $3\theta = 2\theta+\theta$.)
5. Prove $\cos36^\circ\cos72^\circ = \frac{1}{4}$.
6. If $\tan\alpha = \frac{1}{2}$ and $\tan\beta=\frac{1}{3}$, find $\alpha+\beta$.
7. Find $\sin75^\circ$ exactly.
8. Find $\cos15^\circ$ exactly.
9. If $\sin\theta=\frac{3}{5}$, $\theta$ acute, find $\sin2\theta$.
10. If $\cos\theta=\frac{5}{13}$, $\theta$ acute, find $\cos2\theta$.
11. Find $\tan75^\circ$ exactly.
12. Simplify $\sin(A+B)+\sin(A-B)$.
13. Simplify $\cos(A+B)\cos(A-B)$.
14. If $\tan\theta=\frac{1}{3}$, find $\tan2\theta$.
15. Express $\cos4\theta$ in terms of $\cos\theta$.
16. If $\sin\theta=\frac{1}{3}$, find $\sin3\theta$.
17. Find $\sin\frac{\pi}{8}$ using the half-angle formula.
18. Simplify $\frac{\sin2\theta}{1+\cos2\theta}$.
19. If $\cos\theta=\frac{4}{5}$ and $\theta$ acute, find $\tan\frac{\theta}{2}$.
20. Evaluate $\cos20^\circ\cos40^\circ\cos80^\circ$.
21. Simplify $\cos^2\theta-\sin^2\theta$.
22. If $\tan A=\frac{1}{2}$ and $\tan B=\frac{1}{3}$, find $A+B$.
23. Find $\sin105^\circ$ exactly.
24. Express $\sin2\theta$ in terms of $\tan\theta$.
25. Evaluate $\sin^2 70^\circ+\sin^2 20^\circ$.
26. If $\sin\theta+\cos\theta=\frac{\sqrt{6}}{2}$, find $\sin2\theta$.
27. If $\sin\theta=\dfrac{3}{5}$ with $\theta$ acute, find $\sin3\theta$.
28. If $\cos\theta=\dfrac{1}{3}$, find $\cos4\theta$.
29. Compute $\tan\theta$ if $\tan2\theta=\dfrac{3}{4}$ and $\theta$ is acute.
30. If $\sin A=\dfrac{4}{5}$ ($A$ acute) and $\cos B=-\dfrac{5}{13}$ ($B$ obtuse), find $\sin(A+B)$.
31. Find the exact value of $\sin^2 10^\circ+\sin^2 50^\circ+\sin^2 70^\circ$.

**Confusable with.** *The Pythagorean Identities*. Those relate functions of *one* angle; these relate *two* angles. If the problem has one angle and squares, it's Pythagorean; if it has a sum or a doubled angle, it's here.

---

## The Law of Sines

\begin{trigger}
A triangle with an angle and its opposite side both known or wanted. A circumscribed circle. "Find the circumradius." Two angles and one side.
\end{trigger}

### Theory

\begin{theorem}[Law of Sines, extended form]
In any triangle $ABC$ with circumradius $R$,
$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R.$$
\end{theorem}

\begin{proof}
It suffices to prove $\frac{a}{\sin A} = 2R$; the rest follows by symmetry of the labelling.

Let $O$ be the circumcenter and draw the diameter from $B$ through $O$, meeting the circle again at $A'$. Then:

- $\angle BCA' = 90^\circ$, because $BA'$ is a diameter and an angle inscribed in a semicircle is right (the inscribed angle theorem, from the Geometry chapter).
- $\angle BA'C = \angle BAC = A$, because both are inscribed angles subtending the same arc $BC$ — again the inscribed angle theorem.

In right triangle $BCA'$, with hypotenuse $BA' = 2R$ and side $BC = a$ opposite the angle at $A'$:
$$\sin(\angle BA'C) = \frac{a}{2R} \implies \sin A = \frac{a}{2R} \implies \frac{a}{\sin A} = 2R.$$

If $A$ is obtuse, $A'$ lies on the other arc and $\angle BA'C = 180^\circ - A$; since $\sin(180^\circ-A) = \sin A$, the conclusion is unchanged.
\end{proof}

**The $2R$ is the entire point**, and it is what school omits. School teaches $\frac{a}{\sin A} = \frac{b}{\sin B}$, which lets you solve triangles. The contest cares that this common ratio *equals the diameter of the circumscribed circle* — that is what turns a circle problem into a triangle problem and back.

\begin{proposition}[The ambiguous case]
Given $a$, $b$, and $A$ with $a<b$, there may be two triangles: $\sin B = \frac{b\sin A}{a}$ has solutions $B$ and $180^\circ - B$, both possibly valid.
\end{proposition}

\begin{proof}
Sine is not injective on $(0^\circ,180^\circ)$: $\sin B = \sin(180^\circ - B)$. Both candidates give a valid triangle provided the angle sum stays under $180^\circ$.
\end{proof}

This is the standard trap. **The law of sines finds an angle only up to the reflection $B \mapsto 180^\circ - B$.** The law of cosines does not have this defect, because cosine *is* injective on $(0^\circ,180^\circ)$ — which is a genuine reason to prefer it when finding angles.

### Worked examples

\begin{example}
\emph{In triangle $ABC$, $A = 30^\circ$, $B=45^\circ$, and $a = 10$. Find $b$.}
$$\frac{10}{\sin30^\circ} = \frac{b}{\sin45^\circ} \implies b = \frac{10\cdot\frac{\sqrt{2}}{2}}{\frac{1}{2}} = 10\sqrt{2}.$$
\end{example}

\begin{example}
\emph{A triangle has sides 13, 14, 15. Find its circumradius.}

Its area is 84 (Heron, from the Geometry chapter). By the law of sines, $\sin A = \frac{a}{2R}$, and the area is $K = \frac{1}{2} bc\sin A = \frac{abc}{4R}$. So
$$R = \frac{abc}{4K} = \frac{13\cdot14\cdot15}{4\cdot 84} = \frac{2730}{336} = \frac{65}{8}.$$
\end{example}

\begin{example}
\emph{An equilateral triangle is inscribed in a circle of radius 10. Find its side length.}
$$\frac{s}{\sin60^\circ} = 2R = 20 \implies s = 20\cdot\frac{\sqrt{3}}{2} = 10\sqrt{3}.$$
\end{example}

\begin{example}
\emph{In triangle $ABC$, $a = 8$, $b=10$, $A = 30^\circ$. How many such triangles exist?}

$\sin B = \frac{b\sin A}{a} = \frac{10\cdot\frac{1}{2}}{8} = \frac{5}{8}$.

So $B \approx 38.68^\circ$ or $B\approx141.32^\circ$. Check both against the angle sum: $30+38.68 = 68.68 < 180$ \checkmark and $30+141.32 = 171.32<180$ \checkmark

\textbf{Two triangles.} This is the ambiguous case doing exactly what it warns about. A student who takes the calculator's inverse sine and stops has found one of two answers, and the contest will have put the other in the answer choices.
\end{example}

### Isomorphs

1. In triangle $ABC$, $A=45^\circ$, $B=60^\circ$, $a=12$. Find $b$.
2. A triangle has sides 5, 12, 13. Find its circumradius. (Shortcut: it's right.)
3. A regular hexagon is inscribed in a circle of radius 6. Find its side.
4. In triangle $ABC$, $a=5$, $b=7$, $A=40^\circ$. How many triangles?
5. Triangle with sides 6, 8, 10 — find $R$ and check against the law of sines.
6. In triangle $ABC$, $a=8$, $A=30^\circ$, $B=45^\circ$. Find $b$.
7. A triangle has $A=60^\circ$, $a=\sqrt{3}$. Find its circumradius.
8. In triangle $ABC$, $a=10$, $b=8$, $A=50^\circ$. How many triangles exist?
9. In triangle $ABC$, $a=6$, $b=8$, $A=30^\circ$. How many triangles exist?
10. In triangle $ABC$, $a=3$, $b=8$, $A=30^\circ$. How many triangles exist?
11. A triangle has angles $30^\circ$, $60^\circ$, $90^\circ$ and circumradius 5. Find the shortest side.
12. In triangle $ABC$, $A=45^\circ$, $B=60^\circ$, $c=10$. Find $a$.
13. Find the circumradius of a triangle with sides 13, 14, 15.
14. In triangle $ABC$, $\frac{a}{\sin A}=12$. Find the circumradius.
15. A triangle has $a=7$, $A=40^\circ$, $b=9$. How many triangles?
16. In an equilateral triangle of side 6, find the circumradius.
17. In triangle $ABC$, $B=30^\circ$, $b=5$, $c=9$. How many triangles exist?
18. If $a=2R\sin A$, express $\sin A$ when $a=R$.
19. In triangle $ABC$, $A=100^\circ$, $a=12$, $b=5$. How many triangles?
20. A triangle has angles in ratio $1:2:3$ and shortest side 4. Find the longest side.
21. Find $\frac{a}{\sin A}$ for a triangle with circumradius 7.
22. In triangle $ABC$, $a=5$, $b=7$, $\sin A=\frac{1}{2}$. Find $\sin B$.
23. A triangle has $A=90^\circ$ and $a=10$. Find its circumradius.
24. In triangle $ABC$, $A=30^\circ$, $B=30^\circ$, $a=6$. Find $c$.
25. Two angles of a triangle are $45^\circ$ and $75^\circ$, and the side between them is 10. Find the circumradius.
26. In $\triangle ABC$, $A=45^\circ$, $B=60^\circ$, $a=8$. Find $b$.
27. A triangle has $a=7$, $A=30^\circ$, $b=10$. How many such triangles exist?
28. In $\triangle ABC$, $a=10$ and $A=30^\circ$. Find the circumradius $R$.
29. A triangle has $B=45^\circ$, $C=75^\circ$, $b=6$. Find side $c$.
30. A triangle has $a=5$, $A=30^\circ$, $b=8$. How many such triangles exist?

**Confusable with.** *The Law of Cosines*. Angle-and-opposite-side pairs $\Rightarrow$ sines. Three sides, or two sides and the *included* angle $\Rightarrow$ cosines. If you know an angle and the side across from it, sines is almost always shorter.

---

## The Law of Cosines

\begin{trigger}
Three sides given, an angle wanted. Two sides and the included angle, third side wanted. A triangle that is stubbornly not right.
\end{trigger}

### Theory

\begin{theorem}[Law of Cosines]
In any triangle,
$$c^2 = a^2+b^2-2ab\cos C.$$
\end{theorem}

\begin{proof}
Place $C$ at the origin with side $CA$ along the positive $x$-axis. Then
$$A = (b, 0), \qquad B = (a\cos C,\; a\sin C),$$
since $B$ is at distance $a$ from $C$ along a ray making angle $C$ with the $x$-axis. By the distance formula,
$$c^2 = |AB|^2 = (a\cos C - b)^2 + (a\sin C)^2 = a^2\cos^2 C - 2ab\cos C + b^2 + a^2\sin^2 C.$$
Since $\cos^2C+\sin^2C = 1$, this collapses to $a^2+b^2-2ab\cos C$.
\end{proof}

This proof works for obtuse $C$ with no modification, because the unit-circle definition already handles obtuse angles — which is exactly why we bothered to define sine and cosine properly.

\begin{corollary}[The Pythagorean theorem]
If $C = 90^\circ$ then $c^2 = a^2+b^2$.
\end{corollary}

\begin{proof}
$\cos90^\circ = 0$.
\end{proof}

**So the law of cosines is the Pythagorean theorem with a correction term**, and the correction measures exactly how far $C$ is from a right angle. The sign tells you the shape: $\cos C > 0$ (acute) makes $c^2 < a^2+b^2$; obtuse makes it larger. That is worth knowing on its own — it classifies a triangle from its sides with no computation.

\begin{corollary}[Angle from three sides]
$$\cos C = \frac{a^2+b^2-c^2}{2ab},$$
and this determines $C$ uniquely in $(0^\circ,180^\circ)$.
\end{corollary}

\begin{proof}
Rearrange. Uniqueness holds because cosine is strictly decreasing, hence injective, on $(0^\circ,180^\circ)$.
\end{proof}

That injectivity is the law of cosines' structural advantage over the law of sines, and the reason to reach for it when an angle is unknown.

### Worked examples

\begin{example}
\emph{A triangle has sides 5 and 7 with a $60^\circ$ angle between them. Find the third side.}
$$c^2 = 25+49-2\cdot5\cdot7\cdot\tfrac{1}{2} = 74-35 = 39 \implies c = \sqrt{39}.$$
\end{example}

\begin{example}
\emph{A triangle has sides 4, 5, 6. Find the cosine of its largest angle.}

The largest angle is opposite the side 6:
$$\cos C = \frac{16+25-36}{2\cdot4\cdot5} = \frac{5}{40} = \frac{1}{8}.$$
Positive, so the triangle is acute — despite looking lopsided.
\end{example}

\begin{example}
\emph{A triangle has sides 2, 3, 4. Is it acute, right, or obtuse?}

Compare $4^2 = 16$ with $2^2+3^2 = 13$. Since $16>13$, the angle opposite 4 has negative cosine: obtuse.

Exactly: $\cos C = \frac{4+9-16}{12} = -\frac{1}{4}$.
\end{example}

\begin{example}
\emph{In triangle $ABC$, $AB=13$, $BC=14$, $CA=15$. Find the length of the median from $A$ to $BC$.}

Let $M$ be the midpoint of $BC$, so $BM = 7$. Apply the law of cosines in triangle $ABC$ to get $\cos B$:
$$\cos B = \frac{13^2+14^2-15^2}{2\cdot13\cdot14} = \frac{169+196-225}{364} = \frac{140}{364} = \frac{5}{13}.$$
Now in triangle $ABM$, with $AB = 13$, $BM = 7$, included angle $B$:
$$AM^2 = 169+49-2\cdot13\cdot7\cdot\tfrac{5}{13} = 218 - 70 = 148 \implies AM = 2\sqrt{37}.$$
Using the law of cosines twice — once to extract an angle, once to use it — is the workhorse pattern of this archetype.
\end{example}

### Isomorphs

1. Sides 6 and 10 with a $120^\circ$ angle between them; find the third side.
2. A triangle has sides 7, 8, 9. Find the cosine of the smallest angle.
3. Sides 3, 5, 7 — acute, right, or obtuse?
4. Triangle with $AB=13$, $BC=14$, $CA=15$: find the median from $B$ to $CA$.
5. A parallelogram has sides 5 and 8 with a $60^\circ$ angle. Find both diagonals.
6. A triangle has sides 5, 7 and included angle $60^\circ$. Find the third side.
7. A triangle has sides 4, 5, 6. Find $\cos$ of the angle opposite the side 6.
8. A triangle has sides 3, 5, 7. Find the largest angle.
9. A triangle has sides 8, 15, 17. Is it right?
10. Sides 6 and 10 with included angle $120^\circ$. Find the third side.
11. A triangle has sides 7, 8, 9. Find $\cos$ of the angle opposite 9.
12. Sides 2, 3 and included angle $\theta$ give a third side of $\sqrt{7}$. Find $\theta$.
13. A parallelogram has sides 5, 8 and an angle of $60^\circ$. Find the longer diagonal.
14. A triangle has sides 5, 12, 13. Find the angle opposite 13.
15. Sides 9, 12 with included angle $\theta$ and $\cos\theta=\frac{1}{3}$. Find the third side.
16. A triangle has sides 4, 7, 9. Is the angle opposite 9 acute, right or obtuse?
17. Find the third side of a triangle with sides 10, 10 and included angle $36^\circ$.
18. A triangle has sides $a$, $a$, $a\sqrt{2}$. Find the largest angle.
19. Sides 6, 8 and third side 12. Find $\cos$ of the largest angle.
20. Find the length of the median to the side of length 8 in a 5-7-8 triangle.
21. A triangle has sides 13, 14, 15. Find $\cos$ of the angle opposite 14.
22. Two sides are 7 and 24 with included angle $90^\circ$. Find the third side.
23. Sides 5, 6 and included angle $\theta$. For which $\theta$ is the third side 7?
24. A triangle has sides 2, 3, 4. Find the cosine of its smallest angle.
25. Sides 3, 4 with the angle opposite 4 equal to $90^\circ$. Find the third side.
26. A triangle has sides $8,5$ and included angle $120^\circ$. Find the third side.
27. A triangle has sides $4,5,6$. Find the cosine of its largest angle.
28. In $\triangle ABC$, $a=7,b=8,c=9$. Find $\cos A$.
29. A parallelogram has sides $6,8$ and one diagonal of length $8$. Find the other diagonal.
30. A triangle has sides $x,x+1,x+2$ and the largest angle is $120^\circ$. Find $x$.

**Confusable with.** *The Law of Sines*. Three sides or an included angle $\Rightarrow$ cosines. An angle with its opposite side $\Rightarrow$ sines. And when finding an *angle*, prefer cosines: it has no ambiguous case.

---

## Area via Trigonometry

\begin{trigger}
Two sides and the included angle, area wanted. A triangle where the height is not given and not obvious. "Find the area of the quadrilateral" with angles marked.
\end{trigger}

### Theory

\begin{theorem}
$$K = \tfrac{1}{2} ab\sin C.$$
\end{theorem}

\begin{proof}
Take $AC = b$ as the base. The height from $B$ to line $AC$ is $a\sin C$, since the perpendicular distance from $B$ to the $x$-axis in the coordinate setup of the law of cosines is exactly the $y$-coordinate $a\sin C$. So $K = \frac{1}{2}\cdot b\cdot a\sin C$.

For obtuse $C$ the foot of the altitude falls outside the segment, but the height is still $a\sin C$ — and $\sin C>0$ for all $C\in(0^\circ,180^\circ)$, so the formula is unchanged.
\end{proof}

\begin{theorem}[Circumradius from area]
$$R = \frac{abc}{4K}.$$
\end{theorem}

\begin{proof}
By the law of sines $\sin A = \frac{a}{2R}$. By the area formula with the angle at $A$, $K = \frac{1}{2} bc\sin A = \frac{1}{2} bc\cdot\frac{a}{2R} = \frac{abc}{4R}$. Solve for $R$.
\end{proof}

\begin{theorem}[Inradius from area]
$$K = rs, \qquad s = \frac{a+b+c}{2}.$$
\end{theorem}

\begin{proof}
Join the incenter to the three vertices, cutting the triangle into three triangles with bases $a,b,c$ and common height $r$ (the distance from the incenter to each side, which is the inradius by definition). Their areas sum to $\frac{1}{2} r(a+b+c) = rs$.
\end{proof}

Three area formulas, three different data sets:
$$\tfrac{1}{2}ab\sin C \quad\text{(an angle)}, \qquad \sqrt{s(s-a)(s-b)(s-c)} \quad\text{(three sides)}, \qquad rs \quad\text{(an inscribed circle)}.$$
**Pick the one matching what you were given** — that choice is the archetype.

### Worked examples

\begin{example}
\emph{A triangle has sides 6 and 10 with a $30^\circ$ angle between them. Find its area.}
$$K = \tfrac{1}{2}\cdot6\cdot10\cdot\sin30^\circ = 30\cdot\tfrac{1}{2} = 15.$$
\end{example}

\begin{example}
\emph{A regular hexagon has side 4. Find its area.}

Split it into 6 equilateral triangles of side 4 from the center. Each has area $\frac{1}{2}\cdot4\cdot4\cdot\sin60^\circ = 8\cdot\frac{\sqrt{3}}{2} = 4\sqrt{3}$.
$$K = 6\cdot4\sqrt{3} = 24\sqrt{3}.$$
\end{example}

\begin{example}
\emph{A triangle has sides 13, 14, 15. Find its area, circumradius, and inradius.}

Heron: $s = 21$, and
$$K = \sqrt{21\cdot8\cdot7\cdot6} = \sqrt{7056} = 84.$$
$$R = \frac{13\cdot14\cdot15}{4\cdot84} = \frac{65}{8}, \qquad r = \frac{K}{s} = \frac{84}{21} = 4.$$
This triangle appears constantly on the contest precisely because every one of these is rational. Recognize it on sight.
\end{example}

\begin{example}
\emph{A cyclic quadrilateral has sides 4, 5, 6, 7 in order. Find its area.}

For a cyclic quadrilateral, Brahmagupta's formula gives $K = \sqrt{(s-a)(s-b)(s-c)(s-d)}$ with $s = \frac{a+b+c+d}{2} = 11$:
$$K = \sqrt{7\cdot6\cdot5\cdot4} = \sqrt{840} = 2\sqrt{210}\approx 28.98.$$

Brahmagupta is Heron with a fourth factor, and Heron is the $d=0$ case. Cyclic quadrilaterals from the Geometry chapter and trigonometric area are the same subject.
\end{example}

\begin{theorem}[Brahmagupta]
A cyclic quadrilateral with sides $a,b,c,d$ and semiperimeter $s = \frac{a+b+c+d}{2}$ has area
$$K = \sqrt{(s-a)(s-b)(s-c)(s-d)}.$$
\end{theorem}

\begin{proof}
Split the quadrilateral along a diagonal $p$ into two triangles, one with sides $a,b$ and included angle $B$, the other with sides $c,d$ and included angle $D$. Because the quadrilateral is cyclic, $B$ and $D$ are opposite angles and hence supplementary, so $\cos D = -\cos B$ and $\sin D = \sin B$.

Applying the Law of Cosines to the diagonal from each side,
$$p^2 = a^2+b^2-2ab\cos B = c^2+d^2+2cd\cos B,$$
and solving for $\cos B$,
$$\cos B = \frac{a^2+b^2-c^2-d^2}{2(ab+cd)}.$$
The area is the sum of the two triangles, each by the sine formula:
$$K = \tfrac{1}{2} ab\sin B + \tfrac{1}{2} cd\sin D = \tfrac{1}{2}(ab+cd)\sin B.$$
Therefore, using $\sin^2 B = 1-\cos^2 B$,
$$16K^2 = 4(ab+cd)^2\left(1-\cos^2B\right) = 4(ab+cd)^2 - \left(a^2+b^2-c^2-d^2\right)^2.$$
That is a difference of squares. Factor it:
$$16K^2 = \Bigl[2(ab+cd)+\left(a^2+b^2-c^2-d^2\right)\Bigr]\Bigl[2(ab+cd)-\left(a^2+b^2-c^2-d^2\right)\Bigr],$$
and each bracket is itself a difference of squares:
$$= \Bigl[(a+b)^2-(c-d)^2\Bigr]\Bigl[(c+d)^2-(a-b)^2\Bigr]$$
$$= (a+b+c-d)(a+b-c+d)\,(c+d+a-b)(c+d-a+b).$$
Each factor is $2s$ minus twice one side: the four are $2(s-d)$, $2(s-c)$, $2(s-b)$, $2(s-a)$. So $16K^2 = 16(s-a)(s-b)(s-c)(s-d)$, and taking square roots gives the claim.
\end{proof}

**Setting $d=0$ collapses the quadrilateral to a triangle and Brahmagupta to Heron**, which the Geometry chapter proved without trigonometry. Two proofs of overlapping facts, from opposite directions — and the trigonometric one is much shorter, which is the whole argument for the Trigonometry chapter existing.


### Isomorphs

1. Sides 8 and 9 with a $60^\circ$ included angle. Find the area.
2. A regular octagon has side 2. Find its area. (Split from the center; the central angle is $45^\circ$.)
3. Triangle with sides 9, 10, 17: find area, $R$, and $r$.
4. A rhombus has side 6 and an angle of $120^\circ$. Find its area.
5. A triangle has area 24 and sides 6 and 10. Find the possible values of the included angle.
6. A triangle has sides 5, 8 and included angle $30^\circ$. Find its area.
7. A triangle has sides 6, 10 and included angle $150^\circ$. Find its area.
8. Find the area of a triangle with sides 13, 14, 15.
9. A parallelogram has sides 6, 9 and an angle of $45^\circ$. Find its area.
10. A regular hexagon has side 4. Find its area.
11. A triangle has area 12 with sides 6 and 8. Find the sine of the included angle.
12. Find the area of a triangle with sides 7, 8 and included angle $60^\circ$.
13. A rhombus has side 10 and an angle of $60^\circ$. Find its area.
14. A cyclic quadrilateral has sides 3, 4, 5, 6. Find its area.
15. Find the area of a regular pentagon with side 6.
16. A triangle has area 30, and two sides 10 and 12. Find the included angle if it is obtuse.
17. Find the area of a triangle with circumradius 5 and angles $30^\circ$, $60^\circ$, $90^\circ$.
18. A triangle has sides 9, 10, 17. Find its area.
19. Find the area of a triangle with two sides 4, 4 and included angle $90^\circ$.
20. A quadrilateral has diagonals 10 and 12 meeting at $30^\circ$. Find its area.
21. An equilateral triangle has area $9\sqrt{3}$. Find its side.
22. Find the area of a triangle with sides 5, 5, 6.
23. A triangle has sides 8, 15 and included angle $\theta$ with area 48. Find $\sin\theta$.
24. Find the area of a regular octagon with side 2.
25. A triangle has inradius 3 and perimeter 20. Find its area.
26. A triangle has sides $8,10$ and included angle $150^\circ$. Find its area.
27. A regular pentagon is inscribed in a circle of radius $4$. Find its area.
28. A triangle has area $24$ and two sides $8,10$. Find the sine of their included angle.
29. A parallelogram has sides $7,9$ and an angle of $150^\circ$. Find its area.
30. A triangle has $A=30^\circ$, $b=12$, $c=10$. Find its area.

**Confusable with.** *Area Formulas and Heron*. Same quantity, different inputs. An angle in the data means use $\frac{1}{2}ab\sin C$; three sides and no angle means Heron.

---

## Trigonometric Equations and Counting Solutions

\begin{trigger}
"How many solutions in $[0,2\pi)$." An equation with $\sin$ or $\cos$ of a multiple angle. "Find all $x$ such that."
\end{trigger}

### Theory

\begin{theorem}[General solutions]
For $|k|\le1$,
$$\sin\theta = k \iff \theta = \arcsin k + 2\pi n \;\text{ or }\; \theta = \pi - \arcsin k + 2\pi n,$$
$$\cos\theta = k \iff \theta = \pm\arccos k + 2\pi n,$$
$$\tan\theta = k \iff \theta = \arctan k + \pi n,$$
for $n\in\mathbb{Z}$.
\end{theorem}

\begin{proof}
Each says: the horizontal line $y=k$ (resp. vertical line $x=k$) meets the unit circle in exactly two points, symmetric about the $y$-axis (resp. $x$-axis), and the circle repeats with period $2\pi$. Tangent has period $\pi$ because $\theta$ and $\theta+\pi$ are antipodal, negating both coordinates and leaving the ratio unchanged.
\end{proof}

**Two solutions per period, not one.** The calculator's $\arcsin$ returns one. Forgetting the other is the single most common error in this archetype, and the reason the answer choices always include the half-count.

\begin{proposition}[Counting solutions of $\sin(m\theta) = k$]
On $[0,2\pi)$, the equation $\sin(m\theta)=k$ with $|k|<1$, $k \ne 0$, and $m$ a positive integer has exactly $2m$ solutions.
\end{proposition}

\begin{proof}
As $\theta$ runs over $[0,2\pi)$, the substitution $u = m\theta$ runs over $[0,2m\pi)$, which is $m$ full periods. Each period contributes exactly 2 solutions, and the map $\theta\mapsto m\theta$ is a bijection from solutions in $\theta$ to solutions in $u$.
\end{proof}

**The method:** substitute $u = m\theta$, count solutions for $u$ over the *stretched* interval, and that count is the answer. Do not try to picture the compressed graph.

### Worked examples

\begin{example}
\emph{Solve $2\sin\theta = 1$ on $[0,2\pi)$.}

$\sin\theta=\frac{1}{2}$, so $\theta = \frac{\pi}{6}$ or $\theta = \pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Two solutions.
\end{example}

\begin{example}
\emph{How many solutions does $\sin2\theta = \frac{1}{2}$ have on $[0,2\pi)$?}

Let $u = 2\theta\in[0,4\pi)$ — two full periods, each giving 2 solutions: \textbf{4 solutions.}

Explicitly $u \in\left\{\frac{\pi}{6}, \frac{5\pi}{6}, \frac{13\pi}{6}, \frac{17\pi}{6}\right\}$, so $\theta\in\left\{\frac{\pi}{12},\frac{5\pi}{12},\frac{13\pi}{12},\frac{17\pi}{12}\right\}$ \checkmark
\end{example}

\begin{example}
\emph{Solve $2\cos^2\theta - 3\cos\theta + 1 = 0$ on $[0,2\pi)$.}

It is a quadratic in $c = \cos\theta$: $2c^2-3c+1 = (2c-1)(c-1) = 0$, so $c = \frac{1}{2}$ or $c=1$.

$\cos\theta = \frac{1}{2} \Rightarrow \theta = \frac{\pi}{3}, \frac{5\pi}{3}$. $\cos\theta = 1\Rightarrow\theta = 0$.

Three solutions. \textbf{Substituting to reveal a hidden quadratic} is the algebra archetype at work; the trigonometry is only the last step.
\end{example}

\begin{example}
\emph{How many solutions does $\sin\theta = \frac{\theta}{100}$ have?}

Not solvable in closed form — count graphically. Solutions need $\left|\frac{\theta}{100}\right|\le1$, i.e. $\theta\in[-100,100]$.

On $[0,100]$: the line $y = \frac{\theta}{100}$ is nearly flat, crossing each hump of $\sin\theta$ twice. $100/(2\pi)\approx 15.9$ periods. Careful counting gives 32 solutions on $(0,100]$, and by oddness 32 more on $[-100,0)$, plus $\theta=0$ itself: $\mathbf{65}$.

Well beyond the AMC 12's normal reach, and included to mark a boundary: when the equation mixes a trig function with a polynomial, there is no algebra, only a graph. If you find yourself here on a real contest, you have misread the problem.
\end{example}

### Isomorphs

1. Solve $2\cos\theta = \sqrt{3}$ on $[0,2\pi)$.
2. How many solutions does $\cos3\theta = \frac{1}{2}$ have on $[0,2\pi)$?
3. Solve $2\sin^2\theta - \sin\theta - 1 = 0$ on $[0,2\pi)$.
4. How many solutions does $\sin4\theta = \frac{\sqrt{2}}{2}$ have on $[0,2\pi)$?
5. Solve $\sin2\theta = \cos\theta$ on $[0,2\pi)$. (Factor — do not divide by $\cos\theta$.)
6. How many solutions has $\sin x=\frac{1}{2}$ on $[0,2\pi)$?
7. How many solutions has $\sin2x=\frac{1}{2}$ on $[0,2\pi)$?
8. How many solutions has $\sin3x=\frac{1}{2}$ on $[0,2\pi)$?
9. How many solutions has $\cos x=1$ on $[0,2\pi)$?
10. Solve $2\sin^2x-\sin x-1=0$ on $[0,2\pi)$. How many solutions?
11. How many solutions has $\tan x=1$ on $[0,2\pi)$?
12. How many solutions has $\sin x=\cos x$ on $[0,2\pi)$?
13. How many real solutions has $\sin x=x$?
14. How many solutions has $\cos2x=\cos x$ on $[0,2\pi)$?
15. How many real solutions has $\sin x=\frac{x}{10}$?
16. Solve $\sin x+\cos x=1$ on $[0,2\pi)$. How many solutions?
17. How many solutions has $\sin^2x=\frac{3}{4}$ on $[0,2\pi)$?
18. How many solutions has $\tan x=\sin x$ on $[0,2\pi)$?
19. How many solutions has $\cos4x=0$ on $[0,\pi)$?
20. How many solutions has $2\cos^2x=1+\sin x$ on $[0,2\pi)$?
21. How many real solutions has $\sin x=1.5$?
22. How many solutions has $\sin x\cos x=\frac{1}{2}$ on $[0,2\pi)$?
23. How many solutions has $\cos x=\frac{1}{2}$ on $[-2\pi,2\pi)$?
24. Solve $\sin2x=\sin x$ on $[0,2\pi)$. How many solutions?
25. How many solutions has $\tan x=0$ on $[0,2\pi)$?
26. How many solutions does $\sin2x=\cos x$ have in $[0,2\pi)$?
27. How many solutions does $2\cos^2x=1$ have in $[0,2\pi)$?
28. How many solutions does $2\sin^2x+\sin x-1=0$ have in $[0,2\pi)$?
29. How many solutions does $\cos3x=\cos x$ have in $[0,2\pi)$?
30. How many real solutions does $\sin x=\dfrac{x}{10}$ have?

**Confusable with.** *Quadratics — Discriminant, Vertex, Completing the Square*. Most contest trig equations are quadratics in $\sin\theta$ or $\cos\theta$. Solve the quadratic first, then unwrap each root — and remember each root usually gives two angles.

---

## Product-to-Sum and Telescoping Trigonometry

\begin{trigger}
A product of sines or cosines. A long sum of trig terms with a pattern. An identity to prove rather than a value to find.
\end{trigger}

### Theory

\begin{theorem}[Product-to-sum]
$$2\sin A\cos B = \sin(A+B)+\sin(A-B)$$
$$2\cos A\cos B = \cos(A-B)+\cos(A+B)$$
$$2\sin A\sin B = \cos(A-B)-\cos(A+B)$$
\end{theorem}

\begin{proof}
Add or subtract the angle-addition formulas. For the first: $\sin(A+B) = \sin A\cos B+\cos A\sin B$ and $\sin(A-B) = \sin A\cos B - \cos A\sin B$; adding gives $2\sin A\cos B$. The others are the analogous combinations of the cosine formulas.
\end{proof}

\begin{corollary}[Sum-to-product]
$$\sin X+\sin Y = 2\sin\frac{X+Y}{2}\cos\frac{X-Y}{2}, \qquad \cos X+\cos Y = 2\cos\frac{X+Y}{2}\cos\frac{X-Y}{2}.$$
\end{corollary}

\begin{proof}
Substitute $A = \frac{X+Y}{2}$, $B = \frac{X-Y}{2}$ into the theorem, so that $A+B = X$ and $A-B=Y$.
\end{proof}

**Why these exist:** they convert products into sums, and sums telescope. That is the entire strategic purpose. A product of trig terms is inert; a sum of trig terms can collapse.

\begin{theorem}[The telescoping sum of sines]
$$\sum_{k=1}^{n}\sin(k\theta) = \frac{\sin\frac{n\theta}{2}\,\sin\frac{(n+1)\theta}{2}}{\sin\frac{\theta}{2}}, \qquad \theta \not\equiv 0 \pmod{2\pi}.$$
\end{theorem}

\begin{proof}
Multiply each term by $2\sin\frac{\theta}{2}$ and apply product-to-sum:
$$2\sin(k\theta)\sin\tfrac{\theta}{2} = \cos\left(k\theta - \tfrac{\theta}{2}\right) - \cos\left(k\theta+\tfrac{\theta}{2}\right) = \cos\tfrac{(2k-1)\theta}{2} - \cos\tfrac{(2k+1)\theta}{2}.$$
Summing over $k=1,\dots,n$, the right side telescopes to
$$\cos\tfrac{\theta}{2} - \cos\tfrac{(2n+1)\theta}{2}.$$
So $2\sin\frac{\theta}{2}\sum\sin(k\theta) = \cos\frac{\theta}{2} - \cos\frac{(2n+1)\theta}{2}$, and applying sum-to-product to the right side gives $2\sin\frac{n\theta}{2}\sin\frac{(n+1)\theta}{2}$. Divide by $2\sin\frac{\theta}{2}$.
\end{proof}

That is *literally* the telescoping archetype from the Counting and Algebra chapters — find $f$ with $f(k)-f(k+1)$ matching your term. The only novelty is that the multiplier $2\sin\frac{\theta}{2}$ must be conjured first. Same skeleton, trigonometric skin.

### Worked examples

\begin{example}
\emph{Express $2\sin50^\circ\cos20^\circ$ as a sum.}
$$2\sin50\cos20 = \sin70^\circ+\sin30^\circ = \sin70^\circ+\tfrac{1}{2}.$$
\end{example}

\begin{example}
\emph{Simplify $\dfrac{\sin40^\circ + \sin20^\circ}{\cos40^\circ+\cos20^\circ}$.}

Sum-to-product top and bottom:
$$\frac{2\sin30^\circ\cos10^\circ}{2\cos30^\circ\cos10^\circ} = \frac{\sin30^\circ}{\cos30^\circ} = \tan30^\circ = \frac{\sqrt{3}}{3}.$$
The $\cos10^\circ$ cancels — which is why converting to products was worth doing.
\end{example}

\begin{example}
\emph{Compute $\cos\frac{2\pi}{7}+\cos\frac{4\pi}{7}+\cos\frac{6\pi}{7}$.}

Multiply by $2\sin\frac{\pi}{7}$ and telescope:
$$2\sin\tfrac{\pi}{7}\left(\cos\tfrac{2\pi}{7}+\cos\tfrac{4\pi}{7}+\cos\tfrac{6\pi}{7}\right) = \left(\sin\tfrac{3\pi}{7} - \sin\tfrac{\pi}{7}\right)+\left(\sin\tfrac{5\pi}{7}-\sin\tfrac{3\pi}{7}\right)+\left(\sin\tfrac{7\pi}{7} - \sin\tfrac{5\pi}{7}\right),$$
using $2\sin A\cos B = \sin(A+B) - \sin(B-A)$. This telescopes to $\sin\pi - \sin\frac{\pi}{7} = -\sin\frac{\pi}{7}$.

So the sum is $-\frac{1}{2}$.

This is the real proof of a famous identity, and it is worth showing a student that it is \emph{just telescoping}. The roots-of-unity proof in the next chapter is shorter still.
\end{example}

\begin{example}
\emph{Compute $\sin^2 1^\circ + \sin^2 2^\circ+\cdots+\sin^2 89^\circ$.}

Pair $k$ with $90-k$: $\sin^2 k + \sin^2(90-k) = \sin^2k+\cos^2k = 1$. The terms $1$ through $89$ pair into 44 such pairs, leaving $\sin^2 45^\circ = \frac{1}{2}$ unpaired.
$$44\cdot 1 + \tfrac{1}{2} = \tfrac{89}{2} = 44.5.$$
The pairing involution from the Counting chapter, doing all the work again.
\end{example}

### Isomorphs

1. Express $2\cos40^\circ\cos10^\circ$ as a sum.
2. Simplify $\dfrac{\sin50^\circ-\sin10^\circ}{\cos50^\circ+\cos10^\circ}$.
3. Compute $\cos^2 1^\circ+\cos^2 2^\circ + \cdots+\cos^2 89^\circ$.
4. Compute $\sum_{k=1}^{6}\cos\frac{2k\pi}{7}$.
5. Prove $\sin\theta + \sin3\theta = 2\sin2\theta\cos\theta$.
6. Evaluate $\cos20^\circ\cos40^\circ\cos80^\circ$.
7. Write $2\sin A\cos B$ as a sum.
8. Evaluate $\sin10^\circ\sin50^\circ\sin70^\circ$.
9. Write $\cos A\cos B$ as a sum.
10. Evaluate $\sum_{k=1}^{89}\sin^2 k^\circ$.
11. Evaluate $\cos\frac{\pi}{7}\cos\frac{2\pi}{7}\cos\frac{3\pi}{7}$.
12. Write $\sin A\sin B$ as a sum.
13. Evaluate $\sum_{k=0}^{89}\cos^2 k^\circ$.
14. Evaluate $\tan1^\circ\tan2^\circ\cdots\tan89^\circ$.
15. Evaluate $\sum_{k=1}^{5}\cos\frac{2\pi k}{5}$.
16. Simplify $\sin3\theta\cos\theta-\cos3\theta\sin\theta$.
17. Evaluate $\cos36^\circ\cos72^\circ$.
18. Evaluate $\sum_{k=1}^{44}\tan k^\circ\tan(90-k)^\circ$.
19. Simplify $\cos(A+B)+\cos(A-B)$.
20. Evaluate $\sin^2 20^\circ+\sin^2 40^\circ+\sin^2 80^\circ$.
21. Evaluate $\tan20^\circ\tan40^\circ\tan80^\circ$.
22. Simplify $\frac{\sin A+\sin B}{\cos A+\cos B}$.
23. Evaluate $\cos\frac{2\pi}{5}+\cos\frac{4\pi}{5}$.
24. Evaluate $\sum_{k=1}^{6}\cos\frac{2\pi k}{7}$.
25. Evaluate $\sin\frac{\pi}{7}\sin\frac{2\pi}{7}\sin\frac{3\pi}{7}$.
26. Compute $\cos20^\circ\cos40^\circ\cos80^\circ$.
27. Evaluate $\cos10^\circ\cos50^\circ\cos70^\circ$.
28. Find $\cos^2 1^\circ+\cos^2 2^\circ+\cdots+\cos^2 89^\circ$.
29. Simplify $\dfrac{\sin3x}{\sin x}-\dfrac{\cos3x}{\cos x}$.
30. Compute $\tan1^\circ\tan2^\circ\cdots\tan89^\circ$.

**Confusable with.** *Telescoping Sums and Products*. It is the same archetype. If a trigonometric sum has many terms and a pattern, the answer is almost never to evaluate the terms — find the multiplier that makes it telescope.

---

## Answers to Isomorphs
**The Unit Circle and Exact Values.** (1) $\sin210^\circ = -\frac{1}{2}$, $\cos210^\circ = -\frac{\sqrt{3}}{2}$. (2) $\tan300^\circ = -\sqrt{3}$. (3) $\cos\frac{5\pi}{4} = -\frac{\sqrt{2}}{2}$. (4) Pair $k$ with $180-k$: $\cos(180^\circ-k) = -\cos k$, so all pairs cancel; the unpaired term is $\cos90^\circ = 0$. Sum $=0$. (5) $\sin(\pi-\theta) = \sin\theta$ and $\cos\left(\frac{\pi}{2}+\theta\right) = -\sin\theta$, so the sum is $0$. (6) $- \frac{1}{2}$ --- reference angle $\frac{\pi}{6}$, third quadrant. (7) $- \frac{\sqrt{2}}{2}$ --- third quadrant. (8) $- \sqrt{3}$ --- second quadrant. (9) $- \frac{1}{2} + \frac{\sqrt{3}}{2}$ --- fourth quadrant. (10) $\frac{1}{2}$ --- reference $60^\circ$, fourth quadrant. (11) $- \frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $\frac{\pi}{3}-\frac{\pi}{4}$. (12) $- \frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $\frac{\pi}{6}+\frac{\pi}{4}$. (13) $-2$ --- $1/\cos$. (14) $\tfrac{\pi}{3},\ \tfrac{2\pi}{3}$ --- two quadrants. (15) $-1$ --- $\cos/\sin$. (16) $\frac{1}{2} - \frac{\sqrt{2}}{4}$ --- half-angle from $\cos\frac{\pi}{4}$. (17) $2 - \sqrt{3}$ --- $2-\sqrt{3}$. (18) $- \frac{1}{4} + \frac{\sqrt{5}}{4}$ --- the golden-ratio value $\frac{\sqrt{5}-1}{4}$. (19) $1$ --- angle addition gives $\sin\frac{\pi}{2}$. (20) $-2$ --- $1/\sin$. (21) $\frac{1}{4} + \frac{\sqrt{5}}{4}$ --- $\frac{1+\sqrt{5}}{4}$. (22) $1$ --- complementary angles. (23) $\tfrac{2\pi}{3},\ \tfrac{4\pi}{3}$ --- two quadrants. (24) $0$ --- the two are negatives. (25) $0$ --- $1+0-1+0$. (26) $\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $\cos(45^\circ-30^\circ)$. (27) $\sqrt{3} + 2$ --- $\tan75^\circ=\tan(45^\circ+30^\circ)$. (28) $\frac{\sqrt{6}}{2}$ --- square it: $1+\sin\frac{\pi}{6}=\frac{3}{2}$. (29) $- \frac{1}{4} + \frac{\sqrt{5}}{4}$ --- the golden-ratio value. (30) $- \frac{4 \sqrt{3}}{3}$ --- $\sec210^\circ+\csc300^\circ$.

**The Pythagorean Identities.** (1) $\sin\theta = -\frac{12}{13}$, $\tan\theta = \frac{12}{5}$. (2) $\frac{3}{4} = 1+2p \Rightarrow p = -\frac{1}{8}$. (3) $(\sin\theta-\cos\theta)^2 = 1-2p = 1-\frac{1}{2} = \frac{1}{2}$. (4) $\frac{\sin^2\theta}{\csc^2\theta} = \sin^4\theta$. (5) Divide numerator and denominator by $\cos^3\theta$: $\frac{\tan\theta\sec^2\theta}{\tan^3\theta+1} = \frac{2\cdot5}{8+1} = \frac{10}{9}$. (6) $\frac{4}{5}$ --- $\sqrt{1-\frac{9}{25}}$. (7) $\frac{5}{13}$ --- 5-12-13. (8) $- \cos{\left(2 \theta \right)}$ --- difference of squares: $\sin^2-\cos^2$. (9) $\sin{\left(\theta \right)}$ --- $\sin^2/\sin$. (10) $\frac{12}{5}$ --- $\sec^2=1+\tan^2$. (11) $1$ --- the identity itself. (12) $\frac{12}{25}$ --- square both sides. (13) $1$ --- divide the Pythagorean identity by $\sin^2$. (14) $- \frac{3}{4}$ --- $\sin=\frac{3}{5}$ there. (15) $1$ --- $\sec^2\cos^2$. (16) $\frac{12}{25}$ --- square: $1-2\sin\cos=\frac{1}{25}$. (17) $\frac{2}{\sin{\left(\theta \right)}}$ --- common denominator, then Pythagoras. (18) $\frac{2}{5}$ --- $\sin\cos=\frac{\tan}{1+\tan^2}$. (19) $1$ --- expand and use Pythagoras. (20) $\frac{1}{9}$ --- $1-2\sin^2$. (21) $\frac{2}{\cos^{2}{\left(\theta \right)}}$ --- $\frac{2}{\cos^2\theta}=2\sec^2\theta$. (22) $\frac{25}{24}$ --- 7-24-25. (23) $\sec{\left(\theta \right)}$ --- $\frac{\sin}{\cos}\cdot\frac{1}{\sin}$. (24) $\frac{5}{3}$ --- $1+2\cdot\frac{1}{3}$. (25) $- \cos{\left(\theta \right)}$ --- the sign matters: $|\cos\theta|=-\cos\theta$ there. (26) $\frac{7}{5}$ --- $2\sin\cos=(\frac{1}{5})^2-1=-\frac{24}{25}$, so $(\sin-\cos)^2=\frac{49}{25}$ (positive root). (27) $\tan{\left(x \right)}$ --- $\frac{2\sin^2x}{2\sin x\cos x}$. (28) $\frac{5}{3}$ --- divide top and bottom by $\cos\theta$. (29) $\frac{1}{4}$ --- their product is $\sec^2\theta-\tan^2\theta=1$. (30) $5$ --- amplitude $\sqrt{3^2+4^2}$.

**Angle Addition and the Double Angle.** (1) $\cos75^\circ = \frac{\sqrt{6}-\sqrt{2}}{4}$. (2) $\sin\theta = \frac{12}{13}$; $\sin2\theta = \frac{120}{169}$, $\cos2\theta = 2\left(\frac{5}{13}\right)^2-1 = -\frac{119}{169}$. (3) $\tan75^\circ = 2+\sqrt{3}$. (4) $\sin3\theta = 3\sin\theta - 4\sin^3\theta$. (5) Multiply by $\sin36^\circ$ and cascade: $\cos36\cos72 = \frac{\sin144}{4\sin36} = \frac{1}{4}$ since $\sin144^\circ = \sin36^\circ$. (6) $\tan(\alpha+\beta) = \frac{1/2+1/3}{1-1/6} = 1$, so $\alpha+\beta = 45^\circ$. (7) $\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $45^\circ+30^\circ$. (8) $\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $45^\circ-30^\circ$. (9) $\frac{24}{25}$ --- $2\sin\cos$. (10) $- \frac{119}{169}$ --- $2\cos^2-1$. (11) $\sqrt{3} + 2$ --- $2+\sqrt{3}$. (12) $2 \sin{\left(A \right)} \cos{\left(B \right)}$ --- the cross terms cancel. (13) $\cos{\left(A - B \right)} \cos{\left(A + B \right)}$ --- product-to-sum. (14) $\frac{3}{4}$ --- $\frac{2t}{1-t^2}$. (15) $8 \cos^{4}{\left(\theta \right)} - 8 \cos^{2}{\left(\theta \right)} + 1$ --- double twice. (16) $\sin{\left(3 \operatorname{asin}{\left(\frac{1}{3} \right)} \right)}$ --- $3\sin-4\sin^3$. (17) $\frac{\sqrt{2 - \sqrt{2}}}{2}$ --- $\sqrt{\frac{1-\cos\frac{\pi}{4}}{2}}$. (18) $\tan{\left(\theta \right)}$ --- $\frac{2\sin\cos}{2\cos^2}$. (19) $\frac{1}{3}$ --- $\frac{1-\cos}{\sin}$. (20) $\frac{1}{8}$ --- multiply by $\sin20^\circ$ and telescope. (21) $\cos{\left(2 \theta \right)}$ --- the double angle. (22) $\frac{\pi}{4}$ --- $\tan(A+B)=1$. (23) $\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}$ --- $60^\circ+45^\circ$. (24) $\sin{\left(2 \theta \right)}$ --- $\frac{2t}{1+t^2}$. (25) $1$ --- complementary angles. (26) $\frac{1}{2}$ --- square: $1+\sin2\theta=\frac{3}{2}$. (27) $\frac{117}{125}$ --- $3\sin\theta-4\sin^3\theta$. (28) $\frac{17}{81}$ --- $2(2\cos^2\theta-1)^2-1$. (29) $\frac{1}{3}$ --- $\frac{2t}{1-t^2}=\frac{3}{4}\Rightarrow 3t^2+8t-3=0$. (30) $\frac{16}{65}$ --- $\sin A\cos B+\cos A\sin B$. (31) $\sin^{2}{\left(\frac{\pi}{18} \right)} + \sin^{2}{\left(\frac{5 \pi}{18} \right)} + \cos^{2}{\left(\frac{\pi}{9} \right)}$ --- $\sin^2=\frac{1-\cos2x}{2}$; the cosines sum to $0$.

**The Law of Sines.** (1) $b = \frac{12\sin60^\circ}{\sin45^\circ} = 6\sqrt{6}$. (2) Right triangle, so $R = \frac{13}{2}$. (3) $s = 2R\sin30^\circ = 6$ — a regular hexagon's side equals its circumradius. (4) $\sin B = \frac{7\sin40^\circ}{5}\approx 0.900$, giving $B\approx64.2^\circ$ or $115.8^\circ$; both leave the angle sum under $180^\circ$, so **two**. (5) Right triangle, $R = 5$; check $\frac{10}{\sin90^\circ} = 10 = 2R$ \checkmark (6) $8 \sqrt{2}$ --- $\frac{a}{\sin A}=\frac{b}{\sin B}$. (7) $1$ --- $\frac{a}{\sin A}=2R$. (8) $1$ --- $a>b$: one solution. (9) $2$ --- the ambiguous case: $b\sin A<a<b$. (10) $0$ --- $a<b\sin A=4$: none. (11) $5$ --- $a=2R\sin A=10\cdot\frac{1}{2}$. (12) $-10 + 10 \sqrt{3}$ --- find $C=75^\circ$ first. (13) $\frac{65}{8}$ --- $R=\frac{abc}{4K}$, $K=84$. (14) $6$ --- $2R=12$. (15) $2$ --- $b\sin A\approx5.79<7<9$. (16) $2 \sqrt{3}$ --- $\frac{a}{\sqrt{3}}$. (17) $2$ --- $c\sin B=4.5<b=5<c=9$: the ambiguous case gives two triangles. (18) $\frac{1}{2}$ --- $A=30^\circ$ or $150^\circ$. (19) $1$ --- $A$ obtuse and $a>b$: exactly one. (20) $8$ --- $30$--$60$--$90$; the hypotenuse is $2\cdot4$. (21) $14$ --- $2R$. (22) $\frac{7}{10}$ --- $\frac{\sin B}{\sin A}=\frac{b}{a}$. (23) $5$ --- the hypotenuse is a diameter. (24) $6 \sqrt{3}$ --- $C=120^\circ$. (25) $\frac{10 \sqrt{3}}{3}$ --- the included side is opposite $60^\circ$. (26) $4 \sqrt{6}$ --- $b=\frac{a\sin B}{\sin A}$. (27) $2$ --- $b\sin A=5<7<10$: the ambiguous case gives two. (28) $10$ --- $2R=\frac{a}{\sin A}$. (29) $3 + 3 \sqrt{3}$ --- $c=\frac{b\sin C}{\sin B}$. (30) $2$ --- $b\sin A=4\le a=5<b=8$: two.

**The Law of Cosines.** (1) $c^2 = 36+100-2\cdot6\cdot10\cdot\left(-\frac{1}{2}\right) = 196$, so $c=14$. (2) Smallest angle is opposite 7: $\cos = \frac{64+81-49}{144} = \frac{96}{144} = \frac{2}{3}$. (3) $49 > 9+25 = 34$, so obtuse. (4) $\cos A = \frac{169+225-196}{2\cdot13\cdot15} = \frac{198}{390} = \frac{33}{65}$; median to $CA$ from $B$: $m^2 = 169 + \frac{225}{4} - 2\cdot13\cdot\frac{15}{2}\cdot\frac{33}{65} = \frac{505}{4}$, so $m = \frac{\sqrt{505}}{2}$. (5) Diagonals: $d_1^2 = 25+64-2\cdot5\cdot8\cos60^\circ = 49$, $d_1 = 7$; $d_2^2 = 25+64-2\cdot5\cdot8\cos120^\circ = 129$, $d_2 = \sqrt{129}$. (6) $\sqrt{39}$ --- $c^2=25+49-35$. (7) $\frac{1}{8}$ --- $\frac{16+25-36}{40}$. (8) $\frac{2 \pi}{3}$ --- $\cos C=\frac{9+25-49}{30}=-\frac{1}{2}$. (9) $\text{Yes}$ --- $64+225=289$. (10) $14$ --- $36+100+60=196$. (11) $\frac{2}{21}$ --- $\frac{49+64-81}{112}$. (12) $\frac{\pi}{3}$ --- $7=4+9-12\cos\theta$. (13) $\sqrt{129}$ --- law of cosines with $120^\circ$. (14) $\frac{\pi}{2}$ --- right triangle. (15) $3 \sqrt{17}$ --- $81+144-72$. (16) $\text{obtuse}$ --- $16+49=65<81$. (17) $5 \sqrt{6 - 2 \sqrt{5}}$ --- isosceles. (18) $\frac{\pi}{2}$ --- $a^2+a^2=2a^2$. (19) $- \frac{11}{24}$ --- $\frac{36+64-144}{96}$. (20) $4.58257569495584$ --- the median formula, or two law-of-cosines steps. (21) $\frac{5}{13}$ --- $\frac{169+225-196}{390}$. (22) $25$ --- law of cosines reduces to Pythagoras. (23) $\operatorname{acos}{\left(\frac{1}{5} \right)}$ --- $49=25+36-60\cos\theta$. (24) $\frac{7}{8}$ --- smallest angle faces the side 2: $\frac{9+16-4}{24}$. (25) $\sqrt{7}$ --- $16=9+c^2$. (26) $\sqrt{129}$ --- $c^2=64+25-2\cdot40\cdot(-\tfrac{1}{2})=129$. (27) $\frac{1}{8}$ --- opposite the side $6$. (28) $\frac{2}{3}$ --- $\frac{b^2+c^2-a^2}{2bc}=\frac{96}{144}$. (29) $2 \sqrt{34}$ --- parallelogram law $d_1^2+d_2^2=2(6^2+8^2)=200$. (30) $\frac{3}{2}$ --- law of cosines on the $120^\circ$ angle gives $2x^2-x-3=0$.

**Area via Trigonometry.** (1) $\frac{1}{2}\cdot8\cdot9\cdot\frac{\sqrt{3}}{2} = 18\sqrt{3}$. (2) Octagon of side 2: $K = 2(1+\sqrt{2})s^2 = 8(1+\sqrt{2})$. (3) $s = 18$, $K = \sqrt{18\cdot9\cdot8\cdot1} = 36$; $R = \frac{9\cdot10\cdot17}{144} = \frac{85}{8}$; $r = \frac{36}{18} = 2$. (4) $K = 6\cdot6\cdot\sin120^\circ = 18\sqrt{3}$. (5) $24 = \frac{1}{2}\cdot6\cdot10\sin C \Rightarrow \sin C = \frac{4}{5}$, so $C = \arcsin\frac{4}{5}$ or its supplement — two values, roughly $53.13^\circ$ and $126.87^\circ$. (6) $10$ --- $\frac{1}{2}ab\sin C$. (7) $15$ --- $\sin150^\circ=\frac{1}{2}$. (8) $84$ --- Heron. (9) $27 \sqrt{2}$ --- $ab\sin\theta$. (10) $24 \sqrt{3}$ --- six equilateral triangles. (11) $\frac{1}{2}$ --- $12=\frac{1}{2}\cdot48\sin C$. (12) $14 \sqrt{3}$ --- $\frac{1}{2}\cdot56\cdot\frac{\sqrt{3}}{2}$. (13) $50 \sqrt{3}$ --- $a^2\sin\theta$. (14) $6 \sqrt{10}$ --- Brahmagupta with $s=9$. (15) $\frac{45}{\sqrt{5 - 2 \sqrt{5}}}$ --- $\frac{ns^2}{4\tan(\pi/n)}$. (16) $\frac{5 \pi}{6}$ --- $\sin C=\frac{1}{2}$; obtuse gives $150^\circ$. (17) $\frac{25 \sqrt{3}}{2}$ --- sides $5,5\sqrt{3},10$. (18) $36$ --- Heron: $s=18$. (19) $8$ --- $\frac{1}{2}\cdot16$. (20) $30$ --- $\frac{1}{2}d_1d_2\sin\theta$. (21) $6$ --- $\frac{\sqrt{3}}{4}a^2=9\sqrt{3}$. (22) $12$ --- isosceles: height 4. (23) $\frac{4}{5}$ --- $48=60\sin\theta$. (24) $8 + 8 \sqrt{2}$ --- $\frac{ns^2}{4\tan(\pi/n)}$. (25) $30$ --- $K=rs$. (26) $20$ --- $\frac{1}{2}ab\sin C$. (27) $10 \sqrt{2 \sqrt{5} + 10}$ --- $\frac{n}{2}R^2\sin\frac{2\pi}{n}=\frac{5}{2}\cdot16\sin72^\circ$. (28) $\frac{3}{5}$ --- $\frac{1}{2}\cdot80\sin C=24$. (29) $\frac{63}{2}$ --- $7\cdot9\cdot\sin150^\circ=63\cdot\tfrac{1}{2}$. (30) $30$ --- $\frac{1}{2}bc\sin A$.

**Trigonometric Equations and Counting Solutions.** (1) $\cos\theta = \frac{\sqrt{3}}{2}$, so $\theta = \frac{\pi}{6}, \frac{11\pi}{6}$. (2) $u = 3\theta\in[0,6\pi)$: three periods, 2 each — **6**. (3) $(2\sin\theta+1)(\sin\theta-1) = 0$: $\sin\theta = -\frac{1}{2} \Rightarrow \theta = \frac{7\pi}{6},\frac{11\pi}{6}$; $\sin\theta=1\Rightarrow\theta=\frac{\pi}{2}$. Three solutions. (4) $u = 4\theta\in[0,8\pi)$: four periods — **8**. (5) $2\sin\theta\cos\theta = \cos\theta \Rightarrow \cos\theta(2\sin\theta-1) = 0$: $\theta = \frac{\pi}{2},\frac{3\pi}{2}$ (from $\cos\theta=0$) and $\theta = \frac{\pi}{6},\frac{5\pi}{6}$ (from $\sin\theta=\frac{1}{2}$). Four solutions — dividing by $\cos\theta$ would have lost two. (6) $2$ --- one in each of two quadrants. (7) $4$ --- halving the period doubles the count. (8) $6$ --- three full periods. (9) $1$ --- only $x=0$. (10) $3$ --- $\sin x=1$ (one) or $\sin x=-\frac{1}{2}$ (two). (11) $2$ --- period $\pi$, not $2\pi$. (12) $2$ --- $\tan x=1$. (13) $1$ --- only $x=0$ --- not a trig identity but a graph question. (14) $3$ --- $2\cos^2x-\cos x-1=0$. (15) $7$ --- count crossings of the line with the sine curve. (16) $2$ --- $\sqrt{2}\sin\left(x+\frac{\pi}{4}\right)=1$. (17) $4$ --- $\sin x=\pm\frac{\sqrt{3}}{2}$. (18) $3$ --- $\sin x(\sec x-1)=0$; $\cos x=0$ is excluded from the domain. (19) $4$ --- four zeros in that range. (20) $3$ --- reduce to a quadratic in $\sin x$. (21) $0$ --- out of range --- the trap. (22) $2$ --- $\sin2x=1$ gives $2x=\frac{\pi}{2}+2k\pi$, so $x=\frac{\pi}{4}$ and $x=\frac{5\pi}{4}$ --- a tangency, so both are easy to miss. (23) $4$ --- two per period over two periods. (24) $4$ --- $\sin x(2\cos x-1)=0$: $\sin x=0$ gives $0,\pi$; $\cos x=\frac{1}{2}$ gives $\frac{\pi}{3},\frac{5\pi}{3}$. (25) $2$ --- $x=0$ and $x=\pi$. (26) $4$ --- $\cos x(2\sin x-1)=0$. (27) $4$ --- $\cos x=\pm\frac{1}{\sqrt{2}}$. (28) $3$ --- $(2\sin x-1)(\sin x+1)=0$: $\sin x=\frac{1}{2}$ (two) or $\sin x=-1$ (one). (29) $4$ --- $3x=\pm x+2\pi k$ gives $x=k\pi$ and $x=\frac{k\pi}{2}$; union has 4 points. (30) $7$ --- the line $y=x/10$ meets $\sin x$ symmetrically about the origin.

**Product-to-Sum and Telescoping Trigonometry.** (1) $\cos50^\circ+\cos30^\circ = \cos50^\circ+\frac{\sqrt{3}}{2}$. (2) $\frac{2\cos30^\circ\sin20^\circ}{2\cos30^\circ\cos20^\circ} = \tan20^\circ$. (3) Same pairing: $44.5$. (4) $\sum_{k=1}^{6}\cos\frac{2k\pi}{7} = -1$ (all seventh roots of unity sum to 0; subtract the term $k=0$, which is 1). (5) Sum-to-product with $X = 3\theta$, $Y=\theta$: $2\sin\frac{4\theta}{2}\cos\frac{2\theta}{2} = 2\sin2\theta\cos\theta$. (6) $\frac{1}{8}$ --- multiply by $\sin20^\circ$; the doubling telescopes. (7) $\sin{\left(A - B \right)} + \sin{\left(A + B \right)}$ --- product to sum. (8) $\frac{1}{8}$ --- the same telescoping trick. (9) $\frac{\cos{\left(A - B \right)}}{2} + \frac{\cos{\left(A + B \right)}}{2}$ --- product to sum. (10) $\frac{89}{2}$ --- pair $k$ with $90-k$: each pair sums to 1. (11) $\frac{1}{8}$ --- telescope with $\sin\frac{\pi}{7}$. (12) $\frac{\cos{\left(A - B \right)}}{2} - \frac{\cos{\left(A + B \right)}}{2}$ --- product to sum. (13) $\frac{91}{2}$ --- pair $k$ with $90-k$, then handle $k=0$ and $k=90$ separately. (14) $1$ --- pair $k$ with $90-k$; each pair multiplies to 1, and $\tan45^\circ=1$. (15) $0$ --- the five 5th roots of unity have real parts summing to 0. (16) $\sin{\left(2 \theta \right)}$ --- $\sin(3\theta-\theta)$. (17) $\frac{1}{4}$ --- the golden-ratio product. (18) $44$ --- each term is 1. (19) $2 \cos{\left(A \right)} \cos{\left(B \right)}$ --- sum to product. (20) $\frac{3}{2}$ --- a standard identity. (21) $\sqrt{3}$ --- equals $\tan60^\circ$. (22) $\tan{\left(\frac{A}{2} + \frac{B}{2} \right)}$ --- sum to product in both numerator and denominator. (23) $- \frac{1}{2}$ --- real part of a roots-of-unity sum. (24) $-1$ --- the six nontrivial 7th roots have real parts summing to $-1$. (25) $\frac{\sqrt{7}}{8}$ --- $\frac{\sqrt{7}}{8}$. (26) $\frac{1}{8}$ --- multiply by $\sin20^\circ$ and telescope. (27) $\frac{\sqrt{3}}{8}$ --- $\frac{\sqrt{3}}{8}$ by the product telescoping identity. (28) $\frac{89}{2}$ --- pair $k^\circ$ with $(90-k)^\circ$; $\cos^2k+\sin^2k=1$. (29) $2$ --- common denominator gives $\frac{\sin2x}{\sin x\cos x}$. (30) $1$ --- pair $k^\circ$ with $(90-k)^\circ$: $\tan k\cot k=1$.