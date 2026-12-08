\newpage

# Geometry

Eighteen archetypes, and a foundation beneath them.

This chapter is last for a reason: it has the longest dependency chain, the highest variance, and it silently assumes the algebra of the previous chapter is frictionless. A student who is still thinking about how to solve a quadratic cannot simultaneously be looking for similar triangles.

Geometry is also where the contest's answer choices leak the most information. An answer of the form $a + b\sqrt{3}$ announces a 30-60-90 triangle. An answer with $\pi$ in it announces a circle you may have missed. Read the choices *before* you start.

The single most valuable habit in this chapter is **drawing the figure large, accurately, and once**. A cramped, inaccurate diagram is the source of most geometry losses, and redrawing costs a minute you will not have. Draw it big the first time.

---

## Foundations

### An honest note on what is assumed

The other foundations chapters in this book start from almost nothing — Well-Ordering, or the four counting moves — and build everything. Geometry cannot honestly be done that way at this length. A rigorous development from axioms takes a book of its own, and the twentieth century's verdict is that Euclid's own axioms were incomplete: he assumed, without saying so, facts about betweenness and continuity that Hilbert later had to make explicit in a list of twenty.

So this chapter is upfront about its starting line. **We assume:**

- The **parallel postulate**, in the form: through a point not on a line, exactly one parallel passes.
- The **congruence criteria** SAS, ASA, and SSS.
- The **area of a rectangle** is length times width, and area is additive over non-overlapping pieces.
- Basic betweenness and continuity facts that any accurate figure makes evident.

**Everything after this line is proved.** That includes the Pythagorean theorem, the inscribed angle theorem, power of a point, Ptolemy, Heron, the shoelace formula, and — the one that matters most pedagogically — the reason mass points work at all. Those are exactly the results the archetypes lean on, and until now this book stated all of them and proved none.

That is a real boundary, and drawing it in the right place is more honest than pretending to derive congruence from set theory.

### Parallels and the angle sum

\begin{theorem}[Angle sum of a triangle]
The angles of a triangle sum to $180^\circ$.
\end{theorem}

\begin{proof}
Given triangle $ABC$, draw through $A$ the line $\ell$ parallel to $BC$ — possible, and unique, by the parallel postulate.

The angles $\ell$ makes with $AB$ on one side and with $AC$ on the other are alternate angles with $\angle ABC$ and $\angle ACB$ respectively, hence equal to them. Those two angles together with $\angle BAC$ form a straight angle along $\ell$, so they sum to $180^\circ$.
\end{proof}

\begin{corollary}[Exterior angle]
An exterior angle of a triangle equals the sum of the two remote interior angles.
\end{corollary}

\begin{proof}
The exterior angle at $C$ is $180^\circ - \angle C = \angle A + \angle B$.
\end{proof}

\begin{corollary}[Polygon angle sum]
A convex $n$-gon has interior angle sum $(n-2)\cdot180^\circ$.
\end{corollary}

\begin{proof}
Triangulate from one vertex: the diagonals from a single vertex cut the $n$-gon into $n-2$ triangles, and the angles of those triangles together account for exactly the polygon's interior angles.
\end{proof}

### Area, and the theorem that generates similarity

\begin{definition}[The area bracket]
For a polygon $P$, write $[P]$ for its area. In particular $[ABC]$ denotes the area of triangle $ABC$, and $[ABCD]$ the area of quadrilateral $ABCD$.
\end{definition}

**This bracket is the most useful piece of notation in the chapter**, and not merely an abbreviation. Writing $\frac{[ADE]}{[ABC]}$ rather than "the ratio of the areas" invites you to look for a shared base or a shared height, which is where almost every area problem on the AMC is won. Note that $[AB]$ is never used for a segment length in this book; a length is written $AB$, without brackets.

\begin{proposition}[Triangle area]
A triangle with base $b$ and corresponding height $h$ has area $\frac{1}{2} bh$.
\end{proposition}

\begin{proof}
A right triangle is half of a rectangle, cut along a diagonal into two congruent pieces (SSS), so its area is $\frac{1}{2}bh$. A general triangle is either the sum or the difference of two right triangles, according to whether the foot of the altitude falls inside or outside the base; in both cases the areas combine to $\frac{1}{2} bh$.
\end{proof}

\begin{lemma}[Triangles with the same height]
Two triangles with the same height have areas in the ratio of their bases.
\end{lemma}

\begin{proof}
Both areas are $\frac{1}{2}(\text{base})h$ with the same $h$; the $\frac{1}{2} h$ cancels in the ratio.
\end{proof}

This little lemma is the engine of the whole chapter. It proves the basic proportionality theorem, which proves similarity, which proves the Pythagorean theorem; and it proves Ceva, which is why mass points work. Almost everything below is downstream of it.

\begin{theorem}[Basic Proportionality Theorem]
In triangle $ABC$, let $D$ lie on $AB$ and $E$ on $AC$ with $DE \parallel BC$. Then
$$\frac{AD}{DB} = \frac{AE}{EC}.$$
\end{theorem}

\begin{proof}
Compare areas. Triangles $ADE$ and $BDE$ share the vertex $E$ and have bases $AD$ and $DB$ along the same line $AB$, hence the same height from $E$:
$$\frac{[ADE]}{[BDE]} = \frac{AD}{DB}.$$
Triangles $ADE$ and $CDE$ share the vertex $D$ and have bases $AE$ and $EC$ along $AC$:
$$\frac{[ADE]}{[CDE]} = \frac{AE}{EC}.$$
Now the key step: $[BDE] = [CDE]$, because these two triangles share the base $DE$, and their apexes $B$ and $C$ lie on a line parallel to $DE$ — hence at equal distance from it.

The two right-hand sides therefore have equal left-hand sides, so $\frac{AD}{DB} = \frac{AE}{EC}$.
\end{proof}

\begin{theorem}[AA similarity]
If $\angle A = \angle A'$ and $\angle B = \angle B'$, then triangles $ABC$ and $A'B'C'$ have proportional sides:
$$\frac{AB}{A'B'} = \frac{AC}{A'C'} = \frac{BC}{B'C'}.$$
\end{theorem}

\begin{proof}
The third angles agree automatically, since the angle sum is $180^\circ$.

If $AB = A'B'$ the triangles are congruent by ASA and there is nothing to prove. Otherwise assume $AB > A'B'$ and mark $D$ on $AB$ with $AD = A'B'$, and $E$ on $AC$ with $AE = A'C'$.

Triangles $ADE$ and $A'B'C'$ are congruent by SAS ($AD = A'B'$, $AE = A'C'$, included angle $\angle A = \angle A'$). Hence $\angle ADE = \angle B' = \angle B$. Since $\angle ADE$ and $\angle ABC$ are equal corresponding angles, $DE \parallel BC$.

By the Basic Proportionality Theorem, $\frac{AD}{DB} = \frac{AE}{EC}$, which rearranges to $\frac{AD}{AB} = \frac{AE}{AC}$, i.e. $\frac{A'B'}{AB} = \frac{A'C'}{AC}$. Repeating the argument from vertex $B$ gives the third ratio.
\end{proof}

\begin{theorem}[Areas scale as the square]
If two triangles are similar with ratio $k$, their areas are in ratio $k^2$.
\end{theorem}

\begin{proof}
Similarity multiplies every length by $k$ — in particular both a base and its corresponding height. So the area $\frac{1}{2}bh$ is multiplied by $k\cdot k = k^2$.
\end{proof}

**Learn this as $k^1$ for lengths, $k^2$ for areas, $k^3$ for volumes**, and learn it now, because confusing $k$ with $k^2$ is the single most common error in the chapter.

### The Pythagorean theorem

\begin{theorem}[Pythagoras]
In a triangle with a right angle at $C$, $\;a^2+b^2 = c^2$.
\end{theorem}

\begin{proof}
Drop the altitude from $C$ to the hypotenuse $AB$, with foot $H$. This is the configuration worth memorizing whole.

Triangles $ACH$ and $ABC$ share the angle at $A$, and both have a right angle ($\angle AHC$ and $\angle ACB$). By AA they are similar, so
$$\frac{AC}{AB} = \frac{AH}{AC} \implies b^2 = AC^2 = AB\cdot AH = c\cdot AH.$$
Identically, triangles $BCH$ and $BAC$ are similar, giving $a^2 = c\cdot BH$.

Add:
$$a^2+b^2 = c(AH+BH) = c\cdot AB = c^2,$$
since $H$ lies between $A$ and $B$.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.05]
  \coordinate (A) at (0,0);
  \coordinate (B) at (6,0);
  \coordinate (C) at (1.8,2.7495);
  \coordinate (H) at (1.8,0);
  \draw[thick] (A)--(B)--(C)--cycle;
  \draw[thick,atlasblue] (C)--(H);
  \draw[atlasblue!55] ($(H)+(0,0.26)$) -- ($(H)+(-0.26,0.26)$) -- ($(H)+(-0.26,0)$);
  \draw[atlasamber!75] ($(C)!0.32cm!(A)$) -- ($($(C)!0.32cm!(A)$)+($(C)!0.32cm!(B)$)-(C)$) -- ($(C)!0.32cm!(B)$);
  \node[below left]  at (A) {$A$};
  \node[below right] at (B) {$B$};
  \node[above]       at (C) {$C$};
  \node[below]       at (H) {$H$};
  \node[below] at ($(A)!0.5!(H)$) {$p$};
  \node[below] at ($(H)!0.5!(B)$) {$q$};
  \node[right, atlasblue] at ($(C)!0.5!(H)$) {$h$};
  \node[above left]  at ($(A)!0.5!(C)$) {$b$};
  \node[above right] at ($(C)!0.5!(B)$) {$a$};
\end{tikzpicture}
\end{center}

\begin{center}\small The altitude $CH$ splits the hypotenuse into $p = AH$ and $q = BH$, with $p+q=c$. The right angle is at $C$ (amber); the altitude meets $AB$ at a right angle (blue).\end{center}

That proof is worth more than the theorem. It shows that Pythagoras is *a corollary of similar triangles* — and it hands you the geometric-mean relations $b^2 = c\cdot AH$ and $a^2 = c\cdot BH$ and $h^2 = AH\cdot BH$ as by-products, which the contest uses at least as often as $a^2+b^2=c^2$ itself.

\begin{corollary}[Geometric mean relations]
With the altitude $h = CH$ dividing the hypotenuse into $p = AH$ and $q = BH$:
$$h^2 = pq, \qquad b^2 = cp, \qquad a^2 = cq.$$
\end{corollary}

\begin{proof}
The last two are in the proof above. For the first, triangles $ACH$ and $CBH$ are both similar to $ABC$, hence to each other, giving $\frac{AH}{CH} = \frac{CH}{BH}$.
\end{proof}

\begin{theorem}[Converse of Pythagoras]
If $a^2+b^2 = c^2$ then the angle opposite $c$ is right.
\end{theorem}

\begin{proof}
Construct a \emph{separate} right triangle with legs $a$ and $b$. Its hypotenuse is $\sqrt{a^2+b^2} = c$ by the forward direction. So the two triangles have all three sides equal and are congruent by SSS. Congruent triangles have equal angles, so the original triangle's angle opposite $c$ is right.
\end{proof}

**The converse is a discovery tool, not a formality.** It lets you *find* right angles you were never given — see a $5$, $12$, $13$ anywhere in a figure and you have found a right angle for free.

### The triangle inequality

\begin{lemma}
In a triangle, the greater angle lies opposite the greater side.
\end{lemma}

\begin{proof}
Suppose $AC > AB$ in triangle $ABC$. Mark $D$ on $AC$ with $AD = AB$. Triangle $ABD$ is isosceles, so $\angle ABD = \angle ADB$.

Now $\angle ADB$ is an exterior angle of triangle $BDC$, so $\angle ADB = \angle DBC + \angle C > \angle C$. And $\angle ABC = \angle ABD + \angle DBC > \angle ABD = \angle ADB$. Chaining, $\angle ABC > \angle C$ — the angle opposite the longer side $AC$ exceeds the one opposite $AB$.
\end{proof}

\begin{theorem}[Triangle inequality]
In any triangle, $AB + AC > BC$.
\end{theorem}

\begin{proof}
Extend $BA$ beyond $A$ to $D$ with $AD = AC$. Then $BD = BA + AD = AB+AC$.

Triangle $ACD$ is isosceles, so $\angle ADC = \angle ACD$. Since $A$ lies between $B$ and $D$, the ray $CA$ lies inside $\angle BCD$, so
$$\angle BCD = \angle BCA + \angle ACD > \angle ACD = \angle ADC = \angle BDC.$$
In triangle $BCD$, the greater angle $\angle BCD$ lies opposite the greater side, so $BD > BC$ by the lemma. Hence $AB+AC > BC$.
\end{proof}

\begin{corollary}[The range of the third side]
If two sides are $a$ and $b$, the third side $c$ satisfies $|a-b| < c < a+b$.
\end{corollary}

\begin{proof}
The upper bound is the theorem. For the lower, apply the theorem to the other pairings: $c + b > a$ gives $c > a-b$, and $c+a>b$ gives $c > b-a$.
\end{proof}

### Circles

\begin{theorem}[Inscribed Angle Theorem]
An angle inscribed in a circle is half the central angle subtending the same arc.
\end{theorem}

\begin{proof}
Let $\angle ABC$ be inscribed, with $O$ the centre. Three cases, and the first does all the work.

\emph{Case 1: $BO$ lies along one side, say $BC$ passes through $O$.}

Then $OA = OB = r$, so triangle $OAB$ is isosceles and $\angle OAB = \angle OBA = \theta$, where $\theta = \angle ABC$. The angle $\angle AOC$ is exterior to triangle $OAB$ at $O$, so by the exterior angle corollary
$$\angle AOC = \angle OAB + \angle OBA = 2\theta.$$
That is the claim.

\emph{Case 2: $O$ lies inside $\angle ABC$.}

Draw the diameter from $B$ through $O$, meeting the circle at $D$. It splits $\angle ABC$ into $\angle ABD$ and $\angle DBC$, and splits the arc likewise. Case 1 applies to each half; adding the two results gives the whole.

\emph{Case 3: $O$ lies outside $\angle ABC$.}

Draw the same diameter $BD$. Now $\angle ABC$ is the \emph{difference} $\angle DBC - \angle DBA$ rather than the sum. Case 1 applies to each; subtracting gives the result.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.25]
  \def\r{1.9}
  \coordinate (O) at (0,0);
  \coordinate (B) at (-\r,0);
  \coordinate (C) at (\r,0);
  \coordinate (A) at (55:\r);
  \draw[thick] (O) circle (\r);
  \draw[thick] (B)--(A)--(C);
  \draw[thick,atlasblue] (B)--(C);
  \draw[thick,atlasamber] (O)--(A);
  \fill (O) circle (1.1pt);
  \node[below] at (O) {$O$};
  \node[left]  at (B) {$B$};
  \node[right] at (C) {$C$};
  \node[above right] at (A) {$A$};
  \node[atlasblue]  at (-1.05,0.30) {$\theta$};
  \node[atlasamber] at (0.42,0.26) {$2\theta$};
  \draw[atlasblue]  ($(B)+(0.42,0)$) arc (0:27:0.42);
  \draw[atlasamber] ($(O)+(0.34,0)$) arc (0:55:0.34);
\end{tikzpicture}
\end{center}

\begin{center}\small Case 1, where $BC$ is a diameter. Triangle $OAB$ is isosceles ($OA=OB=r$), so $\angle OAB = \angle OBA = \theta$; the exterior angle at $O$ is then $2\theta$. Cases 2 and 3 add or subtract two copies of this picture.\end{center}

\begin{corollary}[Thales]
An angle inscribed in a semicircle is a right angle.
\end{corollary}

\begin{proof}
The subtended arc is a semicircle, with central angle $180^\circ$; half of that is $90^\circ$.
\end{proof}

\begin{corollary}[Equal angles on equal arcs]
Two inscribed angles subtending the same arc are equal.
\end{corollary}

\begin{proof}
Each is half the same central angle.
\end{proof}

**That corollary is where similarity comes from on a circle.** Two equal angles is AA, and AA is proportional sides. Every proof below is this observation, repeated.

\begin{theorem}[Cyclic quadrilateral criterion]
A convex quadrilateral $ABCD$ is cyclic if and only if $\angle A + \angle C = 180^\circ$.
\end{theorem}

\begin{proof}
($\Rightarrow$) If the four points lie on a circle, $\angle A$ and $\angle C$ are inscribed angles subtending the two arcs $BCD$ and $BAD$, which together make $360^\circ$. Each angle is half its arc, so the two angles sum to $180^\circ$.

($\Leftarrow$) Suppose $\angle A + \angle C = 180^\circ$. Draw the circle through $A$, $B$, $D$ — three non-collinear points determine a unique circle. If $C$ were outside this circle, the segment $BC$ or $DC$ would cross it, and the angle at $C$ would be strictly smaller than the angle at the crossing point $C'$ on the circle; but $\angle A + \angle C' = 180^\circ$ by the forward direction, forcing $\angle C < \angle C'$ and contradicting $\angle A+\angle C = 180^\circ$. Symmetrically $C$ cannot lie inside. So $C$ lies on the circle.
\end{proof}

**The reverse direction is the valuable one.** If you can show $\angle A + \angle C = 180^\circ$, or that two points subtend equal angles at two others, the four points are concyclic — and the entire circle toolkit applies to a figure that never mentioned a circle.

\begin{lemma}[Tangent-chord angle]
The angle between a tangent at $T$ and a chord $TA$ equals the inscribed angle subtending $TA$ from the other arc.
\end{lemma}

\begin{proof}
Let the tangent at $T$ make angle $\phi$ with chord $TA$, and let $O$ be the centre. The radius $OT$ is perpendicular to the tangent, so $\angle OTA = 90^\circ - \phi$. Triangle $OTA$ is isosceles ($OT = OA = r$), so $\angle OAT = 90^\circ-\phi$ too, and the central angle is
$$\angle TOA = 180^\circ - 2(90^\circ - \phi) = 2\phi.$$
The inscribed angle subtending $TA$ is half the central angle, namely $\phi$.
\end{proof}

\begin{theorem}[Power of a Point]
Let $P$ be a point and $\Gamma$ a circle. For every line through $P$ meeting $\Gamma$ at $A$ and $B$, the product $PA\cdot PB$ is the same.
\end{theorem}

\begin{proof}
\emph{Case 1: $P$ inside.} Let chords $AB$ and $CD$ meet at $P$. Compare triangles $APC$ and $DPB$: the angles at $P$ are vertical hence equal, and $\angle CAP = \angle CAB = \angle CDB = \angle PDB$ because both are inscribed angles subtending arc $CB$. So the triangles are similar by AA, giving
$$\frac{PA}{PD} = \frac{PC}{PB} \implies PA\cdot PB = PC\cdot PD.$$

\emph{Case 2: $P$ outside, two secants} $PAB$ and $PCD$. Triangles $PAC$ and $PDB$ share the angle at $P$. Since $ABDC$ is cyclic, $\angle CAB + \angle CDB = 180^\circ$; and $\angle PAC = 180^\circ - \angle CAB$, so $\angle PAC = \angle CDB = \angle PDB$. AA again, so
$$\frac{PA}{PD} = \frac{PC}{PB}\implies PA\cdot PB = PC\cdot PD.$$

\emph{Case 3: tangent and secant.} Let $PT$ be tangent and $PAB$ a secant. Triangles $PTA$ and $PBT$ share the angle at $P$, and by the tangent-chord lemma $\angle PTA = \angle TBA = \angle PBT$. So they are similar, giving
$$\frac{PT}{PB} = \frac{PA}{PT} \implies PT^2 = PA\cdot PB.$$
The tangent case is the limit of the secant case as the two intersections merge.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=0.92]
  \def\r{1.55}
  % Case 1: P inside
  \begin{scope}
    \draw[thick] (0,0) circle (\r);
    \coordinate (A) at (145:\r); \coordinate (B) at (-40:\r);
    \coordinate (C) at (205:\r); \coordinate (D) at (35:\r);
    \coordinate (P) at (intersection of A--B and C--D);
    \draw[thick,atlasblue] (A)--(B);
    \draw[thick,atlasamber] (C)--(D);
    \fill (P) circle (1.1pt);
    \node[above left] at (A) {$A$}; \node[below right] at (B) {$B$};
    \node[below left] at (C) {$C$}; \node[above right] at (D) {$D$};
    \node[above right=1pt] at (P) {$P$};
    \node at (0,-2.15) {\small $PA\cdot PB = PC\cdot PD$};
  \end{scope}
  % Case 2: P outside, two secants
  \begin{scope}[xshift=5.0cm]
    \draw[thick] (0,0) circle (\r);
    \coordinate (P) at (-3.1,0);
    \coordinate (A) at (150:\r); \coordinate (B) at (18:\r);
    \coordinate (C) at (210:\r); \coordinate (D) at (-18:\r);
    \draw[thick,atlasblue] (P)--(B);
    \draw[thick,atlasamber] (P)--(D);
    \fill (P) circle (1.1pt);
    \node[left] at (P) {$P$};
    \node[above left] at (A) {$A$}; \node[above right] at (B) {$B$};
    \node[below left] at (C) {$C$}; \node[below right] at (D) {$D$};
    \node at (-0.7,-2.15) {\small $PA\cdot PB = PC\cdot PD$};
  \end{scope}
  % Case 3: tangent and secant
  \begin{scope}[xshift=10.2cm]
    \draw[thick] (0,0) circle (\r);
    \coordinate (P) at (-3.1,0);
    \coordinate (T) at (150:\r);
    \coordinate (A) at (196:\r); \coordinate (B) at (-8:\r);
    \draw[thick,atlasblue] (P)--(B);
    \draw[thick,atlasamber] (P)--(T);
    \draw[atlasamber!55] (0,0)--(T);
    \fill (P) circle (1.1pt);
    \node[left] at (P) {$P$};
    \node[above left] at (T) {$T$};
    \node[below left] at (A) {$A$}; \node[right] at (B) {$B$};
    \node at (-0.7,-2.15) {\small $PT^2 = PA\cdot PB$};
  \end{scope}
\end{tikzpicture}
\end{center}

\begin{center}\small One theorem, three configurations. The tangent case is the secant case in the limit as $A$ and $B$ merge at $T$.\end{center}

**Power of a point is a corollary of the inscribed angle theorem, not a separate fact.** Three configurations, one theorem, one proof technique repeated three times: find the equal inscribed angles, get AA, read off the proportion.

\begin{theorem}[Ptolemy]
For a cyclic quadrilateral $ABCD$,
$$AC\cdot BD = AB\cdot CD + BC\cdot AD.$$
\end{theorem}

\begin{proof}
Construct the point $K$ on diagonal $AC$ with $\angle ABK = \angle DBC$.

Triangles $ABK$ and $DBC$: we have $\angle ABK = \angle DBC$ by construction, and $\angle BAK = \angle BAC = \angle BDC$ since both subtend arc $BC$. So they are similar by AA, giving
$$\frac{AK}{DC} = \frac{AB}{DB} \implies AK\cdot DB = AB\cdot DC.$$

Triangles $KBC$ and $ABD$: adding $\angle KBC$ to both sides of $\angle ABK = \angle DBC$ gives $\angle ABD = \angle KBC$; and $\angle BCK = \angle BCA = \angle BDA$, both subtending arc $AB$. So they are similar, giving
$$\frac{KC}{AD} = \frac{BC}{BD} \implies KC\cdot BD = AD\cdot BC.$$

Add the two boxed products, and use $AK + KC = AC$ since $K$ lies on $AC$:
$$AC\cdot BD = (AK+KC)\cdot BD = AB\cdot CD + AD\cdot BC. \qedhere$$
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.3]
  \def\r{1.75}
  \coordinate (O) at (0,0);
  \coordinate (A) at (162:\r);
  \coordinate (B) at (58:\r);
  \coordinate (C) at (-28:\r);
  \coordinate (D) at (238:\r);
  \draw[thick] (O) circle (\r);
  \draw[thick] (A)--(B)--(C)--(D)--cycle;
  \draw[thick,atlasblue] (A)--(C);
  \draw[thick,atlasblue] (B)--(D);
  \coordinate (K) at ($(A)!0.5785!(C)$);
  \draw[thick,atlasamber] (B)--(K);
  \fill[atlasamber] (K) circle (1.2pt);
  \node[above left]  at (A) {$A$};
  \node[above right] at (B) {$B$};
  \node[right]       at (C) {$C$};
  \node[below left]  at (D) {$D$};
  \node[atlasamber, below right=-1pt] at (K) {$K$};
\end{tikzpicture}
\end{center}

\begin{center}\small $K$ is placed on diagonal $AC$ so that $\angle ABK = \angle DBC$. That single construction makes $ABK \sim DBC$ and $KBC \sim ABD$ simultaneously, and the two resulting products add to Ptolemy.\end{center}

That construction — manufacture the point that creates two similar triangles — is not something a student invents under time pressure, and it is not meant to be. Ptolemy is a *tool to recognize*, and the proof is here so it is not magic.

### Heron's formula

\begin{theorem}[Heron]
A triangle with sides $a,b,c$ and semiperimeter $s = \frac{a+b+c}{2}$ has area
$$K = \sqrt{s(s-a)(s-b)(s-c)}.$$
\end{theorem}

\begin{proof}
Drop the altitude $h$ from $C$ to side $AB$ of length $c$, splitting $c$ into $p$ (adjacent to $A$) and $q = c - p$.

By Pythagoras on the two right triangles,
$$h^2 = b^2 - p^2 \qquad\text{and}\qquad h^2 = a^2 - (c-p)^2.$$
Equate and solve for $p$:
$$b^2 - p^2 = a^2 - c^2 + 2cp - p^2 \implies p = \frac{b^2-a^2+c^2}{2c}.$$
Now $K = \frac{1}{2} ch$, so $16K^2 = 4c^2h^2 = 4c^2\left(b^2 - p^2\right) = 4c^2b^2 - (b^2-a^2+c^2)^2$.

That is a difference of squares:
$$16K^2 = \left(2cb - b^2+a^2-c^2\right)\left(2cb+b^2-a^2+c^2\right) = \left(a^2 - (b-c)^2\right)\left((b+c)^2 - a^2\right).$$
Factor each as a difference of squares again:
$$16K^2 = (a-b+c)(a+b-c)(b+c-a)(b+c+a).$$
Finally $a+b+c = 2s$, $-a+b+c = 2(s-a)$, $a-b+c = 2(s-b)$, $a+b-c = 2(s-c)$, so the right side is $16s(s-a)(s-b)(s-c)$. Divide by 16 and take the positive square root.
\end{proof}

Notice the proof never used trigonometry — deliberately, since the Trigonometry chapter comes after this one and would make the argument circular. It is pure Pythagoras and algebra.

### Ceva's theorem — why mass points work

The book has until now presented mass points as "place masses so the cevians balance," which is a recipe, not a reason. Here is the reason.

\begin{theorem}[Ceva]
In triangle $ABC$, let $D$, $E$, $F$ lie on $BC$, $CA$, $AB$. The cevians $AD$, $BE$, $CF$ are concurrent if and only if
$$\frac{AF}{FB}\cdot\frac{BD}{DC}\cdot\frac{CE}{EA} = 1.$$
\end{theorem}

\begin{proof}
($\Rightarrow$) Suppose they meet at $P$. Using the same-height lemma twice,
$$\frac{AF}{FB} = \frac{[AFC]}{[BFC]} \qquad\text{and}\qquad \frac{AF}{FB} = \frac{[AFP]}{[BFP]},$$
since both pairs share a height over the line $AB$. Subtracting numerators and denominators of equal ratios preserves the ratio, so
$$\frac{AF}{FB} = \frac{[AFC]-[AFP]}{[BFC]-[BFP]} = \frac{[APC]}{[BPC]}.$$
By the same argument at the other two vertices,
$$\frac{BD}{DC} = \frac{[APB]}{[APC]}, \qquad \frac{CE}{EA} = \frac{[BPC]}{[APB]}.$$
Multiply all three: every area appears once in a numerator and once in a denominator, so the product is $1$.

($\Leftarrow$) Suppose the product is 1. Let $AD$ and $BE$ meet at $P$, and let $CP$ extended meet $AB$ at $F'$. By the forward direction the product with $F'$ is 1, so $\frac{AF'}{F'B} = \frac{AF}{FB}$. A point dividing segment $AB$ in a given ratio is unique, so $F' = F$ and the three cevians concur.
\end{proof}

\begin{theorem}[Mass points are justified]
Assign masses $m_A, m_B, m_C$ to the vertices. Let $D$ on $BC$ be the balance point of $m_B$ and $m_C$, so $\frac{BD}{DC} = \frac{m_C}{m_B}$, and similarly define $E$, $F$. Then $AD$, $BE$, $CF$ concur, and the intersection $P$ satisfies
$$\frac{AP}{PD} = \frac{m_B+m_C}{m_A}.$$
\end{theorem}

\begin{proof}
The Ceva product is
$$\frac{AF}{FB}\cdot\frac{BD}{DC}\cdot\frac{CE}{EA} = \frac{m_B}{m_A}\cdot\frac{m_C}{m_B}\cdot\frac{m_A}{m_C} = 1,$$
so by Ceva the cevians concur. Each mass appears once upstairs and once downstairs — that telescoping cancellation \emph{is} why the recipe works.

For the ratio: $D$ carries the combined mass $m_B+m_C$ placed at the balance point of $B$ and $C$, so the system $\{B, C\}$ may be replaced by a single mass $m_B+m_C$ at $D$ without changing the centre of mass. The centre of mass of $\{A, D\}$ then lies on segment $AD$ at the point $P$ balancing $m_A$ against $m_B+m_C$, which is exactly $\frac{AP}{PD} = \frac{m_B+m_C}{m_A}$. Since the centre of mass of all three points is independent of the order of combination, this same $P$ lies on all three cevians.
\end{proof}

**So mass points are not a physics analogy — they are Ceva's theorem plus the associativity of the centre of mass.** The lever rule is the same weighted-average lever rule from the Algebra chapter; the new content is that combining in a different order lands on the same point, which is what makes the cevians concur.

\begin{corollary}[The centroid divides each median $2:1$]
\end{corollary}

\begin{proof}
Medians are the case $m_A = m_B = m_C = 1$: each midpoint is the balance point of two unit masses. Then $\frac{AP}{PD} = \frac{1+1}{1} = 2$.
\end{proof}

### Three results about cevians

\begin{theorem}[Angle Bisector Theorem]
In triangle $ABC$, let the bisector of $\angle A$ meet $BC$ at $D$. Then
$$\frac{BD}{DC} = \frac{AB}{AC}.$$
\end{theorem}

\begin{proof}
Draw the line through $C$ parallel to $AD$, and let it meet ray $BA$ at $E$.

Because $AD \parallel EC$ and $BE$ is a transversal, $\angle BAD = \angle AEC$ (corresponding angles). Because $AD\parallel EC$ and $AC$ is a transversal, $\angle DAC = \angle ACE$ (alternate angles). But $AD$ bisects $\angle A$, so $\angle BAD = \angle DAC$ — and therefore $\angle AEC = \angle ACE$, making triangle $ACE$ isosceles with
$$AE = AC.$$
Now apply the Basic Proportionality Theorem to triangle $BEC$ with the line $AD \parallel EC$:
$$\frac{BD}{DC} = \frac{BA}{AE} = \frac{AB}{AC}. \qedhere$$
\end{proof}

**No trigonometry, and that is deliberate** — the usual proof divides two area expressions containing $\sin\frac{A}{2}$, which would make this chapter depend on the next one. The parallel line avoids the debt entirely.

\begin{corollary}[Converse]
If $D$ on $BC$ satisfies $\frac{BD}{DC} = \frac{AB}{AC}$, then $AD$ bisects $\angle A$.
\end{corollary}

\begin{proof}
Let $AD'$ be the actual bisector, meeting $BC$ at $D'$. By the theorem $\frac{BD'}{D'C} = \frac{AB}{AC} = \frac{BD}{DC}$. A point dividing a fixed segment in a given ratio is unique, so $D = D'$.
\end{proof}

**This is why the incircle exists where it does.** The three angle bisectors concur at the incentre, and the Inscribed and Circumscribed Circles archetype leans on that fact; the theorem above is what licenses it, via Ceva.

\begin{theorem}[Menelaus]
Let a line meet the sides $BC$, $CA$, $AB$ of triangle $ABC$ — or their extensions — at $D$, $E$, $F$ respectively, none of them a vertex. Then
$$\frac{BD}{DC}\cdot\frac{CE}{EA}\cdot\frac{AF}{FB} = 1,$$
with the lengths unsigned, and with an \emph{odd} number of the three points lying outside their segments.
\end{theorem}

\begin{proof}
Drop perpendiculars from $A$, $B$, $C$ to the transversal line, with feet $A'$, $B'$, $C'$ and lengths $\alpha = AA'$, $\beta = BB'$, $\gamma = CC'$.

Triangles $BB'D$ and $CC'D$ each have a right angle at the foot, and their angles at $D$ are vertical (or equal), so they are similar by AA. Hence
$$\frac{BD}{DC} = \frac{\beta}{\gamma}.$$
The same argument on the other two pairs gives $\frac{CE}{EA} = \frac{\gamma}{\alpha}$ and $\frac{AF}{FB} = \frac{\alpha}{\beta}$. Multiply:
$$\frac{\beta}{\gamma}\cdot\frac{\gamma}{\alpha}\cdot\frac{\alpha}{\beta} = 1.$$
For the parity claim: a line not through a vertex either misses the triangle's interior entirely — cutting one side and two extensions — or crosses it, cutting two sides and one extension. Either way the number of points outside is odd, which is precisely what distinguishes Menelaus from Ceva.
\end{proof}

**Ceva and Menelaus are the same equation with opposite parity.** Ceva's product is 1 for three *concurrent cevians*; Menelaus's product is 1 for three *collinear points*. Concurrency and collinearity are dual, and the two theorems are the cleanest place in this book to see it. Note also what this buys: the Mass Points archetype explicitly fails on a line joining two side-points, and Menelaus is the tool that handles exactly that case.

\begin{theorem}[Stewart]
Let $D$ lie on side $BC$ of triangle $ABC$, with
$$BD = m, \quad DC = n, \quad AD = d, \quad BC = a = m+n, \quad AB = c, \quad AC = b.$$
Then
$$b^2m + c^2n = a\left(d^2+mn\right).$$
\end{theorem}

\begin{proof}
Coordinates make this a computation. Put $D$ at the origin with $BC$ along the $x$-axis, so
$$B = (-m,\,0), \qquad C = (n,\,0), \qquad A = (x,\,y)$$
for some $x,y$. Then by the distance formula,
$$c^2 = (x+m)^2+y^2, \qquad b^2 = (x-n)^2+y^2, \qquad d^2 = x^2+y^2.$$
Now compute the left side directly:
$$\begin{aligned}
b^2m + c^2n &= m\left[(x-n)^2+y^2\right] + n\left[(x+m)^2+y^2\right]\\
&= m\left(x^2-2nx+n^2\right) + n\left(x^2+2mx+m^2\right) + (m+n)y^2\\
&= (m+n)x^2 + (m+n)y^2 + \left(-2mnx + 2mnx\right) + mn^2+nm^2\\
&= (m+n)\left(x^2+y^2\right) + mn(m+n)\\
&= a\left(d^2+mn\right).
\end{aligned}$$
The cross terms in $x$ cancel, which is the whole trick.
\end{proof}

**Stewart is the general cevian-length formula**, and the two famous cases fall out of it: put $m=n=\frac{a}{2}$ and it gives the median length; combine it with the Angle Bisector Theorem's ratio and it gives the bisector length. The mnemonic generations of students have used is *man + dad = bmb + cnc*, which is $m\cdot a\cdot n + d\cdot a\cdot d = b\cdot m\cdot b + c\cdot n\cdot c$ — the same equation rearranged.

### Coordinates

\begin{theorem}[Shoelace, triangle case]
The triangle with vertices $(x_1,y_1)$, $(x_2,y_2)$, $(x_3,y_3)$ has area
$$K = \tfrac{1}{2}\left|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\right|.$$
\end{theorem}

\begin{proof}
Translation changes no area, so translate the first vertex to the origin: replace $(x_i,y_i)$ by $(x_i - x_1, y_i-y_1)$. Both sides of the claimed identity are unchanged — the right side because the expression is a determinant that is invariant under this substitution, as expanding confirms.

So it suffices to prove that the triangle with vertices $(0,0)$, $(a,b)$, $(c,d)$ has area $\frac{1}{2}|ad-bc|$.

Take $(0,0)$ and $(a,b)$ as the base, of length $\sqrt{a^2+b^2}$. The line through them is $bx - ay = 0$, so by the point-to-line distance formula the height from $(c,d)$ is
$$h = \frac{|bc-ad|}{\sqrt{a^2+b^2}}.$$
Therefore
$$K = \tfrac{1}{2}\cdot\sqrt{a^2+b^2}\cdot\frac{|ad-bc|}{\sqrt{a^2+b^2}} = \tfrac{1}{2}|ad-bc|,$$
the radicals cancelling.
\end{proof}

\begin{corollary}[Collinearity test]
Three points are collinear exactly when the shoelace expression is zero.
\end{corollary}

\begin{proof}
A degenerate triangle has zero area, and conversely zero area forces the three points onto a line.
\end{proof}

\begin{theorem}[Shoelace, general polygon]
A simple polygon with vertices $(x_1,y_1),\dots,(x_n,y_n)$ listed in order has area
$$K = \tfrac{1}{2}\left|\sum_{i=1}^{n}\left(x_iy_{i+1} - x_{i+1}y_i\right)\right|, \qquad (x_{n+1},y_{n+1}) = (x_1,y_1).$$
\end{theorem}

\begin{proof}
Triangulate the polygon from vertex 1 into $n-2$ triangles and apply the triangle case to each. Summing, every internal diagonal contributes its term twice with opposite signs and cancels, leaving exactly the boundary terms. The order of the vertices matters: reversing it flips the sign, which the absolute value absorbs.
\end{proof}

**The vertices must be in order around the polygon.** Feeding shoelace a scrambled vertex list returns a confident wrong answer, with no warning. That is the trap this archetype exists to prevent.

---

## Similar Triangles

\begin{trigger}
Parallel lines cutting a triangle. A triangle inside a triangle sharing an angle. A cevian. A shadow. Any figure with two angles visibly equal. Also, and most importantly: \emph{any} problem where a length is unknown and a ratio is available.
\end{trigger}

### Theory

\begin{theorem}[AA and its consequences]
If two triangles have two pairs of equal angles, then corresponding sides are proportional with some ratio $k$, and the areas are in ratio $k^2$.
\end{theorem}

\begin{proof}
Both statements are proved in the foundations chapter.
\end{proof}

This is the workhorse of the entire chapter. If you learn one thing here, learn to see similar triangles reflexively.

\begin{proposition}[Where similarity comes from]
Two configurations manufacture AA almost automatically:
\begin{enumerate}
\item Parallel lines, via equal corresponding angles.
\item Two inscribed angles subtending the same arc.
\end{enumerate}
\end{proposition}

\begin{proof}
The first is the parallel postulate's alternate-angle consequence; the second is the inscribed angle theorem's corollary.
\end{proof}

**So every pair of parallel lines in a figure is an invitation, and so is every circle.** Those two sentences generate most of the similarity you will ever need on this contest.

\begin{corollary}[The altitude configuration]
In a right triangle, the altitude to the hypotenuse creates two triangles similar to each other and to the original, giving $h^2 = pq$, $b^2 = cp$, $a^2 = cq$.
\end{corollary}

\begin{proof}
Proved in the foundations chapter, where it was used to prove the Pythagorean theorem itself.
\end{proof}

Memorize that configuration whole. It appears constantly, and it is the reason Pythagoras is true.

### Worked examples

\begin{example}
\emph{In triangle $ABC$, $DE \parallel BC$ with $D$ on $AB$ and $E$ on $AC$. If $AD = 3$, $DB = 5$, and $BC = 12$, find $DE$.}

\begin{center}
\begin{tikzpicture}[scale=0.9]
  \coordinate (A) at (0,4.5);
  \coordinate (B) at (-3,0);
  \coordinate (C) at (3,0);
  \coordinate (D) at ($(A)!3/8!(B)$);
  \coordinate (E) at ($(A)!3/8!(C)$);
  \draw[thick] (A)--(B)--(C)--cycle;
  \draw[thick] (D)--(E);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[left] at (D) {$D$};
  \node[right] at (E) {$E$};
  \node[left] at ($(A)!0.5!(D)$) {$3$};
  \node[left] at ($(D)!0.5!(B)$) {$5$};
  \node[below] at (0,0) {$12$};
\end{tikzpicture}
\end{center}

$DE\parallel BC$ gives $\angle ADE = \angle ABC$, and $\angle A$ is shared, so triangle $ADE \sim$ triangle $ABC$ by AA.

The ratio is $\frac{AD}{AB} = \frac{3}{8}$ — note $AB = AD+DB = 8$, not 3. \textbf{That fencepost is the trap}, and it is the same off-by-one instinct the Counting chapter drills.
$$DE = \tfrac{3}{8}\cdot12 = 4.5.$$
\end{example}

\begin{example}
\emph{In right triangle $ABC$ with the right angle at $C$, the altitude to the hypotenuse has length 6 and divides the hypotenuse into segments 4 and $x$. Find $x$.}

The geometric mean relation $h^2 = pq$ gives $36 = 4x$, so $x = 9$.

Check the whole configuration: the hypotenuse is 13, legs are $\sqrt{4\cdot13} = \sqrt{52}$ and $\sqrt{9\cdot13} = \sqrt{117}$, and $52+117 = 169 = 13^2$ \checkmark
\end{example}

\begin{example}
\emph{Two similar triangles have areas 18 and 50. The smaller has perimeter 12. Find the larger's perimeter.}

Areas scale as $k^2$: $k^2 = \frac{50}{18} = \frac{25}{9}$, so $k = \frac{5}{3}$. Perimeter is a length, scaling as $k^1$:
$$12\cdot\tfrac{5}{3} = 20.$$
\textbf{The trap is answering $12\cdot\frac{25}{9}$.} Ask every time: is this quantity a length, an area, or a volume?
\end{example}

\begin{example}
\emph{In triangle $ABC$, $D$ is on $AB$ with $AD:DB = 2:3$, and $DE\parallel BC$ meets $AC$ at $E$. Find the ratio of the area of $ADE$ to the area of the trapezoid $DBCE$.}

triangle $ADE\sim$ triangle $ABC$ with $k = \frac{AD}{AB} = \frac{2}{5}$, so $\frac{[ADE]}{[ABC]} = \frac{4}{25}$.

The trapezoid is the difference: $[DBCE] = [ABC] - [ADE]$, which is $25-4 = 21$ parts.
$$\frac{[ADE]}{[DBCE]} = \frac{4}{21}.$$
Subtracting to get the leftover region is the complementary-counting habit from the Counting chapter.
\end{example}

### Isomorphs

1. A 6-foot man casts a 4-foot shadow while a flagpole casts a 30-foot shadow. Height of the pole?
2. In right triangle $ABC$ with the right angle at $C$, the altitude to the hypotenuse divides it into 9 and 16. Find the altitude and both legs.
3. Two similar triangles have areas 27 and 75. The smaller has perimeter 18. Find the larger's perimeter.
4. In triangle $ABC$, $DE\parallel BC$ with $AD:DB = 1:2$. Find $[ADE] : [DBCE]$.
5. Two similar triangles have corresponding sides 6 and 9. The smaller has area 20. Find the larger's area.
6. A cone is cut by a plane parallel to its base halfway up. Find the ratio of the small cone's volume to the whole.
7. In triangle $ABC$, $DE\parallel BC$ with $AD=3$, $DB=5$, $DE=6$. Find $BC$.
8. Two similar triangles have areas 16 and 49. Find the ratio of their sides.
9. A 6 ft man casts a 9 ft shadow; a tower casts a 60 ft shadow. Find the tower's height.
10. In right triangle $ABC$ with the right angle at $C$, the altitude to $AB$ has length 6 and divides $AB$ into 4 and $x$. Find $x$.
11. Triangles with sides $3,4,5$ and $9,12,15$ --- find the ratio of their areas.
12. In triangle $ABC$, $D$ on $AB$ and $E$ on $AC$ with $DE\parallel BC$ and $\frac{AD}{DB}=\frac{2}{3}$. Find $\frac{[ADE]}{[ABC]}$.
13. Two similar solids have volumes 8 and 27. Find the ratio of their surface areas.
14. A triangle has sides 6, 8, 10. A similar triangle has its shortest side 9. Find its perimeter.
15. In triangle $ABC$, the medians meet at $G$. Find $\frac{AG}{GM}$ where $M$ is the midpoint of $BC$.
16. Two similar triangles have perimeters 12 and 18. If the first has area 8, find the second's area.
17. In right triangle $ABC$, the altitude to the hypotenuse divides it into segments 9 and 16. Find the altitude.
18. In the same triangle, find the two legs.
19. A cone of height 12 is cut by a plane parallel to the base at height 8 from the apex. Find the ratio of the small cone's volume to the whole.
20. Two triangles are similar with ratio $3:5$. The first has area 27. Find the second's.
21. In triangle $ABC$, $DE\parallel BC$ divides the area in half. Find $\frac{AD}{AB}$.
22. A photograph 4 by 6 is enlarged so its area triples. Find the new dimensions.
23. Two similar triangles have corresponding altitudes 5 and 8. Find the ratio of their areas.
24. In triangle $ABC$ with $AB=12$, a line parallel to $BC$ cuts $AB$ at $D$ with $AD=4$. Find $\frac{[ADE]}{[DBCE]}$.
25. A tree's shadow is 24 m when a 2 m pole casts 3 m. Find the tree's height.
26. Two similar triangles have areas in ratio $9:16$ and the smaller has perimeter 15. Find the larger's perimeter.
27. A $6$-ft person casts a $4$-ft shadow. A nearby tree casts a $30$-ft shadow. Find the tree's height (ft).
28. In $\triangle ABC$, $DE\parallel BC$ with $D$ on $AB$, $E$ on $AC$. If $AD=4,DB=6,AE=6$, find $EC$.
29. Two similar triangles have areas $27$ and $75$. If a side of the smaller is $9$, find the corresponding side of the larger.
30. A $12$-$16$-$20$ right triangle has an altitude to the hypotenuse. Find that altitude.
31. In a right triangle, the altitude to the hypotenuse splits it into segments $4$ and $9$. Find the altitude.

**Confusable with.** *Area Ratios via Shared Height or Base*. Area ratios of *similar* figures go as $k^2$; area ratios of triangles merely *sharing a height* go as the base ratio, $k^1$. Confusing these is the most common error in the chapter — ask whether the triangles are similar or only share an altitude.

---

## The Pythagorean Theorem and Triples

\begin{trigger}
A right angle. A distance between two points. A diagonal. A ladder against a wall. Also: any time you can \emph{drop a perpendicular} and manufacture a right angle.
\end{trigger}

### Theory

\begin{theorem}
$a^2+b^2 = c^2$ in a right triangle with hypotenuse $c$; and conversely, if $a^2+b^2=c^2$ the triangle is right.
\end{theorem}

\begin{proof}
Both directions are proved in the foundations chapter — the forward direction from similar triangles, the converse from SSS congruence.
\end{proof}

**Memorize the triples.** They appear constantly and recognizing one saves thirty seconds each time:
$$(3,4,5), \quad (5,12,13), \quad (8,15,17), \quad (7,24,25), \quad (9,40,41), \quad (20,21,29)$$
and all their multiples: $(6,8,10)$, $(9,12,15)$, $(10,24,26)$, and so on.

\begin{proposition}[Generating all triples]
Every primitive Pythagorean triple is $(m^2-n^2,\; 2mn,\; m^2+n^2)$ for coprime $m>n$ of opposite parity.
\end{proposition}

\begin{proof}
That these are triples is a computation: $(m^2-n^2)^2 + (2mn)^2 = m^4+2m^2n^2+n^4 = (m^2+n^2)^2$. That they are \emph{all} of them is a genuine theorem of number theory, proved by the unique-factorization argument in that chapter — we quote it here rather than repeat it.
\end{proof}

Beyond what the AMC 10 requires, but it explains where the memorized list comes from, and a student who has seen it stops treating the triples as arbitrary.

**The manufacturing move.** Most Pythagorean problems don't hand you a right triangle; they hand you a figure in which you must create one by dropping an altitude. In an isosceles triangle, the altitude to the base bisects it — instantly producing two right triangles with known legs. Train the reflex: *no right angle? drop a perpendicular.*

### Worked examples

\begin{example}
\emph{An isosceles triangle has legs 13 and base 10. Find its area.}

\begin{center}
\begin{tikzpicture}[scale=0.55]
  \coordinate (A) at (0,12);
  \coordinate (B) at (-5,0);
  \coordinate (C) at (5,0);
  \coordinate (M) at (0,0);
  \draw[thick] (A)--(B)--(C)--cycle;
  \draw[dashed] (A)--(M);
  \draw (M) rectangle ++(0.5,0.5);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below] at (M) {$M$};
  \node[left] at (-2.7,6.2) {$13$};
  \node[right] at (2.7,6.2) {$13$};
  \node[below] at (-2.5,0) {$5$};
  \node[below] at (2.5,0) {$5$};
  \node[right] at (0,6) {$12$};
\end{tikzpicture}
\end{center}

Drop the altitude to the base. It bisects the base (the two right triangles are congruent by SSS), giving leg 5 and hypotenuse 13 — the $(5,12,13)$ triple, so the height is 12 with no computation.
$$K = \tfrac{1}{2}(10)(12) = 60.$$
\end{example}

\begin{example}
\emph{A rectangle has diagonal 25 and one side 7. Find its area.}

The other side is $\sqrt{625-49} = \sqrt{576} = 24$ — the $(7,24,25)$ triple.
$$K = 7\cdot24 = 168.$$
\end{example}

\begin{example}
\emph{Is the triangle with sides 9, 40, 41 right? What about 9, 40, 42?}

$81+1600 = 1681 = 41^2$ \checkmark — right, by the converse.

For 42: $81+1600 = 1681 < 1764 = 42^2$, so the angle opposite 42 is obtuse. \textbf{The converse discriminates all three cases}, comparing $a^2+b^2$ against $c^2$.
\end{example}

\begin{example}
\emph{A trapezoid has parallel sides 5 and 11 and legs both equal to 5. Find its area.}

Drop perpendiculars from both ends of the short side. They cut the long side into $x$, $5$, $x$ with $2x + 5 = 11$, so $x = 3$. Each right triangle has hypotenuse 5 and leg 3, so the height is 4 — the $(3,4,5)$ triple.
$$K = \tfrac{1}{2}(5+11)(4) = 32.$$
No right angle was given. One was manufactured.
\end{example}

### Isomorphs

1. A rectangle has diagonal 17 and one side 8. Find its area.
2. Find the distance between $(1,2)$ and $(7,10)$.
3. An equilateral triangle has side 6. Find its height and area, exactly.
4. Classify the triangle with sides 11, 60, 61. With sides 11, 60, 62.
5. An isosceles trapezoid has parallel sides 6 and 14 and legs 5. Find its area.
6. A ladder of length 25 leans against a wall with its foot 7 from the base. It slips until the foot is 15 from the base. How far did the top descend?
7. Find the hypotenuse of a right triangle with legs 20 and 21.
8. A right triangle has hypotenuse 25 and one leg 7. Find the other.
9. Find the diagonal of a rectangle 9 by 40.
10. A right triangle has legs $x$ and $x+7$ and hypotenuse 13. Find $x$.
11. Find the space diagonal of a box $3\times4\times12$.
12. Is $8,15,17$ a right triangle?
13. A ladder 25 ft reaches 24 ft up a wall. How far is its base from the wall?
14. Find the altitude of an equilateral triangle with side 10.
15. A right triangle has legs 9 and 12. Find the altitude to the hypotenuse.
16. Find all primitive triples with hypotenuse 65.
17. A rhombus has diagonals 16 and 30. Find its side.
18. Find the distance between $(1,2)$ and $(9,17)$.
19. A right triangle has perimeter 30 and hypotenuse 13. Find its area.
20. Find the length of a side of a square with diagonal $10\sqrt{2}$.
21. Is $20,21,29$ primitive? Justify.
22. A right triangle has legs in ratio $3:4$ and hypotenuse 20. Find the legs.
23. Find the hypotenuse of a right triangle with legs $\sqrt{3}$ and $\sqrt{6}$.
24. A cube has edge 6. Find its space diagonal.
25. Two points on a circle of radius 13 are 24 apart. Find their distance from the centre to the chord.
26. A right triangle has area 24 and one leg 6. Find the hypotenuse.
27. Find the hypotenuse of a right triangle with legs $9$ and $40$.
28. A right triangle has legs $x$ and $x+7$ and hypotenuse $17$. Find $x$.
29. Find the space diagonal of a rectangular box $2\times6\times9$.
30. Two points $(1,2)$ and $(7,10)$: find the distance.
31. A rhombus has diagonals $16$ and $30$. Find its side length.

**Confusable with.** *Special Right Triangles*. Those are the cases where you don't compute at all. If the angles are 30-60-90 or 45-45-90, use the ratios; reach for Pythagoras only when they aren't.

---

## Special Right Triangles

\begin{trigger}
A $30^\circ$, $45^\circ$, or $60^\circ$ angle. An equilateral triangle. A square's diagonal. Answer choices containing $\sqrt{2}$ or $\sqrt{3}$.
\end{trigger}

### Theory

\begin{theorem}
The $45$-$45$-$90$ triangle has sides in ratio $1:1:\sqrt{2}$. The $30$-$60$-$90$ triangle has sides in ratio $1:\sqrt{3}:2$, with the shortest side opposite the $30^\circ$ angle.
\end{theorem}

\begin{proof}
\emph{$45$-$45$-$90$:} the two legs are equal (isosceles, since the base angles are equal), so if each is 1, Pythagoras gives hypotenuse $\sqrt{1+1} = \sqrt{2}$.

\emph{$30$-$60$-$90$:} take an equilateral triangle of side 2 and drop an altitude. It bisects the base by SSS, producing a right triangle with hypotenuse 2, short leg 1, and angles $30^\circ$ and $60^\circ$. The long leg is $\sqrt{4-1} = \sqrt{3}$.
\end{proof}

**These are not extra facts — they are Pythagoras applied once and cached.** The reason to memorize them is speed, not necessity.

\begin{corollary}[The two constants worth knowing cold]
An equilateral triangle of side $s$ has height $\frac{s\sqrt{3}}{2}$ and area $\frac{s^2\sqrt{3}}{4}$. A square of side $s$ has diagonal $s\sqrt{2}$.
\end{corollary}

\begin{proof}
The height is the long leg of a $30$-$60$-$90$ with hypotenuse $s$ and short leg $\frac{s}{2}$. Then $K = \frac{1}{2}\cdot s\cdot\frac{s\sqrt{3}}{2}$. The square's diagonal is the hypotenuse of a $45$-$45$-$90$ with legs $s$.
\end{proof}

**Read the answer choices.** A $\sqrt{3}$ in the choices is the contest telling you there is a $30$-$60$-$90$ in the figure; a $\sqrt{2}$ says $45$-$45$-$90$. That is free information, and it is available before you start.

\begin{center}
\begin{tikzpicture}[scale=1.5]
  \begin{scope}
    \draw[thick] (0,0)--(1.6,0)--(0,1.6)--cycle;
    \draw[atlasblue!60] (0.2,0)--(0.2,0.2)--(0,0.2);
    \node[below] at (0.8,0) {$1$};
    \node[left]  at (0,0.8) {$1$};
    \node[above right] at (0.86,0.86) {$\sqrt{2}$};
    \node[atlasamber] at (1.12,0.15) {\small $45^\circ$};
    \node[atlasamber] at (0.17,1.12) {\small $45^\circ$};
    \node at (0.8,-0.55) {\small $45$-$45$-$90$};
  \end{scope}
  \begin{scope}[xshift=3.6cm]
    \draw[thick] (0,0)--(1.732,0)--(1.732,1)--cycle;
    \draw[atlasblue!60] (1.532,0)--(1.532,0.2)--(1.732,0.2);
    \node[below] at (0.87,0) {$\sqrt{3}$};
    \node[right] at (1.732,0.5) {$1$};
    \node[above left] at (0.87,0.5) {$2$};
    \node[atlasamber] at (0.40,0.12) {\small $30^\circ$};
    \node[atlasamber] at (1.46,0.72) {\small $60^\circ$};
    \node at (0.87,-0.55) {\small $30$-$60$-$90$};
  \end{scope}
\end{tikzpicture}
\end{center}

\begin{center}\small The two triangles worth knowing by sight. In the $30$-$60$-$90$ the shortest side faces the $30^\circ$ angle — that pairing is what students most often invert.\end{center}

### Worked examples

\begin{example}
\emph{A square has diagonal 10. Find its area.}

Side $= \frac{10}{\sqrt{2}} = 5\sqrt{2}$, so $K = 50$.

Faster: a square's area is half the square of its diagonal, $\frac{100}{2} = 50$ — since the diagonals are perpendicular and bisect each other.
\end{example}

\begin{example}
\emph{An equilateral triangle has area $9\sqrt{3}$. Find its side.}
$$\frac{s^2\sqrt{3}}{4} = 9\sqrt{3} \implies s^2 = 36 \implies s = 6.$$
\end{example}

\begin{example}
\emph{In a $30$-$60$-$90$ triangle the hypotenuse is 8. Find the legs and the area.}

Short leg $4$, long leg $4\sqrt{3}$; $K = \frac{1}{2}\cdot4\cdot4\sqrt{3} = 8\sqrt{3}$.
\end{example}

\begin{example}
\emph{A regular hexagon has side 6. Find the distance between two opposite sides.}

The hexagon splits from the centre into six equilateral triangles of side 6. The distance between opposite sides is twice the height of one such triangle:
$$2\cdot\frac{6\sqrt{3}}{2} = 6\sqrt{3}.$$
The distance between opposite \emph{vertices}, by contrast, is $12$. \textbf{Two different "widths," and the problem will specify which} — read it twice.
\end{example}

### Isomorphs

1. A square has diagonal 14. Find its area.
2. An equilateral triangle has area $16\sqrt{3}$. Find its side and height.
3. In a $30$-$60$-$90$ triangle the short leg is 5. Find the hypotenuse and long leg.
4. A regular hexagon has side 4. Find the distance between opposite sides and between opposite vertices.
5. A $45$-$45$-$90$ triangle has hypotenuse $6\sqrt{2}$. Find its area.
6. An equilateral triangle is inscribed in a circle of radius 6. Find its side and area.
7. A $30$-$60$-$90$ triangle has hypotenuse 12. Find the shorter leg.
8. A $45$-$45$-$90$ triangle has hypotenuse 10. Find a leg.
9. An equilateral triangle has side 8. Find its altitude.
10. A $30$-$60$-$90$ triangle has shorter leg 5. Find the longer leg.
11. A square has diagonal 8. Find its area.
12. An equilateral triangle has altitude 9. Find its side.
13. A $30$-$60$-$90$ triangle has longer leg $6\sqrt{3}$. Find the hypotenuse.
14. Find the area of an equilateral triangle with side 6.
15. A $45$-$45$-$90$ triangle has leg 7. Find its hypotenuse.
16. A regular hexagon has side 5. Find its longest diagonal.
17. An isosceles right triangle has area 18. Find its hypotenuse.
18. A $30$-$60$-$90$ triangle has area $18\sqrt{3}$. Find the hypotenuse.
19. Find the apothem of a regular hexagon with side 4.
20. A square has perimeter 20. Find its diagonal.
21. An equilateral triangle is inscribed in a circle of radius 6. Find its side.
22. A $30$-$60$-$90$ triangle has hypotenuse $4\sqrt{3}$. Find its area.
23. Find the diagonal of a square with area 50.
24. A regular hexagon has area $24\sqrt{3}$. Find its side.
25. An equilateral triangle has perimeter 18. Find its area.
26. A $45$-$45$-$90$ triangle is inscribed in a semicircle of radius 5. Find its area.
27. A $30$-$60$-$90$ triangle has hypotenuse $10$. Find the shorter leg.
28. A square has diagonal $8$. Find its side length.
29. An equilateral triangle has side $6$. Find its height.
30. In a $45$-$45$-$90$ triangle, the hypotenuse is $10$. Find the area.
31. A $30$-$60$-$90$ triangle has longer leg $9$. Find the hypotenuse.

**Confusable with.** *The Pythagorean Theorem and Triples*. Triples are integer side lengths; special right triangles are specific *angles*. If you're given angles, use ratios; if given lengths, look for a triple.

---

## Area Ratios via Shared Height or Base

\begin{trigger}
A cevian splitting a triangle. "Find the ratio of the areas." A point dividing a side in a given ratio. A figure cut into regions.
\end{trigger}

### Theory

\begin{theorem}
Two triangles sharing a height have areas in the ratio of their bases. Two triangles sharing a base have areas in the ratio of their heights.
\end{theorem}

\begin{proof}
The same-height lemma from the foundations chapter, and its mirror image.
\end{proof}

\begin{corollary}[Cevian splitting]
A cevian from $A$ to $D$ on $BC$ splits triangle $ABC$ into two triangles with
$$\frac{[ABD]}{[ADC]} = \frac{BD}{DC}.$$
\end{corollary}

\begin{proof}
Both triangles have the same height — the distance from $A$ to line $BC$.
\end{proof}

**This is $k^1$, not $k^2$.** The triangles $ABD$ and $ADC$ are *not* similar; they merely share an altitude. The instinct to square the ratio is the single most expensive reflex in this chapter, and it comes from over-applying the similarity rule.

\begin{proposition}[Median bisects area]
A median divides a triangle into two triangles of equal area.
\end{proposition}

\begin{proof}
$BD = DC$, so the ratio is 1.
\end{proof}

### Worked examples

\begin{example}
\emph{In triangle $ABC$, $D$ is on $BC$ with $BD:DC = 2:3$. If $[ABC] = 35$, find $[ABD]$.}

\begin{center}
\begin{tikzpicture}[scale=0.9]
  \coordinate (A) at (1,3.4);
  \coordinate (B) at (-2.5,0);
  \coordinate (C) at (2.5,0);
  \coordinate (D) at ($(B)!2/5!(C)$);
  \draw[thick] (A)--(B)--(C)--cycle;
  \draw[thick] (A)--(D);
  \draw[dashed] (A)--(1,0);
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below] at (D) {$D$};
  \node[below] at ($(B)!0.5!(D)$) {$2$};
  \node[below] at ($(D)!0.5!(C)$) {$3$};
  \node[right] at (1,1.7) {$h$};
\end{tikzpicture}
\end{center}

The dashed height $h$ is shared by both pieces — that is the whole content of the figure, and the whole content of the archetype. The areas split in ratio $2:3$, five parts total:
$$[ABD] = \tfrac{2}{5}\cdot35 = 14.$$
\end{example}

\begin{example}
\emph{In triangle $ABC$, $D$ is on $BC$ with $BD:DC = 1:2$ and $E$ is the midpoint of $AD$. If $[ABC] = 30$, find $[ABE]$.}

$[ABD] = \frac{1}{3}\cdot30 = 10$. Then $BE$ is a median of triangle $ABD$ (since $E$ bisects $AD$), so
$$[ABE] = \tfrac{1}{2}[ABD] = 5.$$
Two applications, one after the other. \textbf{Chaining shared-height arguments} is how these problems are built.
\end{example}

\begin{example}
\emph{The medians of a triangle divide it into six small triangles. Show they all have equal area.}

Let the medians meet at the centroid $G$. Median $AD$ splits $ABC$ into two halves of equal area. Within triangle $ABD$, the segment $BG$ extended is part of median $BE$; since $G$ divides $AD$ with $AG:GD = 2:1$, the triangles $ABG$ and $GBD$ have areas in ratio $2:1$.

Do this at every vertex and label the six areas; the constraints force all six equal, each $\frac{1}{6}[ABC]$.

Check with a concrete triangle: vertices $(0,0)$, $(6,0)$, $(0,6)$ have area 18, and each of the six pieces should be 3. The centroid is $(2,2)$; the piece with vertices $(0,0)$, $(3,0)$, $(2,2)$ has shoelace area $\frac{1}{2}|0(0-2)+3(2-0)+2(0-0)| = 3$ \checkmark
\end{example}

\begin{example}
\emph{In triangle $ABC$, $D$ on $BC$ with $BD:DC = 1:3$, and $E$ on $AC$ with $AE:EC = 2:1$. Find $\frac{[ADE]}{[ABC]}$.}

Work in two steps. $[ADC] = \frac{3}{4}[ABC]$, since $DC:BC = 3:4$.

Now within triangle $ADC$, the point $E$ on $AC$ has $AE:AC = 2:3$, so $[ADE] = \frac{2}{3}[ADC]$.
$$[ADE] = \tfrac{2}{3}\cdot\tfrac{3}{4}[ABC] = \tfrac{1}{2}[ABC].$$
Verify by coordinates: $A = (0,0)$, $B = (4,0)$, $C = (0,4)$, so $[ABC] = 8$. Then $D = B + \frac{1}{4}(C-B) = (3,1)$ and $E = (0,\frac{8}{3})$. Shoelace on $A, D, E$: $\frac{1}{2}|0(1-\frac{8}{3})+3(\frac{8}{3}-0)+0(0-1)| = \frac{1}{2}\cdot8 = 4 = \frac{1}{2}\cdot8$ \checkmark
\end{example}

### Isomorphs

1. $D$ on $BC$ with $BD:DC = 3:4$ and $[ABC] = 56$. Find $[ABD]$.
2. $D$ on $BC$ with $BD:DC = 2:3$; $E$ is the midpoint of $AD$; $[ABC] = 40$. Find $[ABE]$.
3. $D$ on $BC$ with $BD:DC = 1:2$, $E$ on $AC$ with $AE:EC = 1:1$. Find $[ADE]/[ABC]$.
4. A triangle's three medians cut it into six pieces. What fraction is each?
5. $D$ on $BC$ with $BD:DC = 1:4$, $E$ on $AB$ with $AE:EB = 3:2$. Find $[BDE]/[ABC]$.
6. Two triangles share a base and their apexes lie on a line parallel to it. Compare their areas.
7. In triangle $ABC$, $D$ is on $BC$ with $BD:DC=2:3$. Find $\frac{[ABD]}{[ADC]}$.
8. $D$ is the midpoint of $BC$. Find $\frac{[ABD]}{[ABC]}$.
9. In triangle $ABC$, $D$ on $BC$ with $BD:DC=1:4$, and $E$ the midpoint of $AD$. Find $\frac{[ABE]}{[ABC]}$.
10. The medians of a triangle divide it into how many equal-area regions?
11. In triangle $ABC$, $D$ on $AB$ with $AD:DB=3:1$. Find $\frac{[ACD]}{[BCD]}$.
12. A trapezoid has parallel sides 6 and 10. Find the ratio of the two triangles formed by a diagonal.
13. In triangle $ABC$, cevians from $A$ divide $BC$ into $1:2:3$. Find the ratio of the three areas.
14. $[ABC]=24$ and $D$ on $BC$ with $BD:DC=1:2$. Find $[ABD]$.
15. In parallelogram $ABCD$, find $\frac{[ABC]}{[ABCD]}$.
16. $D$ on $BC$ and $E$ on $AC$ with $BD:DC=2:1$ and $AE:EC=1:1$. Find $\frac{[CDE]}{[ABC]}$.
17. A triangle's area is 36. A midline cuts off a small triangle. Find its area.
18. In triangle $ABC$, $G$ is the centroid. Find $\frac{[ABG]}{[ABC]}$.
19. $D$ on $BC$ with $BD:DC=3:2$; $[ABC]=50$. Find $[ADC]$.
20. Two triangles share a base and have heights 4 and 7. Find the area ratio.
21. In triangle $ABC$, $M$ is the midpoint of $AB$ and $N$ of $AC$. Find $\frac{[AMN]}{[ABC]}$.
22. A cevian divides a triangle into areas 12 and 18. Find the ratio in which it cuts the opposite side.
23. In triangle $ABC$, $D$ on $BC$ with $BD=DC$ and $E$ on $AD$ with $AE:ED=2:1$. Find $\frac{[ABE]}{[ABC]}$.
24. A trapezoid with parallel sides 4 and 8 is cut by its diagonals into four triangles. Find the ratio of the two triangles adjacent to the parallel sides.
25. $[ABC]=60$; $D$, $E$ are on $BC$ with $BD=DE=EC$. Find $[ADE]$.
26. In triangle $ABC$, a line through $A$ meets $BC$ at $D$ with $[ABD]=15$ and $[ACD]=25$. Find $BD:DC$.
27. In $\triangle ABC$, $D$ on $BC$ with $BD:DC=2:3$. If $[ABC]=30$, find $[ABD]$.
28. $M$ is the midpoint of $BC$; $[ABM]=7$. Find $[ABC]$.
29. In $\triangle ABC$, $D$ on $AB$ with $AD:DB=1:2$ and $E$ on $AC$ with $AE:EC=1:2$. Find $[ADE]:[ABC]$.
30. Cevians from one vertex divide the opposite side into $1:2:3$. The three triangles' areas are in what ratio (smallest first)?
31. Diagonals of a trapezoid with parallel sides $4$ and $6$ meet at $P$. Find the ratio $[APB]:[CPD]$ where $AB=4,CD=6$ are the parallel sides.

**Confusable with.** *Similar Triangles*. Similar $\Rightarrow k^2$. Shared height $\Rightarrow k^1$. Ask which one applies before you square anything.

---

## Mass Points and Cevians

\begin{trigger}
Two or more cevians intersecting inside a triangle, with side ratios given, asking for the ratio in which they cut each other. The classic: "$AD$ and $BE$ intersect at $P$; find $AP:PD$."
\end{trigger}

### Theory

\begin{theorem}[Mass points]
Assign masses $m_A, m_B, m_C$ to the vertices. If $D$ on $BC$ satisfies $\frac{BD}{DC} = \frac{m_C}{m_B}$ and similarly for $E$, $F$, then the cevians concur at a point $P$ with
$$\frac{AP}{PD} = \frac{m_B+m_C}{m_A}.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter, from Ceva's theorem plus the associativity of the centre of mass.
\end{proof}

**Until this edition, this book gave you the recipe and not the reason.** The reason matters: the masses cancel telescopically in the Ceva product, which is *why* the cevians meet at all. A point dividing a segment in ratio $m:n$ carries masses $n$ and $m$ at the endpoints — **inverse** to the segment lengths, exactly like a physical lever.

This is the weighted-average lever rule from the Algebra chapter. Concentrations on a beam, amounts as masses, average at the fulcrum. Same theorem, different chapter — one of the cheapest available "the chapters are one subject" moments.

\begin{corollary}
The centroid divides each median $2:1$ from the vertex.
\end{corollary}

\begin{proof}
Equal masses at all three vertices; proved in the foundations chapter.
\end{proof}

### Worked examples

\begin{example}
\emph{In triangle $ABC$, $D$ is on $BC$ with $BD:DC = 1:2$, and $E$ is on $AC$ with $AE:EC = 3:1$. Cevians $AD$ and $BE$ meet at $P$. Find $AP:PD$.}

\begin{center}
\begin{tikzpicture}[scale=1.0]
  \coordinate (A) at (0,3.2);
  \coordinate (B) at (-2.6,0);
  \coordinate (C) at (2.6,0);
  \coordinate (D) at ($(B)!1/3!(C)$);
  \coordinate (E) at ($(A)!3/4!(C)$);
  \draw[thick] (A)--(B)--(C)--cycle;
  \draw[thick] (A)--(D);
  \draw[thick] (B)--(E);
  \coordinate (P) at (intersection of A--D and B--E);
  \fill (P) circle (1.6pt);
  \node[above] at (A) {$A\;(m_A)$};
  \node[below left] at (B) {$B\;(m_B)$};
  \node[below right] at (C) {$C\;(m_C)$};
  \node[below] at (D) {$D$};
  \node[right] at (E) {$E$};
  \node[left] at (P) {$P$};
\end{tikzpicture}
\end{center}

On $BC$: $BD:DC = 1:2$, so masses are inverse: $m_B = 2$, $m_C = 1$.

On $AC$: $AE:EC = 3:1$, so $m_A : m_C = 1:3$. With $m_C = 1$, $m_A = \frac{1}{3}$.

Scale by 3 to clear fractions: $m_A = 1$, $m_B = 6$, $m_C = 3$.

Check $BC$: $m_B:m_C = 6:3 = 2:1$ \checkmark (inverse of $1:2$). Check $AC$: $m_A:m_C = 1:3$ \checkmark

Now $D$ carries $m_B+m_C = 9$, and $P$ balances $A$ (mass 1) against $D$ (mass 9):
$$\frac{AP}{PD} = \frac{m_D}{m_A} = \frac{9}{1} \implies AP:PD = 9:1.$$

Verify by coordinates: $B = (0,0)$, $C = (3,0)$, $A = (0,3)$. Then $D = (1,0)$ and $E$ on $AC$ with $AE:EC = 3:1$ is $E = (2.25, 0.75)$. Line $AD$ is $y = 3-3x$; line $BE$ is $y = \frac{1}{3} x$. Meeting: $3-3x = \frac{x}{3} \Rightarrow x = 0.9$, $y = 0.3$. Then $AP = \sqrt{0.81+7.29} = \sqrt{8.1}$ and $PD = \sqrt{0.01+0.09} = \sqrt{0.1}$, ratio $\sqrt{81} = 9$ \checkmark
\end{example}

\begin{example}
\emph{Use mass points to prove the centroid divides each median $2:1$.}

Medians mean midpoints, so every ratio is $1:1$ and every mass is equal: $m_A = m_B = m_C = 1$. Then $D$ carries $2$, and
$$\frac{AG}{GD} = \frac{m_D}{m_A} = \frac{2}{1}.$$
\end{example}

\begin{example}
\emph{$D$ on $BC$ with $BD:DC = 2:3$, $E$ on $AB$ with $AE:EB = 3:2$. $AD$ and $CE$ meet at $P$. Find $CP:PE$.}

On $BC$: $m_B:m_C = 3:2$. On $AB$: $m_A:m_B = 2:3$, so with $m_B = 3$, $m_A = 2$.

Masses: $m_A = 2$, $m_B = 3$, $m_C = 2$. Then $E$ carries $m_A+m_B = 5$, and
$$\frac{CP}{PE} = \frac{m_E}{m_C} = \frac{5}{2}.$$
\end{example}

\begin{example}
\emph{A cevian configuration where mass points fail: $D$ on $BC$ with $BD:DC = 1:2$ and $E$ on $AC$ with $AE:EC = 1:2$, and we want the ratio in which line $DE$ cuts the median from $A$.}

$DE$ is not a cevian — it does not pass through a vertex. \textbf{Mass points assign masses to vertices and balance cevians; a line joining two side-points is outside the method's reach.} Use coordinates or Menelaus instead.

That boundary is worth marking. Mass points are fast and narrow: cevians only, ratios only, concurrency only.
\end{example}

### Isomorphs

1. Use mass points to prove the centroid divides each median $2:1$.
2. $D$ on $BC$ with $BD:DC = 2:3$, $E$ on $AB$ with $AE:EB = 3:2$. $AD\cap CE = P$. Find $CP:PE$.
3. $BD:DC = 1:1$, $AE:EC = 1:2$. Find $AP:PD$ where $P = AD\cap BE$.
4. $BD:DC = 3:1$, $AE:EC = 1:1$. Find $BP:PE$ where $P = AD\cap BE$.
5. In triangle $ABC$, cevians divide the sides so that $\frac{AF}{FB}\cdot\frac{BD}{DC}\cdot\frac{CE}{EA} = 1$ with $\frac{AF}{FB} = 2$ and $\frac{BD}{DC} = 3$. Find $\frac{CE}{EA}$.
6. Why can't mass points handle a line through two side-points?
7. In triangle $ABC$, cevians $AD$ and $BE$ meet at $P$, with $BD:DC=1:1$ and $AE:EC=1:1$. Find $AP:PD$.
8. In triangle $ABC$, medians $AD$ and $BE$ meet at $G$. Find $AG:GD$.
9. In triangle $ABC$, $D$ on $BC$ with $BD:DC=1:2$ and $E$ on $AC$ with $AE:EC=2:1$. $AD$ meets $BE$ at $P$. Find $AP:PD$.
10. In triangle $ABC$, $D$ on $BC$ with $BD:DC=2:1$ and $E$ on $AC$ with $AE:EC=3:1$. $AD$ meets $BE$ at $P$. Find $AP:PD$.
11. State Ceva's theorem for concurrent cevians $AD$, $BE$, $CF$.
12. In triangle $ABC$, $\frac{BD}{DC}=2$ and $\frac{CE}{EA}=3$. For $AD$, $BE$, $CF$ concurrent, find $\frac{AF}{FB}$.
13. The angle bisector from $A$ meets $BC$ at $D$. If $AB=6$ and $AC=9$, find $BD:DC$.
14. In triangle $ABC$ with $AB=8$, $AC=12$, $BC=10$, the bisector from $A$ meets $BC$ at $D$. Find $BD$.
15. Three medians divide a triangle into how many regions of equal area?
16. In triangle $ABC$, $D$ is the midpoint of $BC$. Masses at $B$ and $C$ for balance at $D$?
17. For $BD:DC=3:1$, what masses at $B$ and $C$ balance at $D$?
18. In triangle $ABC$, cevians divide $BC$ at $D$ with $BD:DC=1:3$. If mass $B=3$, find mass $C$.
19. State Menelaus for a transversal cutting $BC$, $CA$, $AB$ at $D$, $E$, $F$.
20. The centroid divides each median in what ratio, from the vertex?
21. In triangle $ABC$, the bisector from $A$ meets $BC$ at $D$ with $AB=5$, $AC=7$, $BC=9$. Find $DC$.
22. Three cevians are concurrent with $\frac{BD}{DC}=\frac{1}{2}$ and $\frac{AF}{FB}=\frac{3}{2}$. Find $\frac{CE}{EA}$.
23. In triangle $ABC$, $G$ is the centroid and $[ABC]=36$. Find $[ABG]$.
24. For an angle bisector from $A$ with $AB=c$ and $AC=b$, express $BD:DC$.
25. In triangle $ABC$, $D$ on $BC$ with $BD:DC=1:1$ and $E$ on $AB$ with $AE:EB=1:2$. $CE$ meets $AD$ at $P$. Find $AP:PD$.
26. If cevians $AD$, $BE$, $CF$ are the medians, verify Ceva's product.
27. In $\triangle ABC$, $D$ on $BC$ with $BD:DC=1:2$, and $E$ on $AC$ with $AE:EC=3:1$. Cevians $AD$ and $BE$ meet at $P$. Find $AP:PD$.
28. Medians of a triangle meet at the centroid. If a median has length $9$, how far is the centroid from the vertex?
29. Point $P$ divides median $AM$ of $\triangle ABC$ with $AP:PM=2:1$. If $[ABC]=18$, find $[ABP]$.
30. $G$ is the centroid of $\triangle ABC$ with area $24$. Find $[AGB]$.
31. In $\triangle ABC$, $D$ on $BC$ with $BD:DC=2:3$, $E$ on $AB$ with $AE:EB=1:1$. $CE$ and $AD$ meet at $P$. Find $AP:PD$.

**Confusable with.** *Area Ratios via Shared Height or Base*. Mass points find *segment* ratios; shared-height arguments find *area* ratios. They compose beautifully — get the segment ratios here, convert to areas there.

---

## Circles — The Inscribed Angle Theorem

\begin{trigger}
An angle with its vertex on a circle. A diameter. "Arc $AB$ measures $80^\circ$."
\end{trigger}

### Theory

\begin{theorem}
An inscribed angle is half the central angle subtending the same arc:
$$\angle ABC = \tfrac{1}{2}\,\text{arc } AC.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter, in three cases according to where the centre falls.
\end{proof}

Consequences, all of which are just this theorem:

- **Thales:** an angle inscribed in a semicircle is $90^\circ$ (the arc is $180^\circ$).
- Angles subtending the **same arc are equal** — which manufactures AA similarity, connecting straight to similar triangles.
- Opposite angles of a **cyclic quadrilateral** sum to $180^\circ$.

\begin{proposition}[Two chords crossing]
Two chords meeting inside a circle form an angle equal to the \emph{average} of the two intercepted arcs.
\end{proposition}

\begin{proof}
Let chords $AB$ and $CD$ meet at $P$. Consider triangle $BPC$: the angle $\angle APC$ is exterior to it at $P$, so by the exterior angle corollary it equals the sum of the two remote interior angles,
$$\angle APC = \angle PBC + \angle PCB = \angle ABC + \angle BCD,$$
using that $P$ lies on $AB$ (so ray $BP$ is ray $BA$) and on $CD$ (so ray $CP$ is ray $CD$). These are inscribed angles subtending arcs $AC$ and $BD$, hence equal to $\frac{1}{2}\text{arc }AC$ and $\frac{1}{2}\text{arc }BD$. So
$$\angle APC = \tfrac{1}{2}\left(\text{arc }AC + \text{arc }BD\right),$$
the average of the two arcs.
\end{proof}

\begin{proposition}[Two secants from outside]
Two secants from an external point form an angle equal to \emph{half the difference} of the intercepted arcs.
\end{proposition}

\begin{proof}
The same exterior-angle argument, now subtracting rather than adding: the angle at $P$ equals the far inscribed angle minus the near one.
\end{proof}

**Inside: average. Outside: half the difference.** On the circle itself: half the arc. Three positions, one theorem — and knowing which position you're in is the whole archetype.

### Worked examples

\begin{example}
\emph{In a circle, inscribed angle $\angle ABC$ subtends arc $AC = 80^\circ$. Find $\angle ABC$.}

\begin{center}
\begin{tikzpicture}[scale=1.5]
  \draw[thick] (0,0) circle (1);
  \coordinate (O) at (0,0);
  \coordinate (A) at (50:1);
  \coordinate (C) at (-30:1);
  \coordinate (B) at (200:1);
  \draw[thick] (A)--(B)--(C);
  \draw[dashed] (A)--(O)--(C);
  \fill (O) circle (0.8pt);
  \node[right] at (A) {$A$};
  \node[right] at (C) {$C$};
  \node[left] at (B) {$B$};
  \node[below left] at (O) {$O$};
  \node at (0.42,0.06) {\small $80^\circ$};
\end{tikzpicture}
\end{center}

$$\angle ABC = \tfrac{1}{2}(80^\circ) = 40^\circ.$$
\end{example}

\begin{example}
\emph{$AB$ is a diameter and $C$ is on the circle. If $\angle CAB = 35^\circ$, find $\angle ABC$.}

By Thales, $\angle ACB = 90^\circ$. So $\angle ABC = 180^\circ - 90^\circ - 35^\circ = 55^\circ$.
\end{example}

\begin{example}
\emph{Two chords meet inside a circle, intercepting arcs of $70^\circ$ and $50^\circ$. Find the angle between them.}
$$\tfrac{1}{2}(70+50) = 60^\circ.$$
\end{example}

\begin{example}
\emph{Two secants from an external point intercept arcs of $100^\circ$ (far) and $40^\circ$ (near). Find the angle at the external point.}
$$\tfrac{1}{2}(100-40) = 30^\circ.$$
\textbf{If you had averaged instead of differenced you would have got $70^\circ$}, and $70^\circ$ will be among the answer choices. Position determines operation.
\end{example}

### Isomorphs

1. $AB$ is a diameter, $C$ on the circle, $\angle CAB = 20^\circ$. Find $\angle ABC$.
2. A cyclic quadrilateral has three angles $70^\circ, 100^\circ, 110^\circ$ in order. Find the fourth.
3. Two chords meet inside a circle intercepting arcs $90^\circ$ and $30^\circ$. Find the angle.
4. Two secants from outside intercept arcs $140^\circ$ and $60^\circ$. Find the angle.
5. An inscribed angle measures $25^\circ$. Find its arc and the central angle on that arc.
6. A tangent and a chord meet at $40^\circ$. Find the intercepted arc.
7. An inscribed angle subtends an arc of $80^\circ$. Find the angle.
8. A central angle is $70^\circ$. Find the inscribed angle on the same arc.
9. An angle inscribed in a semicircle measures what?
10. Two inscribed angles subtend the same arc, one is $25^\circ$. Find the other.
11. An inscribed angle is $50^\circ$. Find its arc.
12. In a circle, chord $AB$ subtends a $120^\circ$ arc. Find the inscribed angle from the major arc.
13. Find the inscribed angle from the \emph{minor} arc for the same chord.
14. A quadrilateral inscribed in a circle has an angle of $70^\circ$. Find its opposite angle.
15. An inscribed triangle has arcs $100^\circ$, $120^\circ$, $140^\circ$. Find its angles.
16. A chord of a circle of radius 10 subtends a $60^\circ$ central angle. Find the chord.
17. An inscribed angle of $30^\circ$ subtends a chord of length 6. Find the radius.
18. Two chords intersect inside a circle forming an angle. If the arcs are $70^\circ$ and $50^\circ$, find the angle.
19. Two secants meet outside a circle. The arcs are $100^\circ$ and $40^\circ$. Find the angle.
20. A tangent and a chord meet at a point on a circle, cutting off a $80^\circ$ arc. Find the angle.
21. An inscribed angle subtends a diameter. Find it.
22. In a circle, an inscribed angle of $45^\circ$ subtends an arc. Find the central angle on that arc.
23. A regular pentagon is inscribed in a circle. Find each arc.
24. A regular pentagon is inscribed in a circle. Find each inscribed angle subtending one side.
25. Two points on a circle divide it into arcs of $150^\circ$ and $210^\circ$. Find the two inscribed angles they subtend.
26. A triangle inscribed in a circle has a $90^\circ$ angle. What is the opposite side?
27. An inscribed angle subtends an arc of $100^\circ$. Find the angle.
28. $AB$ is a diameter; $C$ is on the circle. Find $\angle ACB$.
29. Two inscribed angles subtend the same arc. One is $35^\circ$. Find the other.
30. A central angle is $80^\circ$. Find the inscribed angle on the major arc subtending the same chord.
31. In a cyclic quadrilateral, an inscribed angle subtends a $140^\circ$ arc. The opposite inscribed angle subtends the remaining arc. Find that opposite angle.

**Confusable with.** *Power of a Point*. Inscribed angles are about *angles*; power of a point is about *lengths*. Both live on circles; read what's being asked.

---

## Cyclic Quadrilaterals

\begin{trigger}
Four points on a circle. A quadrilateral whose opposite angles are given. Also the reverse trigger: you \emph{suspect} four points are concyclic and want to prove it, to unlock the circle toolkit.
\end{trigger}

### Theory

\begin{theorem}
A convex quadrilateral is cyclic if and only if its opposite angles are supplementary.
\end{theorem}

\begin{proof}
Both directions are proved in the foundations chapter.
\end{proof}

\begin{theorem}[Ptolemy]
For a cyclic quadrilateral $ABCD$,
$$AC\cdot BD = AB\cdot CD + BC\cdot AD.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter, by constructing the point $K$ on $AC$ with $\angle ABK = \angle DBC$ and reading off two similar-triangle proportions.
\end{proof}

The product of the diagonals equals the sum of the products of opposite sides. When a problem hands you a cyclic quadrilateral and asks for a diagonal, Ptolemy is a one-liner where everything else is a page.

**The reverse direction is the valuable one.** If you can show $\angle A + \angle C = 180^\circ$, or that two points subtend equal angles at two others ($\angle ADB = \angle ACB$), the four points are concyclic — and now the entire circle toolkit applies to a figure that never mentioned a circle. Finding a hidden circle is one of the higher-value moves in olympiad-style geometry, and it appears at the harder end of the AMC 10.

\begin{proposition}[Degrees of freedom]
A cyclic quadrilateral has three degrees of freedom once the circle is fixed. Four sides \emph{and} an angle cannot be specified independently.
\end{proposition}

\begin{proof}
Four vertices on a fixed circle are determined by four arc positions, one of which may be normalized away by rotation, leaving three. Four side lengths already determine the quadrilateral (and the circle's radius) up to congruence, so any additional angle is forced.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.45]
  \def\r{1.5}
  \draw[thick] (0,0) circle (\r);
  \coordinate (A) at (152:\r);
  \coordinate (B) at (44:\r);
  \coordinate (C) at (-40:\r);
  \coordinate (D) at (228:\r);
  \draw[thick] (A)--(B)--(C)--(D)--cycle;
  \node[above left]  at (A) {$A$};
  \node[above right] at (B) {$B$};
  \node[below right] at (C) {$C$};
  \node[below left]  at (D) {$D$};
  \node[atlasblue]  at ($(A)+(0.45,-0.26)$) {\small $\alpha$};
  \node[atlasblue]  at ($(C)+(-0.62,0.26)$) {\small $180^\circ-\alpha$};
  \node[atlasamber] at ($(B)+(-0.26,-0.44)$) {\small $\beta$};
  \node[atlasamber] at ($(D)+(0.44,0.40)$) {\small $180^\circ-\beta$};
\end{tikzpicture}
\end{center}

\begin{center}\small Opposite angles are supplementary. The inscribed angles at $A$ and $C$ subtend the two arcs $BCD$ and $BAD$, which together make the whole circle — so they sum to half of $360^\circ$.\end{center}

### Worked examples

\begin{example}
\emph{Cyclic quadrilateral $ABCD$ has $AB = 3$, $BC = 4$, $CD = 5$, $DA = 6$, and $\angle B = 90^\circ$. Find $AC$ and $BD$.}

Since $\angle B = 90^\circ$, $AC$ is a diameter (Thales), and from right triangle $ABC$, $AC = \sqrt{9+16} = 5$.

Because $ABCD$ is cyclic, $\angle D = 180^\circ - \angle B = 90^\circ$. Check with triangle $ACD$: we would need $CD^2 + DA^2 = AC^2$, i.e. $25+36 = 61 \ne 25$. \textbf{The data is over-determined and contradictory.}

\emph{That is the lesson,} and it is why the proposition above is stated. You cannot specify four sides and an angle. Contest problems give you four sides \emph{or} three sides and an angle. Handed both in conflict, you have misread the figure.

\emph{A consistent version:} cyclic $ABCD$ with $AB = 3$, $BC = 4$, $\angle B = 90^\circ$, $CD = 3$. Then $AC = 5$ is a diameter, $\angle D = 90^\circ$, and $AD = \sqrt{25-9} = 4$. Ptolemy gives
$$AC\cdot BD = AB\cdot CD + BC\cdot AD = 9+16 = 25 \implies BD = 5,$$
which is right, since $BD$ is also a diameter here. \textbf{Confirming a formula on a case you can verify independently} is worth doing every time you use a tool you don't yet trust.
\end{example}

\begin{example}
\emph{An equilateral triangle $ABC$ is inscribed in a circle, and $P$ is on arc $BC$. Show $PA = PB+PC$.}

Apply Ptolemy to cyclic quadrilateral $ABPC$ (in that order around the circle):
$$AP\cdot BC = AB\cdot PC + AC\cdot PB.$$
Since $AB = BC = CA = s$,
$$AP\cdot s = s\cdot PC + s\cdot PB \implies PA = PB+PC. \qquad\blacksquare$$
A famous result, one line from Ptolemy. This is what the theorem is \emph{for}.
\end{example}

\begin{example}
\emph{Cyclic quadrilateral with $\angle A = 85^\circ$ and $\angle B = 100^\circ$. Find $\angle C$ and $\angle D$.}

$\angle C = 180^\circ - 85^\circ = 95^\circ$ and $\angle D = 180^\circ - 100^\circ = 80^\circ$.

Check: the four angles sum to $85+100+95+80 = 360^\circ$ \checkmark
\end{example}

\begin{example}
\emph{A rectangle is always cyclic. Why? Where is the centre?}

Opposite angles are each $90^\circ$, summing to $180^\circ$, so by the criterion it is cyclic. The centre is the intersection of the diagonals: each diagonal subtends a right angle at the other two vertices, so by Thales each is a diameter, and the centre is their common midpoint.
\end{example}

### Isomorphs

1. Cyclic $ABCD$ with $\angle A = 70^\circ$, $\angle B = 95^\circ$. Find $\angle C$, $\angle D$.
2. An equilateral triangle inscribed in a circle, $P$ on arc $BC$ with $PB = 3$, $PC = 5$. Find $PA$.
3. Why is a rectangle cyclic but a general parallelogram not?
4. Cyclic $ABCD$ with $AB = CD = 5$, $BC = AD = 12$, and $\angle B = 90^\circ$. Find both diagonals.
5. Prove: if $\angle ADB = \angle ACB$ with $C$, $D$ on the same side of $AB$, then $ABCD$ is cyclic.
6. A cyclic quadrilateral has sides 4, 5, 6, 7 in order. Is it determined up to congruence? Why?
7. A cyclic quadrilateral has angles $x$ and $110^\circ$ opposite. Find $x$.
8. A cyclic quadrilateral has sides 3, 4, 5, 6. Find its area.
9. Is every rectangle cyclic? Why?
10. Is every parallelogram cyclic?
11. A cyclic quadrilateral has three angles $80^\circ$, $95^\circ$, $100^\circ$. Find the fourth.
12. State Ptolemy's theorem for cyclic $ABCD$.
13. A cyclic quadrilateral has sides 5, 5, 5, 5. Find its area.
14. Verify Ptolemy for a rectangle 3 by 4.
15. A cyclic quadrilateral has sides 4, 5, 7, 10. Find its area.
16. Is every isosceles trapezoid cyclic?
17. A cyclic quadrilateral has an exterior angle of $70^\circ$. Find the interior opposite angle.
18. For cyclic $ABCD$ with $AB=CD=5$ and $BC=AD=12$, find $AC$.
19. A cyclic quadrilateral has sides 2, 2, 2, 2. Find its circumradius.
20. A cyclic quadrilateral has sides 6, 6, 6, 6. Find its area.
21. For a cyclic quadrilateral, what do opposite angles sum to?
22. A cyclic quadrilateral has sides 1, 2, 3, 4. Find its area.
23. Can a cyclic quadrilateral have sides 1, 1, 1, 5?
24. A cyclic quadrilateral has diagonals 10 and 12 and sides $AB=6$, $CD=8$, $BC=5$. Find $AD$ by Ptolemy.
25. An inscribed quadrilateral has angles in ratio $1:2:3:4$. Find the largest.
26. Find the maximum area of a quadrilateral with sides 1, 2, 3, 4.
27. A cyclic quadrilateral has one angle $70^\circ$. Find the opposite angle.
28. Ptolemy: a cyclic quadrilateral has sides $AB=3,BC=4,CD=5,DA=6$ and diagonals $AC,BD$. If $AC=7$, find $BD$.
29. A rectangle inscribed in a circle of radius $5$ has one side $6$. Find the other side.
30. A cyclic quadrilateral has consecutive arcs $80^\circ,100^\circ,120^\circ,60^\circ$. Find the largest inscribed angle of the quadrilateral.
31. An isosceles trapezoid has parallel sides $10$ and $6$ and legs of length $\sqrt{5}$. Find its height.

**Confusable with.** *Circles — The Inscribed Angle Theorem*. Inscribed angles are the *theorem*; cyclic quadrilaterals are the *configuration*. The distinctive skill here is going backwards — proving concyclicity to unlock the circle tools.

---

## Power of a Point

\begin{trigger}
Two lines through a common point, each meeting a circle. A tangent and a secant. Chords crossing. Any circle problem asking for a \emph{length} where two lines cross.
\end{trigger}

### Theory

\begin{theorem}
For a point $P$ and a circle, $PA\cdot PB$ is the same for every line through $P$ meeting the circle at $A$ and $B$.
\end{theorem}

\begin{proof}
Proved in the foundations chapter, in three cases, each by finding equal inscribed angles and reading off an AA proportion.
\end{proof}

Three configurations, one theorem:

- **Chords intersecting inside:** $PA\cdot PB = PC\cdot PD$.
- **Secants from outside:** $PA\cdot PB = PC\cdot PD$, each product from $P$ to the near and far intersections.
- **Tangent and secant:** $PT^2 = PA\cdot PB$, the limiting case where the two intersections merge.

\begin{proposition}[The signed power]
If $O$ is the centre and $r$ the radius, the power of $P$ is $|PO|^2 - r^2$ — negative inside, zero on, positive outside.
\end{proposition}

\begin{proof}
Take the line through $P$ and $O$, meeting the circle at distances $|PO| - r$ and $|PO|+r$ from $P$ (for $P$ outside). Their product is $|PO|^2 - r^2$. Since the product is the same for every line, this value is the power.
\end{proof}

**That formula is the fast route to tangent lengths:** $PT^2 = |PO|^2 - r^2$, which is just Pythagoras on the right triangle $OTP$ — and it explains why the tangent length and the power are the same object.

### Worked examples

\begin{example}
\emph{Two chords $AB$ and $CD$ meet at $P$ inside a circle. $AP = 3$, $PB = 8$, $CP = 4$. Find $PD$.}

\begin{center}
\begin{tikzpicture}[scale=1.5]
  \draw[thick] (0,0) circle (1);
  \coordinate (A) at (145:1);
  \coordinate (B) at (-15:1);
  \coordinate (C) at (85:1);
  \coordinate (D) at (250:1);
  \draw[thick] (A)--(B);
  \draw[thick] (C)--(D);
  \coordinate (P) at (intersection of A--B and C--D);
  \fill (P) circle (1.2pt);
  \node[above left] at (A) {$A$};
  \node[right] at (B) {$B$};
  \node[above] at (C) {$C$};
  \node[below] at (D) {$D$};
  \node[below right] at (P) {$P$};
\end{tikzpicture}
\end{center}

$$AP\cdot PB = CP\cdot PD \implies 3\cdot8 = 4\cdot PD \implies PD = 6.$$
\end{example}

\begin{example}
\emph{From an external point $P$, a tangent has length 6 and a secant meets the circle at $A$ and $B$ with $PA = 4$. Find $PB$.}
$$PT^2 = PA\cdot PB \implies 36 = 4\cdot PB \implies PB = 9.$$
Note $PB$ is the distance to the \emph{far} intersection, so the chord $AB$ has length $9-4 = 5$.
\end{example}

\begin{example}
\emph{A point is 13 from the centre of a circle of radius 5. Find the tangent length.}
$$PT^2 = 169-25 = 144 \implies PT = 12.$$
The $(5,12,13)$ triple — because $OTP$ is a right triangle with the radius perpendicular to the tangent.
\end{example}

\begin{example}
\emph{Two chords meet at $P$; one is divided into 2 and 9, the other into $x$ and $x+3$. Find $x$.}
$$2\cdot9 = x(x+3) \implies x^2+3x-18 = 0 \implies (x+6)(x-3) = 0.$$
So $x = 3$ or $x = -6$. \textbf{A length cannot be negative, so $x = 3$} — the extraneous root is the algebra reminding you that the equation has forgotten the geometry. Discarding it is not a formality; it is the last step of the problem.
\end{example}

### Isomorphs

1. Tangent length 8 from $P$; a secant has $PA = 4$. Find $PB$ and $AB$.
2. Two chords meet at $P$; one is divided into 3 and 10, the other into $x$ and $x+7$. Find $x$.
3. A point is 17 from the centre of a circle of radius 8. Find the tangent length.
4. Two secants from $P$: one meets the circle at 3 and 12 from $P$, the other at 4 and $y$. Find $y$.
5. A point $P$ is inside a circle of radius 10, at distance 6 from the centre. A chord through $P$ is bisected by $P$. Find its length.
6. Show that the power of $P$ is negative exactly when $P$ is inside the circle.
7. Two chords meet inside a circle; one is cut into 3 and 8, the other into 4 and $x$. Find $x$.
8. From an external point, a tangent has length 6 and a secant's near segment is 4. Find the far segment.
9. A point is 13 from the centre of a circle of radius 5. Find the tangent length.
10. Two secants from an external point: one has segments 3 and 12 (from the point), the other 4 and $x$. Find $x$.
11. Find the power of a point 10 from the centre of a circle of radius 6.
12. Find the power of a point 4 from the centre of a circle of radius 7.
13. Two chords $AB$ and $CD$ meet at $P$ with $AP=6$, $PB=4$, $CP=8$. Find $PD$.
14. A tangent of length 8 and a secant with far segment 16 from an external point. Find the near segment.
15. A chord of length 10 is 12 from the centre of a circle of radius 13. Verify with power of a point at the chord's midpoint.
16. From an external point 15 from the centre of a circle of radius 9, find the tangent length.
17. Two chords meet inside; segments 5, 6 and 3, $x$. Find $x$.
18. A secant from an external point has segments 5 (near) and 20 (far). Find the tangent length.
19. Find the power of a point on the circle itself.
20. Two tangents from an external point have lengths $x$ and 7. Find $x$.
21. A point $P$ inside a circle of radius 10 is 6 from the centre. A chord through $P$ is bisected at $P$. Find its length.
22. A secant from an external point 17 from the centre of a circle of radius 8 has near segment 9. Find the far segment.
23. Two chords meet at $P$ with $AP\cdot PB=24$ and $CP=4$. Find $PD$.
24. A tangent from $P$ has length 5 and $P$ is 13 from the centre. Find the radius.
25. Find the power of the centre of a circle of radius 5.
26. Two secants from $P$: segments 2, 18 and 3, $x$. Find $x$.
27. Two chords meet inside a circle: one split $3,8$, the other $x,6$. Find $x$.
28. From an external point, a secant hits a circle at distances $4$ and $9$. A tangent from the same point has length $t$. Find $t$.
29. Two secants from an external point: one has external part $3$ and total $12$; the other external part $4$. Find its total length.
30. A point is $13$ from the center of a circle of radius $5$. Find the tangent length from the point.
31. A chord of length $8$ is $3$ from the center. Find the radius.

**Confusable with.** *Circles — The Inscribed Angle Theorem*. Angles $\Rightarrow$ inscribed angle theorem. Lengths $\Rightarrow$ power of a point. That's the whole discriminator.

---

## Tangents, Radii, and Tangent Lengths

\begin{trigger}
A tangent line. Circles touching each other. An inscribed circle. "A circle is tangent to all three sides."
\end{trigger}

### Theory

\begin{theorem}[The radius is perpendicular to the tangent]
A tangent line at $T$ is perpendicular to the radius $OT$.
\end{theorem}

\begin{proof}
Every point of the tangent other than $T$ lies outside the circle, so $T$ is the point of the tangent line closest to $O$. The closest point on a line to an external point is the foot of the perpendicular. Hence $OT$ is perpendicular to the tangent.
\end{proof}

**That proof is why tangency problems are Pythagoras problems.** The perpendicular is not an extra fact to memorize; it is what "closest" means.

\begin{theorem}[Equal tangents]
The two tangent segments from an external point $P$ are equal.
\end{theorem}

\begin{proof}
Let $PT_1$ and $PT_2$ be tangent. Triangles $OT_1P$ and $OT_2P$ are right triangles (previous theorem) sharing hypotenuse $OP$, with legs $OT_1 = OT_2 = r$. By Pythagoras $PT_1^2 = OP^2 - r^2 = PT_2^2$, so the tangent lengths are equal.
\end{proof}

\begin{proposition}[Tangent circles]
The distance between centres is $r_1+r_2$ (externally tangent) or $|r_1-r_2|$ (internally tangent), and the centres and the tangency point are collinear.
\end{proposition}

\begin{proof}
At the tangency point both circles share the same tangent line, hence both radii to that point are perpendicular to the same line and lie along one line through it.
\end{proof}

The equal-tangents fact is the engine of the classic incircle problem: **label the tangent lengths $x, y, z$ from the three vertices, and the sides become $x+y$, $y+z$, $z+x$.** Three equations, three unknowns.

\begin{corollary}[Tangent lengths from the semiperimeter]
$x = s-a$, $y = s-b$, $z = s-c$, where $a$, $b$, $c$ are the sides opposite the corresponding vertices.
\end{corollary}

\begin{proof}
Adding the three equations gives $2(x+y+z) = a+b+c = 2s$, so $x+y+z = s$. Subtracting the side opposite a vertex leaves that vertex's tangent length.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.35]
  \def\r{1.2}
  \coordinate (O) at (0,0);
  \coordinate (P) at (2.4,0);
  \coordinate (T) at (60:\r);
  \coordinate (U) at (-60:\r);
  \draw[thick] (O) circle (\r);
  \draw[thick,atlasamber] (P)--(T);
  \draw[thick,atlasamber] (P)--(U);
  \draw[thick,atlasblue] (O)--(T);
  \draw[thick,atlasblue] (O)--(U);
  \draw[dashed] (O)--(P);
  \draw[atlasblue!60] ($(T)!0.2cm!(O)$) -- ($($(T)!0.2cm!(O)$)+($(T)!0.2cm!(P)$)-(T)$) -- ($(T)!0.2cm!(P)$);
  \draw[atlasblue!60] ($(U)!0.2cm!(O)$) -- ($($(U)!0.2cm!(O)$)+($(U)!0.2cm!(P)$)-(U)$) -- ($(U)!0.2cm!(P)$);
  \fill (O) circle (1.1pt); \fill (P) circle (1.1pt);
  \node[below left] at (O) {$O$};
  \node[right] at (P) {$P$};
  \node[above left] at (T) {$T$};
  \node[below left] at (U) {$U$};
  \node[atlasblue, above left=-3pt] at ($(O)!0.5!(T)$) {\small $r$};
\end{tikzpicture}
\end{center}

\begin{center}\small The radius meets each tangent at a right angle, so $OTP$ and $OUP$ are right triangles sharing hypotenuse $OP$ with equal legs $r$. Pythagoras then forces $PT = PU = \sqrt{OP^2-r^2}$.\end{center}

### Worked examples

\begin{example}
\emph{A circle is inscribed in a triangle with sides 5, 12, 13. Find its radius.}

The triangle is right ($25+144 = 169$), with area $\frac{1}{2}(5)(12) = 30$ and $s = 15$. Using $K = rs$:
$$r = \tfrac{30}{15} = 2.$$

\emph{By equal tangents instead:} $x+y = 5$, $y+z = 12$, $z+x = 13$. Adding, $x+y+z = 15$, so $z = 10$, $x = 3$, $y = 2$. For a right triangle the two tangent lengths from the right-angle vertex both equal $r$, giving $r = 2$ \checkmark

Both routes agree, and \textbf{doing both once is how you come to trust either.}
\end{example}

\begin{example}
\emph{Two circles of radii 3 and 5 are externally tangent. Find the distance between centres, and the length of their common external tangent.}

Centres are $3+5 = 8$ apart.

For the external tangent: drop a perpendicular from the smaller centre to the radius of the larger, forming a right triangle with hypotenuse 8 and one leg $5-3 = 2$. The tangent length is
$$\sqrt{64-4} = \sqrt{60} = 2\sqrt{15}.$$
\end{example}

\begin{example}
\emph{A circle is inscribed in a right triangle with legs 6 and 8. Find its radius.}

Hypotenuse 10, area 24, $s = 12$: $r = \frac{24}{12} = 2$.

Or use the right-triangle shortcut $r = \frac{a+b-c}{2} = \frac{6+8-10}{2} = 2$ \checkmark — which follows from the tangent lengths, since the two from the right-angle vertex each equal $r$.
\end{example}

\begin{example}
\emph{From a point 10 from the centre of a circle of radius 6, find the tangent length.}
$$\sqrt{100-36} = 8.$$
\end{example}

### Isomorphs

1. Two circles of radii 4 and 9 are externally tangent. Find the distance between centres and the common external tangent length.
2. A circle is inscribed in a right triangle with legs 9 and 12. Find its radius.
3. From a point 15 from the centre of a circle of radius 9, find the tangent length.
4. A triangle has sides 7, 8, 9. Find the three tangent lengths from its vertices to the incircle.
5. Two circles of radii 2 and 7 are internally tangent. Find the distance between centres.
6. Prove the right-triangle incircle formula $r = \frac{a+b-c}{2}$.
7. A tangent meets a radius at the point of tangency. Find the angle.
8. Two tangents from an external point $P$ touch a circle at $A$ and $B$. If $PA=9$, find $PB$.
9. Two circles of radii 3 and 5 are externally tangent. Find the distance between centres.
10. Two circles of radii 3 and 8 are internally tangent. Find the distance between centres.
11. A circle of radius 5 has a chord 8. Find the distance from the centre.
12. From $P$ at distance 10 from the centre, a tangent touches a circle of radius 6. Find the tangent length.
13. Two tangents from $P$ make a $60^\circ$ angle with each other. The radius is 5. Find $OP$.
14. A circle is inscribed in a right triangle with legs 6 and 8. Find its radius.
15. Two circles of radii 4 and 9 have centres 13 apart. How many common tangents?
16. Two circles of radii 2 and 3 have centres 10 apart. How many common tangents?
17. Two circles of radii 5 and 3 have centres 2 apart. How many common tangents?
18. A circle in the first quadrant is tangent to both axes and has radius 4. Find its centre.
19. A tangent segment from $P$ is 12 and the radius is 9. Find $OP$.
20. Two tangents from $P$ touch a circle at $A$, $B$ with $\angle APB=90^\circ$ and radius 6. Find $PA$.
21. A circle inscribed in an equilateral triangle of side 6. Find its radius.
22. A circle is tangent to the $x$-axis at $(3,0)$ with radius 5. Find the two possible centres.
23. Two concentric circles have radii 5 and 13. Find the length of a chord of the larger tangent to the smaller.
24. A circle of radius 10 has two parallel chords of lengths 12 and 16 on the same side. Find the distance between them.
25. The same two chords on \emph{opposite} sides. Find the distance.
26. A circle inscribed in a triangle with sides 5, 12, 13. Find its radius.
27. Two tangent segments from an external point to a circle: one is $7$. Find the other.
28. A circle of radius $3$ is internally tangent to one of radius $8$. Find the distance between centers.
29. Two externally tangent circles have radii $4$ and $9$. A common external tangent touches both. Find its length.
30. An incircle touches the sides of a right triangle $6,8,10$. Find its radius.
31. A circle is tangent to two rays that meet at $90^\circ$, and its center is $6\sqrt{2}$ from the vertex. Find its radius $r$.

**Confusable with.** *Power of a Point*. Power of a point handles a tangent *and* a secant together. This archetype handles pure tangency configurations.

---

## Coordinate Geometry and the Shoelace Formula

\begin{trigger}
Points given as coordinates. A polygon with vertices listed. Also — and this is the real trigger — \emph{any} synthetic problem that is resisting you and has a natural place to put an origin.
\end{trigger}

### Theory

\begin{theorem}[Shoelace]
A simple polygon with vertices in order has area
$$\tfrac{1}{2}\left|\sum(x_iy_{i+1} - x_{i+1}y_i)\right|,$$
collapsing for a triangle to
$$\tfrac{1}{2}\left|x_1(y_2-y_3)+x_2(y_3-y_1)+x_3(y_1-y_2)\right|.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter, from the parallelogram area $|ad-bc|$ and triangulation.
\end{proof}

**The vertices must be in order around the polygon** — either direction, but in order. A scrambled list returns a confident wrong answer with no warning.

\begin{corollary}[Collinearity]
Three points are collinear exactly when the shoelace expression vanishes.
\end{corollary}

\begin{proof}
Zero area means a degenerate triangle.
\end{proof}

**The strategic point.** Coordinate bash is the *fallback that always works*. It converts geometry into algebra, which is slower but never requires an insight. On the contest this is a legitimate and often correct choice: **an algorithm you can execute beats an insight you might not have.**

Set up coordinates to exploit the figure: put a right angle at the origin, a side on the $x$-axis, symmetric points at $(\pm a, 0)$. A good coordinate choice makes the algebra collapse; a bad one makes it unmanageable. That choice is the skill.

\begin{theorem}[Pick]
Let $P$ be a simple polygon whose vertices are all lattice points. Let $I$ be the number of lattice points strictly inside $P$ and $B$ the number on its boundary. Then
$$[P] = I + \frac{B}{2} - 1.$$
\end{theorem}

\begin{proof}
In three steps: the formula is additive across a lattice cut; every lattice polygon breaks into \emph{primitive} triangles; and every primitive triangle has area exactly $\frac{1}{2}$. Write $\pi(P) = I + \frac{B}{2} - 1$ for the quantity Pick's formula claims equals $[P]$.

\emph{Step 1: $\pi$ is additive.} Suppose a lattice segment joining two vertices of $P$, otherwise inside it, cuts $P$ into lattice polygons $P_1$ and $P_2$. Let $k$ be the number of lattice points strictly between the cut's two endpoints. Counting:
$$I = I_1+I_2+k, \qquad B = B_1+B_2-2k-2,$$
because the $k$ points on the cut are interior to $P$ but boundary points of both pieces, and the two endpoints are counted in both $B_1$ and $B_2$. Therefore
$$\pi(P) = (I_1+I_2+k) + \tfrac{1}{2}\left(B_1+B_2-2k-2\right) - 1 = \left(I_1+\tfrac{B_1}{2}-1\right)+\left(I_2+\tfrac{B_2}{2}-1\right) = \pi(P_1)+\pi(P_2),$$
and area is additive across the same cut. So if Pick holds for both pieces it holds for $P$.

\emph{Step 2: every lattice polygon cuts into primitive triangles.} Call a lattice triangle \emph{primitive} if its only lattice points are its three vertices. Induct on the number of lattice points in and on the polygon. Any lattice polygon with more than three vertices has a lattice diagonal lying inside it, which cuts it into two smaller lattice polygons. A lattice triangle that is not primitive contains some further lattice point $X$: if $X$ is interior, join it to the three vertices; if $X$ lies on a side, join it to the opposite vertex. Either cut produces pieces with strictly fewer lattice points, so the process ends, and it ends in primitive triangles.

\emph{Step 3: a primitive triangle has area $\frac{1}{2}$.} Let $T$ have vertices $A,B,C$ and set $u = B-A$, $v = C-A$. Let $D = B+C-A$, so $ABDC$ is the parallelogram $\Pi$ spanned by $u$ and $v$.

First, $\Pi$ contains no lattice points but its four corners. For $\Pi$ is the union of $T$ and its image $T'$ under the half-turn about the midpoint of $BC$. A lattice point of $T$ must be $A$, $B$ or $C$, since $T$ is primitive. A lattice point $X$ of $T'$ maps under that half-turn to the lattice point $B+C-X$ of $T$, which must therefore be $A$, $B$ or $C$ — giving $X = D$, $X=C$ or $X=B$.

Now let $L = \mathbb{Z}u + \mathbb{Z}v$. The translates of $\Pi$ by vectors of $L$ tile the plane. Take any $z \in \mathbb{Z}^2$; it lies in some translate $w+\Pi$ with $w \in L$, and since $w$ is itself an integer vector, $z - w$ is a lattice point of $\Pi$ — hence a corner, hence in $L$. So $z \in L$, and $L = \mathbb{Z}^2$.

Thus $\{u,v\}$ is a $\mathbb{Z}$-basis of $\mathbb{Z}^2$. The matrix carrying the standard basis to $\{u,v\}$ has integer entries and an integer inverse, so its determinant divides 1 in $\mathbb{Z}$: $\det(u,v) = \pm1$. Therefore
$$[T] = \tfrac{1}{2}\left|\det(u,v)\right| = \tfrac{1}{2},$$
and for a primitive triangle $\pi(T) = 0 + \frac{3}{2} - 1 = \frac{1}{2}$ as well.

\emph{Conclusion.} Cut any lattice polygon into primitive triangles by Step 2. Pick holds on each by Step 3, and reassembling by Step 1 gives it for the whole.
\end{proof}

**The only step with any real content is the third**, and its engine is the tiling argument: a primitive triangle is half of a parallelogram so small that its lattice translates hit every integer point exactly once, which forces its area to be exactly one.

**What it is for.** Shoelace gives the area from coordinates; Pick gives it from a *lattice-point count*, and the two together make either quantity computable from the other. If a problem hands you a lattice polygon and asks for interior points, Pick is almost always the intended route — computing the area by shoelace and then solving $I = K - \frac{B}{2} + 1$ is faster than any direct count.

### Worked examples

\begin{example}
\emph{Find the area of the triangle with vertices $(0,0)$, $(4,1)$, $(2,5)$.}
$$\tfrac{1}{2}\left|0(1-5)+4(5-0)+2(0-1)\right| = \tfrac{1}{2}|0+20-2| = 9.$$
\end{example}

\begin{example}
\emph{Find the area of the quadrilateral with vertices $(0,0)$, $(5,0)$, $(6,3)$, $(1,4)$.}

In order around the polygon:
$$\tfrac{1}{2}\left|(0\cdot0 - 5\cdot0)+(5\cdot3-6\cdot0)+(6\cdot4-1\cdot3)+(1\cdot0-0\cdot4)\right| = \tfrac{1}{2}|0+15+21+0| = 18.$$
\end{example}

\begin{example}
\emph{Are $(1,2)$, $(3,6)$, $(5,10)$ collinear?}
$$1(6-10)+3(10-2)+5(2-6) = -4+24-20 = 0.$$
Yes. Equivalently the slopes agree: $\frac{6-2}{3-1} = 2 = \frac{10-6}{5-3}$.
\end{example}

\begin{example}
\emph{Three vertices of a parallelogram are $(0,0)$, $(3,1)$, $(1,4)$. Find all possible fourth vertices and the area.}

Any of the three given points can be the one "opposite" the missing vertex, so there are \textbf{three} answers:
$$(3,1)+(1,4)-(0,0) = (4,5), \quad (0,0)+(1,4)-(3,1) = (-2,3), \quad (0,0)+(3,1)-(1,4) = (2,-3).$$
All three parallelograms have the same area, since each is twice the triangle $(0,0),(3,1),(1,4)$:
$$2\cdot\tfrac{1}{2}|0(1-4)+3(4-0)+1(0-1)| = |12-1| = 11.$$
\textbf{Three answers, not one} — the question "find the fourth vertex" quietly has a casework structure, which is the Counting chapter's instinct arriving in a geometry problem.
\end{example}

### Isomorphs

1. Area of the quadrilateral with vertices $(0,0), (6,0), (7,4), (2,5)$.
2. Find the area of the triangle formed by the lines $y=x$, $y=-x+6$, and $y=0$.
3. Three vertices of a parallelogram are $(0,0), (4,1), (1,5)$. Find all fourth vertices and the area.
4. Are $(2,1)$, $(4,5)$, $(7,11)$ collinear?
5. Area of the triangle with vertices $(-2,3)$, $(4,-1)$, $(1,6)$.
6. A triangle has vertices $(0,0)$, $(a,0)$, $(0,b)$. Use shoelace to confirm the area is $\frac{1}{2}|ab|$.
7. Find the area of the triangle with vertices $(0,0)$, $(4,0)$, $(0,3)$.
8. Find the area of the triangle with vertices $(1,1)$, $(4,5)$, $(7,2)$.
9. Find the area of the quadrilateral $(0,0)$, $(5,0)$, $(5,4)$, $(0,4)$.
10. Find the area of the triangle with vertices $(2,3)$, $(5,11)$, $(12,8)$.
11. Find the midpoint of $(3,7)$ and $(9,1)$.
12. Find the distance from $(0,0)$ to $(5,12)$.
13. Find the area of the quadrilateral $(0,0)$, $(4,0)$, $(6,3)$, $(1,5)$.
14. Are $(1,2)$, $(3,6)$, $(5,10)$ collinear?
15. Find the area of the triangle $(0,0)$, $(a,0)$, $(0,b)$.
16. Find the centroid of $(0,0)$, $(6,0)$, $(3,9)$.
17. Find the area of the pentagon $(0,0)$, $(4,0)$, $(5,3)$, $(2,5)$, $(-1,3)$.
18. Find the slope of the line through $(2,5)$ and $(6,13)$.
19. Find the area of the triangle $(-2,-3)$, $(4,-1)$, $(1,6)$.
20. A triangle has vertices $(0,0)$, $(6,0)$, $(x,4)$. Find its area.
21. Find the area of the triangle with vertices $(1,0)$, $(0,1)$, $(1,1)$.
22. Find the distance from $(1,1)$ to $(4,5)$.
23. Find the area of the quadrilateral $(1,1)$, $(6,1)$, $(6,4)$, $(1,4)$.
24. Reflect $(3,5)$ over the line $y=x$.
25. Find the area of the triangle $(0,0)$, $(3,4)$, $(6,0)$.
26. A polygon has vertices listed \emph{clockwise}. Does shoelace still work?
27. Find the area of the triangle with vertices $(0,0),(6,0),(2,5)$.
28. Find the area of the quadrilateral $(0,0),(4,0),(5,3),(1,4)$.
29. Find the area of the triangle with vertices $(1,1),(4,1),(2,5)$.
30. Find the area of the triangle with vertices $(2,3),(8,3),(5,11)$.
31. A polygon has vertices $(0,0),(4,0),(4,3),(2,5),(0,3)$. Find its area.

**Confusable with.** *Area Formulas and Heron*. Heron computes area from *side lengths*; shoelace from *coordinates*. Use whichever the problem hands you.

---

## Lines and Circles in Coordinates

\begin{trigger}
Equations of lines or circles. "Find the intersection." Distance from a point to a line. Midpoints, slopes, perpendicularity.
\end{trigger}

### Theory

The essential kit:

- **Distance:** $\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$ — Pythagoras in disguise.
- **Midpoint:** $\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)$.
- **Slope:** $m = \frac{y_2-y_1}{x_2-x_1}$. Parallel $\iff$ equal slopes; perpendicular $\iff m_1m_2 = -1$.
- **Circle:** $(x-h)^2+(y-k)^2 = r^2$. Given the expanded form, **complete the square** — that's quadratics reappearing.

\begin{theorem}[Perpendicular slopes]
Two non-vertical lines are perpendicular if and only if $m_1m_2 = -1$.
\end{theorem}

\begin{proof}
Translate so they meet at the origin. Take the points $(1, m_1)$ and $(1, m_2)$ on them. The lines are perpendicular exactly when the triangle with vertices $(0,0)$, $(1,m_1)$, $(1,m_2)$ has a right angle at the origin, which by the converse of Pythagoras means
$$(1+m_1^2)+(1+m_2^2) = (m_1-m_2)^2.$$
Expanding, $2 + m_1^2+m_2^2 = m_1^2 - 2m_1m_2+m_2^2$, i.e. $2 = -2m_1m_2$, i.e. $m_1m_2 = -1$.
\end{proof}

\begin{theorem}[Distance from a point to a line]
The distance from $(x_0,y_0)$ to $ax+by+c=0$ is
$$d = \frac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}.$$
\end{theorem}

\begin{proof}
The foot of the perpendicular from $(x_0,y_0)$ is reached by moving along the direction $(a,b)$, which is perpendicular to the line (since the line's direction is $(-b,a)$ and $(a,b)\cdot(-b,a) = 0$). Write the foot as $(x_0+ta, y_0+tb)$ and require it to satisfy the line's equation:
$$a(x_0+ta)+b(y_0+tb)+c = 0 \implies t = -\frac{ax_0+by_0+c}{a^2+b^2}.$$
The distance travelled is $|t|\cdot\sqrt{a^2+b^2}$, which is the stated formula.
\end{proof}

Sanity-check it on a case you know: the distance from the origin to $x+y = 2$ should be $\sqrt{2}$, and the formula gives $\frac{|-2|}{\sqrt{2}} = \sqrt{2}$ \checkmark

### Worked examples

\begin{example}
\emph{Find the centre and radius of $x^2+y^2-6x+4y-12 = 0$.}

Complete the square in each variable:
$$(x^2-6x+9)+(y^2+4y+4) = 12+9+4 \implies (x-3)^2+(y+2)^2 = 25.$$
Centre $(3,-2)$, radius 5.
\end{example}

\begin{example}
\emph{Find the distance from $(1,2)$ to the line $3x+4y = 10$.}

Rewrite as $3x+4y-10 = 0$:
$$d = \frac{|3+8-10|}{\sqrt{9+16}} = \frac{1}{5}.$$
\end{example}

\begin{example}
\emph{Find where the line $y = x+1$ meets the circle $x^2+y^2 = 25$.}

Substitute: $x^2+(x+1)^2 = 25 \Rightarrow 2x^2+2x-24 = 0 \Rightarrow x^2+x-12 = 0 \Rightarrow (x+4)(x-3) = 0$.

So $x = -4$ or $x = 3$, giving $(-4,-3)$ and $(3,4)$. Both check: $16+9 = 25$ \checkmark and $9+16 = 25$ \checkmark

\textbf{Substituting one equation into the other} is the standard move, and it turns every line-circle intersection into a quadratic — whose discriminant then tells you whether the line is a secant, tangent, or misses entirely.
\end{example}

\begin{example}
\emph{Find the perpendicular bisector of the segment from $(1,3)$ to $(5,7)$.}

Midpoint $(3,5)$. The segment's slope is $\frac{7-3}{5-1} = 1$, so the perpendicular slope is $-1$:
$$y - 5 = -(x-3) \implies y = -x+8.$$
Check: $(1,3)$ and $(5,7)$ are equidistant from any point on it — try $(3,5)$: distances $\sqrt{4+4}$ and $\sqrt{4+4}$ \checkmark
\end{example}

### Isomorphs

1. Find the distance from $(2,1)$ to the line $5x - 12y = 3$.
2. Find where $y = 2x - 1$ meets $x^2+y^2 = 20$.
3. Find the perpendicular bisector of the segment from $(2,1)$ to $(8,9)$.
4. Find the centre and radius of $x^2+y^2+10x - 4y+13 = 0$.
5. For what $c$ is the line $y = x + c$ tangent to $x^2+y^2 = 8$? (Use the discriminant.)
6. Find the distance between the parallel lines $3x+4y = 5$ and $3x+4y = 15$.
7. Find the centre and radius of $x^2+y^2-6x+8y=0$.
8. Find the equation of the circle with centre $(2,-1)$ and radius 3.
9. Find the distance from $(0,0)$ to the line $3x+4y=25$.
10. Find where $y=x$ meets $x^2+y^2=8$.
11. Find the centre of $x^2+y^2-4x-2y-4=0$.
12. Find the radius of $x^2+y^2-4x-2y-4=0$.
13. Find the slope of the line perpendicular to $2x+3y=6$.
14. Does the line $y=5$ intersect $x^2+y^2=16$?
15. Find the length of the chord cut by $y=1$ on $x^2+y^2=25$.
16. Find the equation of the line through $(1,2)$ with slope 3.
17. Find where $x^2+y^2=25$ meets $x=3$.
18. Two circles $x^2+y^2=4$ and $(x-5)^2+y^2=9$: how many common tangents?
19. Find the distance from $(1,1)$ to the line $x+y=5$.
20. Find the tangent line to $x^2+y^2=25$ at $(3,4)$.
21. Find the circle through $(0,0)$, $(6,0)$, $(0,8)$.
22. Find the intersection of $y=2x$ and $y=-x+6$.
23. Is $(3,4)$ inside, on, or outside $x^2+y^2=20$?
24. Find the shortest distance from $(0,0)$ to the circle $(x-5)^2+y^2=4$.
25. Find the equation of the perpendicular bisector of $(0,0)$ and $(4,6)$.
26. Find the area enclosed by $x^2+y^2=9$.
27. Find the distance from $(3,4)$ to the line $3x+4y-1=0$.
28. The circle $x^2+y^2-6x+8y=0$ passes through the origin. Find its radius.
29. Find the length of the chord that the line $y=x$ cuts from $x^2+y^2=8$.
30. Two circles $x^2+y^2=25$ and $(x-8)^2+y^2=25$ intersect. Find the distance between the intersection points.
31. Find the area of the triangle formed by the line $3x+4y=12$ and the axes.

**Confusable with.** *Coordinate Geometry and the Shoelace Formula*. Same coordinate system, different questions: shoelace is about *areas*, this is about *loci and intersections*.

---

## Area Formulas and Heron

\begin{trigger}
Three side lengths given, area requested. An inscribed or circumscribed circle. "Find the area of the triangle with sides 13, 14, 15."
\end{trigger}

### Theory

\begin{theorem}[Heron]
$$K = \sqrt{s(s-a)(s-b)(s-c)}, \qquad s = \tfrac{a+b+c}{2}.$$
\end{theorem}

\begin{proof}
Proved in the foundations chapter, using only Pythagoras and algebra — deliberately no trigonometry, since the Trigonometry chapter comes later and the argument would be circular.
\end{proof}

\begin{theorem}[Area from the inradius]
$K = rs$.
\end{theorem}

\begin{proof}
Connect the incentre to each vertex, splitting the triangle into three with bases $a$, $b$, $c$ and common height $r$ — the distance from the incentre to each side, which is the inradius by definition. Their areas sum to $\frac{1}{2}r(a+b+c) = rs$.
\end{proof}

That single picture makes the formula unforgettable and connects directly to tangent lengths.

\begin{theorem}[Area from the circumradius]
$K = \frac{abc}{4R}$.
\end{theorem}

\begin{proof}
Deferred to the Trigonometry chapter, where the law of sines makes it a one-liner. Proving it here without trigonometry is possible but graceless, so this book states it here and proves it there — and says so rather than leaving a silent gap.
\end{proof}

**Know the 13-14-15 triangle.** $s = 21$ and $K = \sqrt{21\cdot8\cdot7\cdot6} = \sqrt{7056} = 84$. It appears every few years because it has integer sides *and* integer area, and every part of it is nice: the altitude to the side 14 is 12, splitting it into a $5$-$12$-$13$ and a $9$-$12$-$15$.

### Worked examples

\begin{example}
\emph{Find the area of a triangle with sides 13, 14, 15.}
$$s = 21, \qquad K = \sqrt{21\cdot8\cdot7\cdot6} = \sqrt{7056} = 84.$$
\end{example}

\begin{example}
\emph{Find the inradius and circumradius of the 13-14-15 triangle.}
$$r = \frac{K}{s} = \frac{84}{21} = 4, \qquad R = \frac{abc}{4K} = \frac{2730}{336} = \frac{65}{8}.$$
\end{example}

\begin{example}
\emph{A triangle has sides 9, 10, 17. Find its area.}
$$s = 18, \qquad K = \sqrt{18\cdot9\cdot8\cdot1} = \sqrt{1296} = 36.$$
The factor $s - c = 1$ is a warning: this triangle is nearly degenerate, since $9+10 = 19$ barely exceeds 17.
\end{example}

\begin{example}
\emph{A triangle has sides 6, 8, 10. Find its area two ways.}

Heron: $s = 12$, $K = \sqrt{12\cdot6\cdot4\cdot2} = \sqrt{576} = 24$.

But $36+64 = 100$, so it is \emph{right}, and $K = \frac{1}{2}(6)(8) = 24$ instantly \checkmark

\textbf{Check for a right triangle before reaching for Heron} — always. Heron here cost four multiplications and a square root to learn what the converse of Pythagoras tells you at a glance.
\end{example}

### Isomorphs

1. Find the area of the triangle with sides 5, 6, 7.
2. Find the inradius of the triangle with sides 9, 10, 17.
3. Find the area of the triangle with sides 7, 24, 25 — the fast way.
4. A triangle has area 84 and sides 13 and 14. Find the third side. (Two answers?)
5. Find the circumradius of the 9-10-17 triangle.
6. A triangle has sides 3, 4, 6. Find its area, and check it is obtuse.
7. Find the area of the triangle with sides 13, 14, 15.
8. Find the area of the triangle with sides 6, 8, 10.
9. Find the area of the triangle with sides 4, 13, 15.
10. Find the area of an equilateral triangle with side 10.
11. Find the inradius of the 13-14-15 triangle.
12. Find the circumradius of the 13-14-15 triangle.
13. Find the area of a triangle with sides 5, 5, 6.
14. Find the area of a triangle with sides 5, 5, 8.
15. Can a triangle have sides 2, 3, 7?
16. Find the area of a triangle with two sides 6, 8 and the included angle $30^\circ$.
17. Find the area of a triangle with two sides 6, 8 and the included angle $150^\circ$.
18. Find the area of a trapezoid with parallel sides 5, 9 and height 4.
19. Find the area of a rhombus with diagonals 10 and 24.
20. Find the area of a triangle with sides 9, 10, 17.
21. Find the inradius of the 9-10-17 triangle.
22. Find the area of a triangle with sides 3, 4, 6.
23. A triangle has sides 5 and 13 and area 30. Find the third side (there are two).
24. Find the area of a parallelogram with sides 6, 8 and an angle of $30^\circ$.
25. Find the area of a regular hexagon with side 6.
26. Find the area of a triangle with sides 7, 15, 20.
27. Find the area of a triangle with sides $13,14,15$.
28. Find the area of a triangle with sides $10,17,21$.
29. An equilateral triangle has area $9\sqrt{3}$. Find its side.
30. A triangle has sides $7,15,20$. Find its area.
31. A triangle with inradius $2$ and perimeter $24$. Find its area.

**Confusable with.** *The Pythagorean Theorem and Triples*. If the triangle is right, $\frac{1}{2}bh$ is instant and Heron wastes a minute.

---

## Solids — Volume, Surface Area, Diagonals

\begin{trigger}
A box, sphere, cylinder, cone, or pyramid. "Space diagonal." Water in a tank. A cross-section.
\end{trigger}

### Theory

- **Box** $a\times b\times c$: $V = abc$; surface $2(ab+bc+ca)$; space diagonal $\sqrt{a^2+b^2+c^2}$.
- **Cylinder:** $V = \pi r^2h$; lateral surface $2\pi rh$.
- **Cone:** $V = \frac{1}{3}\pi r^2h$; lateral surface $\pi r\ell$ with $\ell = \sqrt{r^2+h^2}$.
- **Sphere:** $V = \frac{4}{3}\pi r^3$; surface $4\pi r^2$.
- **Pyramid:** $V = \frac{1}{3}(\text{base area})h$.

\begin{theorem}[Space diagonal]
A box $a\times b\times c$ has space diagonal $\sqrt{a^2+b^2+c^2}$.
\end{theorem}

\begin{proof}
Pythagoras twice. The face diagonal across the $a\times b$ face is $\sqrt{a^2+b^2}$. That diagonal, the vertical edge $c$, and the space diagonal form a right triangle (the edge is perpendicular to the face, hence to every line in it), so the space diagonal is $\sqrt{(a^2+b^2)+c^2}$.
\end{proof}

**Derive it that way, never memorize it** — and the same argument gives the $n$-dimensional version for free.

**On the factor of $\frac{1}{3}$.** The cone and pyramid volumes cannot be honestly proved at this level: every rigorous argument needs either calculus or a limiting decomposition. This book states them and marks the boundary rather than dressing up a hand-wave. What *is* worth internalizing is the pattern — **anything tapering linearly to a point has one-third the volume of its prism**, in any dimension the contest will ask about.

**The universal technique:** reduce 3D to 2D by taking the right cross-section. A cone problem becomes a triangle problem; a sphere-in-a-cylinder problem becomes a circle-in-a-rectangle problem. Always ask: **what plane makes this two-dimensional?**

\begin{center}
\begin{tikzpicture}[scale=1.15]
  \def\a{3.2}\def\b{1.9}\def\c{1.7}
  \coordinate (O) at (0,0);
  \coordinate (X) at (\a,0);
  \coordinate (Y) at (0,\c);
  \coordinate (Z) at (\b*0.5,\b*0.42);
  \draw[thick] (O)--(X)--($(X)+(Y)$)--(Y)--cycle;
  \draw[thick] ($(O)+(Z)$)--($(X)+(Z)$)--($(X)+(Y)+(Z)$)--($(Y)+(Z)$)--cycle;
  \draw[thick] (X)--($(X)+(Z)$);
  \draw[thick] (Y)--($(Y)+(Z)$);
  \draw[thick] ($(X)+(Y)$)--($(X)+(Y)+(Z)$);
  \draw[dashed,gray] (O)--($(O)+(Z)$);
  \draw[thick,atlasamber] (O)--($(X)+(Y)+(Z)$);
  \draw[thick,atlasblue,dashed] (O)--($(X)+(Z)$);
  \node[below] at ($(O)!0.5!(X)$) {$a$};
  \node[left]  at ($(O)!0.5!(Y)$) {$c$};
  \node[below right] at ($(X)!0.5!($(X)+(Z)$)$) {$b$};
  \node[atlasamber, above] at ($(O)!0.62!($(X)+(Y)+(Z)$)$) {$d$};
  \node[atlasblue, below right] at ($(O)!0.55!($(X)+(Z)$)$) {\small $\sqrt{a^2+b^2}$};
\end{tikzpicture}
\end{center}

\begin{center}\small Two applications of Pythagoras, not one. The blue diagonal crosses the base: $\sqrt{a^2+b^2}$. The amber space diagonal is the hypotenuse of a right triangle with legs $\sqrt{a^2+b^2}$ and $c$, giving $d = \sqrt{a^2+b^2+c^2}$.\end{center}

\begin{theorem}[Euler's polyhedron formula]
For any convex polyhedron with $V$ vertices, $E$ edges and $F$ faces,
$$V - E + F = 2.$$
\end{theorem}

\begin{proof}
Remove one face and flatten the remainder onto the plane. This produces a connected planar graph with $V$ vertices and $E$ edges, whose bounded regions correspond to the $F-1$ remaining faces. \textbf{That this flattening is possible for a convex polyhedron is the one step we quote} — it is a topological fact, and the honest name for it is a lemma we are not proving. Granting it, we must show $V - E + R = 1$ where $R$ is the number of bounded regions.

Induct on $E$. If the graph has a cycle, delete any edge of that cycle: this merges two regions into one, so $E$ and $R$ each drop by 1 and $V-E+R$ is unchanged. Repeat until no cycle remains.

What is left is a connected acyclic graph — a tree — with $R=0$ bounded regions. A tree on $V$ vertices has exactly $V-1$ edges (induct: a tree with at least one edge has a leaf; delete it and both counts drop by one). So
$$V - E + R = V - (V-1) + 0 = 1.$$
Restoring the removed face adds 1 to the region count, giving $V-E+F = 2$.
\end{proof}

**Check it on the solids you know.** A cube: $8-12+6=2$ \checkmark A tetrahedron: $4-6+4=2$ \checkmark An octahedron: $6-12+8=2$ \checkmark The formula constrains which polyhedra can exist at all, and that is how the AMC uses it — given two of $V$, $E$, $F$, the third is forced.

### Worked examples

\begin{example}
\emph{A rectangular box measures $3\times4\times12$. Find its space diagonal.}
$$d = \sqrt{9+16+144} = \sqrt{169} = 13.$$
Note the structure: the face diagonal is $\sqrt{9+16} = 5$, then the space diagonal is $\sqrt{25+144} = 13$. \textbf{Two Pythagorean triples chained} — which is exactly why the problem used those numbers.
\end{example}

\begin{example}
\emph{A cylinder has volume $100\pi$ and height 4. Find its radius and lateral surface area.}
$$\pi r^2(4) = 100\pi \implies r = 5, \qquad \text{lateral} = 2\pi(5)(4) = 40\pi.$$
\end{example}

\begin{example}
\emph{A cone has radius 6 and slant height 10. Find its volume.}

The height is $\sqrt{100-36} = 8$ — a $(6,8,10)$ triangle in the cross-section.
$$V = \tfrac{1}{3}\pi(36)(8) = 96\pi.$$
The cross-section did the work: a 3D problem became a right triangle.
\end{example}

\begin{example}
\emph{A sphere is inscribed in a cube of side 6. Find the ratio of their volumes.}

The sphere has radius 3 (it touches each face at its centre), so
$$\frac{V_{\text{sphere}}}{V_{\text{cube}}} = \frac{\frac{4}{3}\pi(27)}{216} = \frac{36\pi}{216} = \frac{\pi}{6}\approx 0.524.$$
Slightly over half — worth remembering as a sanity check on any sphere-in-box problem.
\end{example}

### Isomorphs

1. A box measures $6\times6\times7$. Find its space diagonal.
2. A cylinder has volume $144\pi$ and radius 6. Find its height and lateral surface area.
3. A cone has radius 5 and slant height 13. Find its volume and lateral surface area.
4. A cube is inscribed in a sphere of radius 6. Find the cube's side and volume.
5. A pyramid has a square base of side 6 and height 4. Find its volume and slant height.
6. A box has surface area 88 and edges in ratio $1:2:3$. Find its volume.
7. Find the volume of a box $3\times4\times5$.
8. Find the surface area of a box $3\times4\times5$.
9. Find the space diagonal of a box $3\times4\times5$.
10. Find the volume of a cube with edge 6.
11. Find the surface area of a sphere of radius 3.
12. Find the volume of a sphere of radius 3.
13. Find the volume of a cylinder with radius 2 and height 5.
14. Find the volume of a cone with radius 3 and height 4.
15. Find the lateral surface area of that cone.
16. Find the volume of a pyramid with a $6\times6$ base and height 10.
17. Find the space diagonal of a cube with edge 4.
18. A cube has surface area 96. Find its volume.
19. A sphere has volume $\frac{32}{3}\pi$. Find its radius.
20. Find the volume of a cylinder with diameter 6 and height 10.
21. Find the total surface area of a cylinder with radius 2 and height 5.
22. A cone has volume $48\pi$ and radius 4. Find its height.
23. Find the volume of a regular tetrahedron with edge 6.
24. A box has volume 120 and a square base of side 4. Find its height.
25. Find the surface area of a cube with space diagonal $6\sqrt{3}$.
26. A cylinder and a cone share a radius 3 and height 4. Find the ratio of their volumes.
27. A cube has surface area $54$. Find its volume.
28. A cylinder has radius $3$ and height $10$. Find its volume ($\pi$ units).
29. A cone has radius $6$ and height $8$. Find its slant height.
30. A sphere has volume $36\pi$. Find its radius.
31. A rectangular box $2\times3\times6$: find its space diagonal.

**Confusable with.** *Similar Solids and Scaling*. If the problem compares *two similar solids*, the scaling laws shortcut everything.

---

## Similar Solids and Scaling

\begin{trigger}
"The larger cone is twice as tall." Two similar figures with a ratio given. A cone cut by a plane parallel to its base. Any problem where a shape is scaled.
\end{trigger}

### Theory

\begin{theorem}[The scaling law]
If two similar figures have linear ratio $k$, then lengths scale as $k$, areas as $k^2$, and volumes as $k^3$. In general an $n$-dimensional measure scales as $k^n$.
\end{theorem}

\begin{proof}
A similarity multiplies every length by $k$. Area is a product of two lengths, volume of three; each factor contributes one power of $k$.
\end{proof}

**This is one fact, not three.** It explains the $k^2$ of similar triangles and the $k^3$ here together, and stating it in the general form to a student is worth more than either special case.

\begin{corollary}[Frustum]
A cone cut parallel to its base at a fraction $t$ of the height from the apex leaves a small cone of volume $t^3$ times the whole, and a frustum of $1-t^3$.
\end{corollary}

\begin{proof}
The small cone is similar to the whole with $k = t$.
\end{proof}

Students who reach for the frustum formula or an integral here are working far too hard.

### Worked examples

\begin{example}
\emph{A cone is cut parallel to its base at half its height. Find the ratio of the small cone's volume to the whole.}
$$k = \tfrac{1}{2} \implies \frac{V_{\text{small}}}{V_{\text{whole}}} = \tfrac{1}{8}.$$
So the frustum below is $\frac{7}{8}$ — \textbf{a ratio that surprises people, which is why it's asked.}
\end{example}

\begin{example}
\emph{Two similar cylinders have surface areas in ratio $9:16$. Find the ratio of their volumes.}

Areas give $k^2 = \frac{9}{16}$, so $k = \frac{3}{4}$, and
$$\frac{V_1}{V_2} = k^3 = \tfrac{27}{64}.$$
\textbf{Go through $k$.} Jumping from $\frac{9}{16}$ to a volume ratio directly is where the errors live.
\end{example}

\begin{example}
\emph{A cone is cut at $\frac{1}{3}$ of its height from the apex. Find the ratio frustum : small cone.}

Small cone: $k^3 = \frac{1}{27}$. Frustum: $1 - \frac{1}{27} = \frac{26}{27}$.
$$\text{frustum} : \text{small} = 26 : 1.$$
\end{example}

\begin{example}
\emph{A model ship is $\frac{1}{50}$ scale. The real deck has area 5000 m². Find the model's, and the ratio of their displacements.}

Area scales as $k^2 = \frac{1}{2500}$:
$$5000\cdot\tfrac{1}{2500} = 2\text{ m}^2.$$
Displacement is a volume, scaling as $k^3 = \frac{1}{125000}$ — so the model displaces one hundred-and-twenty-five-thousandth as much. \textbf{Same $k$, three different exponents}, and the problem is testing whether you know which is which.
\end{example}

### Isomorphs

1. Two similar cones have volumes in ratio $8:27$. Find the ratio of their surface areas.
2. A cone is cut at $\frac{1}{4}$ of its height from the apex. Find frustum : small cone.
3. A model is $\frac{1}{20}$ scale. The real object has volume 8000 cm³. Find the model's.
4. Two similar triangles have perimeters 15 and 25. Find the ratio of their areas.
5. A sphere's radius is tripled. By what factor do its surface area and volume change?
6. Two similar solids have surface areas 50 and 200. The smaller has volume 30. Find the larger's.
7. Two similar cubes have edges 2 and 5. Find the ratio of their volumes.
8. Two similar solids have surface areas 9 and 25. Find the ratio of their volumes.
9. A model is $\frac{1}{20}$ scale. Find the ratio of the model's volume to the real one.
10. Two spheres have radii 3 and 6. Find the ratio of their surface areas.
11. Two similar cones have volumes 27 and 64. Find the ratio of their heights.
12. A cube's edge is doubled. By what factor does its surface area grow?
13. A cube's edge is tripled. By what factor does its volume grow?
14. Two similar solids have volumes in ratio $8:27$. Find the ratio of their surface areas.
15. A cone of height 9 is cut parallel to the base at height 3 from the apex. Find the ratio of the small cone to the frustum.
16. A sphere's radius grows 10\%. By what percent does its volume grow?
17. Two similar prisms have heights 4 and 10. The smaller has volume 32. Find the larger's.
18. A scale model of a building is $\frac{1}{50}$. The real building needs 2500 L of paint. How much does the model need?
19. Two similar solids have volumes 1 and 8. Find the ratio of corresponding edges.
20. A cone is cut halfway up (by height). Find the ratio of the top cone's volume to the whole.
21. Find the ratio of the frustum's volume to the whole in that same cut.
22. Two similar cylinders have radii 2 and 3. Find the ratio of their volumes.
23. A solid's dimensions are all halved. By what factor does the surface area shrink?
24. Two similar pyramids have base areas 16 and 49. Find the ratio of their volumes.
25. A statue is scaled up by 4. Its weight grows by what factor?
26. Two similar solids have total edge lengths 20 and 30. Find the ratio of their volumes.
27. Two similar solids have volumes $8$ and $27$. Find the ratio of their surface areas.
28. A model is built at $1:50$ scale. If the model holds $2$ mL, how many liters does the real object hold?
29. Two similar cones have heights $4$ and $6$. The smaller has volume $16$. Find the larger's volume.
30. A cone is cut halfway up by a plane parallel to the base. Find the ratio of the small cone's volume to the whole.
31. Two similar triangles have perimeters $12$ and $18$. Ratio of areas?

**Confusable with.** *Similar Triangles*. Same principle, different dimension: $k^2$ in the plane, $k^3$ in space.

---

## Angle Chasing and Polygons

\begin{trigger}
"Find $\angle x$." A figure full of marked angles. A regular polygon. Parallel lines with a transversal.
\end{trigger}

### Theory

\begin{theorem}[The angle toolkit]
Triangle angles sum to $180^\circ$; a convex $n$-gon's interior angles sum to $(n-2)180^\circ$; and the exterior angles of any convex polygon sum to $360^\circ$, for every $n$.
\end{theorem}

\begin{proof}
The first two are proved in the foundations chapter. For the third: each exterior angle is $180^\circ$ minus its interior angle, so the exterior sum is
$$n\cdot180^\circ - (n-2)180^\circ = 360^\circ. \qedhere$$
\end{proof}

**The exterior sum is the more useful fact and the one students forget.** It is $360^\circ$ always, independent of $n$ — so a regular $n$-gon has exterior angle $\frac{360^\circ}{n}$ and interior angle $180^\circ - \frac{360^\circ}{n}$.

\begin{proposition}[Isosceles base angles]
A triangle has two equal sides if and only if the angles opposite them are equal.
\end{proposition}

\begin{proof}
($\Rightarrow$) If $AB = AC$, then triangles $ABC$ and $ACB$ are congruent by SAS (matching $AB\to AC$, $AC\to AB$, and the shared angle at $A$), so $\angle B = \angle C$.

($\Leftarrow$) If $\angle B = \angle C$, the same two triangles are congruent by ASA, so $AB = AC$.
\end{proof}

**This is the workhorse of angle chasing.** Look for equal sides and immediately mark equal angles — and, going backwards, equal angles mean equal sides, which is how you discover lengths you were never given.

**Method.** Mark everything you know on the figure. Propagate. Angle chasing is mechanical, not creative — but it needs a large, accurate diagram, which is why the habit matters.

### Worked examples

\begin{example}
\emph{Each interior angle of a regular polygon is $156^\circ$. How many sides?}

Use the exterior angle — it is far easier:
$$\frac{360^\circ}{n} = 180^\circ - 156^\circ = 24^\circ \implies n = 15.$$
The interior route, $\frac{(n-2)180}{n} = 156$, needs an equation; the exterior route needs a division.
\end{example}

\begin{example}
\emph{A regular polygon has exterior angle $18^\circ$. Find $n$ and the interior angle.}
$$n = \frac{360}{18} = 20, \qquad \text{interior} = 180-18 = 162^\circ.$$
\end{example}

\begin{example}
\emph{In triangle $ABC$, $AB = AC$ and $\angle A = 40^\circ$. Find $\angle B$.}

Base angles are equal and sum to $180-40 = 140$:
$$\angle B = 70^\circ.$$
\end{example}

\begin{example}
\emph{In triangle $ABC$, $AB=AC$, and $D$ is on $BC$ with $AD = BD$. If $\angle BAC = 36^\circ$, find $\angle ADC$.}

Base angles: $\angle B = \angle C = \frac{180-36}{2} = 72^\circ$.

Triangle $ABD$ is isosceles with $AD = BD$, so $\angle BAD = \angle ABD = 72^\circ$. Then $\angle ADB = 180 - 144 = 36^\circ$, so
$$\angle ADC = 180 - 36 = 144^\circ.$$
Two isosceles triangles chained. \textbf{Every equal-sides mark bought two equal angles}, and that is the whole method.
\end{example}

### Isomorphs

1. Each interior angle of a regular polygon is $162^\circ$. How many sides?
2. A regular polygon has exterior angle $24^\circ$. Find $n$ and the interior angle.
3. In triangle $ABC$, $AB=AC$ and $\angle A = 50^\circ$. Find $\angle B$.
4. The interior angles of a pentagon are in ratio $2:3:3:4:6$. Find the largest.
5. In triangle $ABC$, $AB=AC$, $D$ on $BC$ with $AD=BD$, and $\angle BAC = 20^\circ$. Find $\angle ADC$.
6. A regular polygon has interior angle exactly twice its exterior angle. Find $n$.
7. Find the sum of the interior angles of a hexagon.
8. Find each interior angle of a regular pentagon.
9. Find each exterior angle of a regular octagon.
10. The interior angles of a polygon sum to $1440^\circ$. Find $n$.
11. Find each interior angle of a regular 12-gon.
12. A regular polygon has exterior angle $24^\circ$. Find $n$.
13. Find the sum of the exterior angles of any convex polygon.
14. In a triangle, two angles are $50^\circ$ and $60^\circ$. Find the exterior angle at the third vertex.
15. A regular polygon has interior angle $156^\circ$. Find $n$.
16. Find the number of diagonals of a decagon.
17. Two parallel lines are cut by a transversal. One angle is $70^\circ$. Find its co-interior angle.
18. In an isosceles triangle, the apex angle is $40^\circ$. Find a base angle.
19. A regular polygon's interior angle is twice its exterior. Find $n$.
20. Find the sum of the interior angles of a 20-gon.
21. An exterior angle of a regular polygon is $10^\circ$. Find its interior angle.
22. In triangle $ABC$, $\angle A=3x$, $\angle B=4x$, $\angle C=5x$. Find $x$.
23. Can a regular polygon have interior angle $155^\circ$?
24. Find the number of sides of a regular polygon with interior angle $162^\circ$.
25. A quadrilateral has angles $x$, $2x$, $3x$, $4x$. Find the largest.
26. Find each interior angle of a regular nonagon.
27. Find the interior angle of a regular $12$-gon.
28. The interior angles of a polygon sum to $1440^\circ$. How many sides?
29. Each exterior angle of a regular polygon is $24^\circ$. How many sides?
30. In a triangle, angles are in ratio $2:3:4$. Find the largest angle.
31. A regular pentagon and a regular hexagon share an edge, meeting at a vertex. Find the angle of the gap between their two non-shared edges at that vertex (i.e. $360^\circ-108^\circ-120^\circ$).

**Confusable with.** *Circles — The Inscribed Angle Theorem*. If a circle is in the figure, arcs beat angle-sums. If not, this is mechanical propagation.

---

## Transformations and the Reflection Trick

\begin{trigger}
"Minimize $PA + PB$." A light ray bouncing. A point reflected across a line. A path that must touch a wall. Symmetry in a figure.
\end{trigger}

### Theory

\begin{theorem}[The reflection trick]
Let $A$ and $B$ be on the same side of line $\ell$. The point $P$ on $\ell$ minimizing $PA+PB$ is the intersection of $\ell$ with segment $A'B$, where $A'$ is the reflection of $A$ across $\ell$. The minimum value is $A'B$.
\end{theorem}

\begin{proof}
Reflection across $\ell$ is an isometry fixing $\ell$ pointwise, so $PA = PA'$ for every $P$ on $\ell$. Hence
$$PA+PB = PA'+PB \ge A'B$$
by the triangle inequality, with equality exactly when $P$ lies on segment $A'B$. Since $A'$ and $B$ are on opposite sides of $\ell$, that segment does cross $\ell$, so the minimum is attained.
\end{proof}

**This is the triangle inequality with a costume on**, and the costume is the reflection that turns a bent path into a straight one. Once $PA+PB$ becomes $PA'+PB$, the answer is "a straight line is shortest" and nothing more.

\begin{proposition}[Isometries]
Reflections, rotations, and translations preserve all lengths and angles, hence all areas.
\end{proposition}

\begin{proof}
Each is defined to preserve distance; angles and areas are determined by distances.
\end{proof}

That is why reflecting is *free*: you may reflect any part of a figure and lose no information.

### Worked examples

\begin{example}
\emph{$P = (0,3)$ and $Q = (6,5)$ lie above the $x$-axis. Find the point $A$ on the axis minimizing $PA + AQ$.}

\begin{center}
\begin{tikzpicture}[scale=0.62]
  \draw[->] (-1.5,0) -- (8,0) node[right] {$x$};
  \draw[->] (0,-6.2) -- (0,6.5) node[above] {$y$};
  \fill (0,3) circle (2.4pt) node[left] {$P$};
  \fill (6,5) circle (2.4pt) node[above right] {$Q$};
  \fill (6,-5) circle (2.4pt) node[below right] {$Q'$};
  \coordinate (A) at (2.25,0);
  \fill (A) circle (2.4pt) node[above left] {$A$};
  \draw[thick] (0,3)--(A)--(6,5);
  \draw[dashed] (A)--(6,-5);
  \draw[dashed] (6,5)--(6,-5);
  \draw[dotted,thick] (0,3)--(6,-5);
\end{tikzpicture}
\end{center}

Reflect $Q$ across the axis to $Q' = (6,-5)$. For every $A$ on the axis, $AQ = AQ'$, so the bent path $PA + AQ$ has the same length as $PA + AQ'$ — and the dotted straight segment $PQ'$ is the shortest such path:
$$PA + AQ \;\ge\; PQ' = \sqrt{36+64} = 10.$$
Equality when $A$ lies on $PQ'$. That line has slope $\frac{-5-3}{6} = -\frac{4}{3}$, so $y = 3 - \frac{4}{3} x$ meets $y = 0$ at $x = \frac{9}{4}$:
$$A = \left(\tfrac{9}{4}, 0\right), \qquad \min = 10.$$
\textbf{The figure is the proof.} The solid path and the dotted path have equal length; one is obviously shortest.
\end{example}

\begin{example}
\emph{$A = (1,3)$ and $B = (5,1)$ are above the $x$-axis. Find the point $P$ on the $x$-axis minimizing $PA+PB$, and the minimum.}

Reflect $A$ to $A' = (1,-3)$. The minimum is
$$A'B = \sqrt{(5-1)^2+(1+3)^2} = \sqrt{32} = 4\sqrt{2}.$$
For $P$: the line from $(1,-3)$ to $(5,1)$ has slope 1, equation $y = x - 4$, hitting $y=0$ at $x = 4$. So $P = (4,0)$.

Check: $PA = \sqrt{9+9} = 3\sqrt{2}$, $PB = \sqrt{1+1} = \sqrt{2}$, sum $4\sqrt{2}$ \checkmark
\end{example}

\begin{example}
\emph{Same $A$ and $B$, but now maximize $|PA - PB|$ over $P$ on the $x$-axis.}

Do \emph{not} reflect. Here the triangle inequality gives $|PA - PB| \le AB$ directly, with equality when $P$ is on line $AB$ extended. Line $AB$ has slope $\frac{1-3}{5-1} = -\frac{1}{2}$, equation $y = -\frac{1}{2}x + \frac{7}{2}$, meeting $y = 0$ at $x = 7$. So $P = (7,0)$ and the maximum is $AB = \sqrt{16+4} = 2\sqrt{5}$.

\textbf{Minimize a sum: reflect. Maximize a difference: don't.} Reflecting here would be a reflex applied without reading, and it would give the wrong answer.
\end{example}

\begin{example}
\emph{A billiard ball at $(2,3)$ must bounce off the $x$-axis and hit $(8,5)$. Where does it strike?}

Reflect the target: $(8,-5)$. The straight path from $(2,3)$ to $(8,-5)$ has slope $\frac{-5-3}{8-2} = -\frac{4}{3}$, equation $y - 3 = -\frac{4}{3}(x-2)$, hitting $y=0$ at $x = 2 + \frac{9}{4} = \frac{17}{4}$.

So it strikes $\left(\frac{17}{4}, 0\right)$. The angle of incidence equals the angle of reflection — \textbf{that physical law is this theorem}, not a separate fact.
\end{example}

\begin{example}
\emph{A rectangular room is $6\times8$. A spider at one corner walks to the opposite corner along the walls and floor. Find the shortest path.}

Unfold the surfaces into a plane — the 3D analogue of reflecting. Different unfoldings give different straight-line distances, and the shortest is the answer; for a $6\times8$ \emph{floor} with height $h$ the candidates are $\sqrt{(6+h)^2+8^2}$ and $\sqrt{(8+h)^2+6^2}$.

\textbf{The technique generalizes: reflection flattens a bent path in 2D, unfolding flattens it in 3D.} Both replace "shortest bent path" with "straight line," which is the only shortest-path fact anyone has.
\end{example}

### Isomorphs

1. $A = (2,1)$, $B = (6,3)$, both above the $x$-axis. Minimize $PA+PB$ for $P$ on the axis.
2. Same points: maximize $|PA-PB|$.
3. A ball at $(1,2)$ bounces off the $x$-axis to hit $(7,4)$. Where does it strike?
4. $A = (0,2)$ and $B = (4,6)$; minimize $PA + PB$ for $P$ on the $x$-axis.
5. Why does reflecting fail if $A$ and $B$ are on *opposite* sides of $\ell$?
6. A point $P$ inside an acute triangle minimizes $PA+PB+PC$. What is special about the angles at $P$? (Beyond scope — but worth knowing the answer is $120^\circ$.)
7. Points $A=(1,3)$ and $B=(7,5)$ lie above the $x$-axis. Find the least value of $AP+PB$ for $P$ on the $x$-axis.
8. For that same $A$ and $B$, find the $x$-coordinate of the minimising point $P$.
9. Reflect the point $(4,7)$ over the $x$-axis.
10. Reflect the point $(4,7)$ over the $y$-axis.
11. Reflect the point $(4,7)$ over the line $y=x$.
12. Reflect the point $(4,7)$ over the origin.
13. Reflect $(2,5)$ over the line $y=3$.
14. Reflect $(2,5)$ over the line $x=-1$.
15. A ball at $(0,2)$ bounces off the $x$-axis and reaches $(6,4)$. Find the total distance travelled.
16. Rotate $(3,0)$ by $90^\circ$ counterclockwise about the origin.
17. Rotate $(1,2)$ by $90^\circ$ counterclockwise about the origin.
18. Rotate $(1,2)$ by $180^\circ$ about the origin.
19. Translate $(5,1)$ by the vector $(-3,4)$.
20. A reflection over $y=x$ followed by a reflection over the $x$-axis. What single transformation is this?
21. How many lines of symmetry does a regular hexagon have?
22. How many lines of symmetry does a non-square rectangle have?
23. A figure has $90^\circ$ rotational symmetry about a point. What is its order of rotational symmetry?
24. Reflect the line $y=2x+1$ over the $x$-axis.
25. Reflect the point $(a,b)$ over the line $y=-x$.
26. A point is reflected over the $x$-axis, then over the $y$-axis. What single transformation results?
27. A point $(3,4)$ is reflected over the line $y=x$. Find the image.
28. Reflect $(5,2)$ over the $x$-axis, then over the $y$-axis. Find the image.
29. A light ray from $(0,3)$ reflects off the $x$-axis to reach $(8,5)$. Find the total path length.
30. Find the shortest path from $(1,1)$ to the line $y=0$ to $(5,4)$.
31. A translation takes $(2,3)$ to $(5,7)$. Where does it take $(0,0)$?

**Confusable with.** *Lines and Circles in Coordinates*. The reflection trick is a *strategy*; coordinates are the *machinery* for executing it. You will usually need both.

---

## Inscribed and Circumscribed Circles

\begin{trigger}
"A circle is inscribed in..." "...circumscribed about..." Incentre, circumcentre, inradius, circumradius. A triangle with a circle touching all three sides.
\end{trigger}

### Theory

\begin{theorem}[The incentre exists]
The three angle bisectors of a triangle meet at a point equidistant from all three sides.
\end{theorem}

\begin{proof}
A point is equidistant from the two sides of an angle exactly when it lies on the bisector — since dropping perpendiculars to the two sides creates congruent right triangles (AAS, sharing the hypotenuse).

Let $I$ be the intersection of the bisectors from $A$ and $B$. Being on the first, $I$ is equidistant from $AB$ and $AC$; being on the second, equidistant from $AB$ and $BC$. So it is equidistant from $AC$ and $BC$, hence lies on the bisector from $C$. The common distance $r$ is the inradius, and the circle of radius $r$ at $I$ touches all three sides.
\end{proof}

\begin{theorem}[The circumcentre exists]
The three perpendicular bisectors of the sides meet at a point equidistant from all three vertices.
\end{theorem}

\begin{proof}
A point is equidistant from $A$ and $B$ exactly when it lies on the perpendicular bisector of $AB$. Let $O$ be where the bisectors of $AB$ and $BC$ meet: then $OA = OB$ and $OB = OC$, so $OA = OC$ and $O$ lies on the third bisector too. The common distance $R$ is the circumradius.
\end{proof}

**The two proofs are the same proof**, run on "equidistant from two sides" and "equidistant from two vertices". Seeing that once is worth more than memorizing both.

\begin{corollary}[The key formulas]
$$K = rs \implies r = \frac{K}{s}, \qquad K = \frac{abc}{4R} \implies R = \frac{abc}{4K}.$$
\end{corollary}

\begin{proof}
The first is proved above under Heron; the second is deferred to the Trigonometry chapter.
\end{proof}

\begin{proposition}[Right triangles]
In a right triangle, the circumcentre is the midpoint of the hypotenuse and $R = \frac{c}{2}$; and $r = \frac{a+b-c}{2}$.
\end{proposition}

\begin{proof}
For $R$: by Thales the hypotenuse subtends a right angle, so it is a diameter. For $r$: the tangent lengths from the right-angle vertex both equal $r$ (the two tangent points and the vertex form a square with the incentre), and by the semiperimeter corollary that tangent length is $s - c$. So $r = s-c = \frac{a+b+c}{2} - c = \frac{a+b-c}{2}$.
\end{proof}

\begin{center}
\begin{tikzpicture}[scale=1.0]
  \coordinate (A) at (0,3.3);
  \coordinate (B) at (-2.7,0);
  \coordinate (C) at (2.5,0);
  \draw[thick] (A)--(B)--(C)--cycle;
  % incentre and inradius (computed exactly from side lengths)
  \coordinate (I) at (-0.03812,1.26141);
  \draw[thick,atlasteal] (I) circle (1.26141);
  \fill[atlasteal] (I) circle (1.1pt);
  \node[atlasteal, right=1pt] at (I) {\small $I$};
  \draw[atlasteal,thick] (I)--(-0.03812,0);
  \node[atlasteal, right=0pt] at (-0.03812,0.63070) {\small $r$};
  % circumcentre and circumradius
  \coordinate (O) at (-0.10000,0.62727);
  \draw[thick,atlasblue] (O) circle (2.67460);
  \fill[atlasblue] (O) circle (1.1pt);
  \node[atlasblue, left=1pt] at (O) {\small $O$};
  \draw[atlasblue,thick,dashed] (O)--(A);
  \node[atlasblue, left] at ($(O)!0.55!(A)$) {\small $R$};
  \node[above] at (A) {$A$};
  \node[below left] at (B) {$B$};
  \node[below right] at (C) {$C$};
\end{tikzpicture}
\end{center}

\begin{center}\small The incircle (teal) touches all three sides; its centre $I$ is where the angle bisectors meet, and $K = rs$. The circumcircle (blue) passes through all three vertices; its centre $O$ is where the perpendicular bisectors meet, and $K = \frac{abc}{4R}$. Two different circles, two different centres — students routinely conflate them.\end{center}

### Worked examples

\begin{example}
\emph{Find the inradius and circumradius of the 3-4-5 triangle.}
$$K = 6, \quad s = 6 \implies r = 1; \qquad R = \tfrac{5}{2} \text{ (half the hypotenuse)}.$$
Check with the shortcut: $r = \frac{3+4-5}{2} = 1$ \checkmark
\end{example}

\begin{example}
\emph{An equilateral triangle has side 6. Find $r$ and $R$.}
$$K = \frac{36\sqrt{3}}{4} = 9\sqrt{3}, \quad s = 9 \implies r = \frac{9\sqrt{3}}{9} = \sqrt{3}.$$
$$R = \frac{6\cdot6\cdot6}{4\cdot9\sqrt{3}} = \frac{216}{36\sqrt{3}} = \frac{6}{\sqrt{3}} = 2\sqrt{3}.$$
Note $R = 2r$ — true for every equilateral triangle, since the centroid, incentre, and circumcentre coincide and the centroid divides the median $2:1$.
\end{example}

\begin{example}
\emph{A triangle has $r = 4$ and sides 13, 14, 15. Verify with $K = rs$.}
$$rs = 4\cdot21 = 84 = K \text{ \checkmark}$$
\end{example}

\begin{example}
\emph{Where is the circumcentre of an obtuse triangle?}

Outside the triangle. The perpendicular bisectors still concur, but the concurrency point falls beyond the longest side — because the circumradius must "see" the obtuse angle as an inscribed angle over a \emph{minor} arc.

The incentre, by contrast, is \emph{always} inside, since it is equidistant from the three sides and interior by construction. \textbf{A student who assumes both centres are inside will mis-draw the figure}, and in geometry a mis-drawn figure is a lost problem.
\end{example}

### Isomorphs

1. Find $r$ and $R$ for the 5-12-13 triangle.
2. An equilateral triangle has side 10. Find $r$ and $R$.
3. Find $r$ for the triangle with sides 9, 10, 17.
4. A triangle has $R = 5$ and sides 6, 8. Find the third side if it is right.
5. Where is the circumcentre of a right triangle? Of an acute triangle?
6. Show that for any triangle, $R \ge 2r$. (Euler's inequality — beyond scope; verify it on 3-4-5 and equilateral.)
7. Find the inradius of a triangle with area 30 and semiperimeter 15.
8. Find the inradius of a right triangle with legs 3, 4.
9. Find the circumradius of a right triangle with legs 6, 8.
10. Find the circumradius of a triangle with sides 5, 6, 7.
11. Find the inradius of that same 5-6-7 triangle.
12. Find the inradius of an equilateral triangle with side 6.
13. Find the circumradius of an equilateral triangle with side 6.
14. For an equilateral triangle, find the ratio $R:r$.
15. A circle is inscribed in a square of side 8. Find its radius.
16. A circle is circumscribed about a square of side 8. Find its radius.
17. Find the ratio of the areas of the circumscribed to the inscribed circle of a square.
18. A circle is inscribed in a regular hexagon of side 6. Find its radius.
19. A circle is circumscribed about a regular hexagon of side 6. Find its radius.
20. Find the inradius of a triangle with sides 9, 12, 15.
21. Find the circumradius of a triangle with sides 9, 12, 15.
22. A triangle has inradius 2 and perimeter 24. Find its area.
23. Find the distance between the incentre and circumcentre of an equilateral triangle.
24. Euler: $OI^2=R(R-2r)$. For $R=5$, $r=2$, find $OI$.
25. Can a triangle have $R=2$ and $r=2$?
26. A right triangle has inradius 2 and hypotenuse 13. Find its perimeter.
27. Find the inradius of the 5-12-13 triangle.
28. A circle inscribed in a triangle touches the sides, splitting each into two tangent lengths. If $s=15$ and one side is 8, find the tangent length from the opposite vertex.
29. A right triangle has legs $6,8$. Find its inradius.
30. A right triangle has legs $6,8$. Find its circumradius.
31. An equilateral triangle has side $6$. Find its inradius.
32. A triangle has area $30$ and semiperimeter $10$. Find its inradius.
33. A triangle with sides $13,14,15$ has area $84$. Find its circumradius.

**Confusable with.** *Tangents, Radii, and Tangent Lengths*. Tangent lengths are the *mechanism*; $r$ and $R$ are the *quantities*. Incircle problems usually need both.

---

## Regular Polygons and Decomposition

\begin{trigger}
A regular polygon. "Find the area of the hexagon." A figure that decomposes into triangles. A shaded region between shapes.
\end{trigger}

### Theory

\begin{theorem}[Area of a regular $n$-gon]
A regular $n$-gon with side $s$ and apothem $a$ (the distance from the centre to a side) has area
$$K = \tfrac{1}{2}\cdot a\cdot P = \tfrac{1}{2} a\,ns,$$
where $P$ is the perimeter.
\end{theorem}

\begin{proof}
Join the centre to every vertex, cutting the polygon into $n$ congruent triangles, each with base $s$ and height $a$. Each has area $\frac{1}{2}as$, and there are $n$ of them.
\end{proof}

**That formula is $\frac{1}{2}\cdot\text{apothem}\times\text{perimeter}$, and it is the polygon version of a circle's $\frac{1}{2}\cdot r\cdot 2\pi r = \pi r^2$** — the same decomposition, with the apothem becoming the radius in the limit. Pointing that out to a student explains both formulas at once.

\begin{corollary}[Hexagon]
A regular hexagon of side $s$ has area $\frac{3\sqrt{3}}{2}s^2$.
\end{corollary}

\begin{proof}
Its six central triangles are equilateral, since the central angle is $\frac{360}{6} = 60^\circ$ and the two radii are equal — an isosceles triangle with a $60^\circ$ apex is equilateral. Each has area $\frac{s^2\sqrt{3}}{4}$, so the total is $6\cdot\frac{s^2\sqrt{3}}{4} = \frac{3\sqrt{3}}{2}s^2$.
\end{proof}

**The hexagon is the one to know cold**, because its central triangles are equilateral — which also means its side equals its circumradius, a fact the contest uses constantly.

**The decomposition habit.** Any shaded-region problem is a subtraction: find the enclosing shape, find the pieces removed, subtract. That is complementary counting from the Counting chapter, applied to area, and it is the same instinct.

\begin{center}
\begin{tikzpicture}[scale=1.5]
  \def\R{1.35}
  \coordinate (O) at (0,0);
  \foreach \k in {0,...,5} { \coordinate (V\k) at ({60*\k}:\R); }
  \draw[thick] (V0)--(V1)--(V2)--(V3)--(V4)--(V5)--cycle;
  \foreach \k in {0,...,5} { \draw[atlasblue!55] (O)--(V\k); }
  \coordinate (M) at ($(V0)!0.5!(V1)$);
  \draw[thick,atlasamber] (O)--(M);
  \draw[atlasamber!70] ($(M)!0.16cm!(O)$) -- ($($(M)!0.16cm!(O)$)+($(M)!0.16cm!(V1)$)-(M)$) -- ($(M)!0.16cm!(V1)$);
  \fill (O) circle (1.1pt);
  \node[below] at (O) {$O$};
  \node[atlasamber, above right=-3pt] at ($(O)!0.55!(M)$) {$a$};
  \node[below] at ($(V3)!0.5!(V4)$) {$s$};
\end{tikzpicture}
\end{center}

\begin{center}\small A regular hexagon cut into six congruent triangles from the centre. The apothem $a$ is the height of each and the side $s$ its base, so $K = 6\cdot\tfrac{1}{2} as = \tfrac{1}{2} aP$. The same cut works for every regular $n$-gon.\end{center}

### Worked examples

\begin{example}
\emph{A regular hexagon has side 4. Find its area.}
$$K = \frac{3\sqrt{3}}{2}(16) = 24\sqrt{3}.$$
Or directly: six equilateral triangles of side 4, each $\frac{16\sqrt{3}}{4} = 4\sqrt{3}$, total $24\sqrt{3}$ \checkmark
\end{example}

\begin{example}
\emph{A regular hexagon is inscribed in a circle of radius 6. Find the area between the circle and the hexagon.}

The hexagon's side equals the circumradius, so $s = 6$ and $K_{\text{hex}} = \frac{3\sqrt{3}}{2}(36) = 54\sqrt{3}$. The circle is $36\pi$.
$$36\pi - 54\sqrt{3} \approx 113.10 - 93.53 = 19.57.$$
Subtraction — the decomposition habit.
\end{example}

\begin{example}
\emph{A regular octagon has side 2. Find its area.}

Central angle $45^\circ$. The apothem is $a = \frac{s}{2}\cot\frac{180^\circ}{n} = 1\cdot\cot 22.5^\circ = 1+\sqrt{2}$.
$$K = \tfrac{1}{2}\cdot(1+\sqrt{2})\cdot(8\cdot2) = 8(1+\sqrt{2})\approx 19.31.$$
The $\cot22.5^\circ$ is trigonometry, hence AMC 12. \textbf{For the AMC 10, get the octagon by cutting corners off a square instead:} a square of side $2+2\sqrt{2}$ with four corner triangles of legs $\sqrt{2}$ removed gives $(2+2\sqrt{2})^2 - 4\cdot\frac{1}{2}\cdot2 = 12+8\sqrt{2} - 4 = 8+8\sqrt{2}$ \checkmark — same answer, no trigonometry.
\end{example}

\begin{example}
\emph{A square of side 4 has a quarter-circle of radius 4 drawn from each of two opposite corners. Find the area of their overlap.}

Each quarter-circle has area $4\pi$. Together they cover the square except the two "corner" regions, but they also overlap. By inclusion–exclusion on the square:
$$4\pi + 4\pi - [\text{overlap}] = [\text{covered}].$$
The covered region is the whole square here, $16$, only if the quarter-circles reach everywhere — they do, since radius 4 from opposite corners covers the square. So
$$[\text{overlap}] = 8\pi - 16 \approx 9.13.$$
\textbf{Inclusion–exclusion, from the Counting chapter, computing an area.} The chapters really are one subject.
\end{example}

### Isomorphs

1. A regular hexagon has side 5. Find its area.
2. A regular hexagon is inscribed in a circle of radius 10. Find the area between them.
3. A regular dodecagon ($n=12$) is inscribed in a circle of radius 1. Find its area. (Twelve isosceles triangles with apex $30^\circ$.)
4. A square of side 6 has a semicircle on each side, bulging outward. Find the total area of the figure.
5. An equilateral triangle of side 6 has a circle inscribed. Find the area between them.
6. A regular hexagon of side 2 has a circle inscribed (touching all six sides). Find the area between them.
7. Find the area of a regular hexagon with side 6 by decomposing it.
8. Find the area of a regular hexagon with side 4.
9. Find the apothem of a regular hexagon with side 6.
10. Find the area of a regular hexagon using $\frac{1}{2}ap$, with side 6.
11. A regular hexagon is inscribed in a circle of radius 6. Find the hexagon's area.
12. Find the ratio of that hexagon's area to the circle's.
13. Find the area of a regular octagon with side 4.
14. A regular octagon is formed by cutting the corners off a square of side $4+4\sqrt{2}$. Find the leg of each cut triangle.
15. Find the area of a regular 12-gon inscribed in a circle of radius 1.
16. Find the area of a regular $n$-gon inscribed in a circle of radius $R$.
17. A regular hexagon has area $96\sqrt{3}$. Find its side.
18. Find the area of an equilateral triangle with side 6.
19. A regular hexagon is divided by its three main diagonals. How many triangles result?
20. Find the number of diagonals of a regular hexagon.
21. Joining alternate vertices of a regular hexagon of side 2 forms an equilateral triangle. Find its area.
22. Find the ratio of that triangle's area to the hexagon's.
23. Find each interior angle of a regular hexagon.
24. A regular hexagon and an equilateral triangle have the same perimeter 36. Find the ratio of their areas.
25. Find the area of a regular pentagon with side 4 (exact form).
26. A regular hexagon is inscribed in a circle, and another is circumscribed about it. Find the ratio of their areas.
27. Find the side of a regular hexagon whose area equals that of an equilateral triangle of side 12.
28. A regular hexagon of side 1 is decomposed into rhombi. How many rhombi of $60^\circ$-$120^\circ$ tile it?
29. Find the perimeter of a regular hexagon inscribed in a circle of radius 5.
30. A regular hexagon has side $4$. Find its area.
31. A regular hexagon is inscribed in a circle of radius $6$. Find its area.
32. A regular octagon has side $1$. Find its area.
33. A regular hexagon has area $6\sqrt{3}$. Find its side.
34. A regular dodecagon is inscribed in a circle of radius $2$. Find its area.

**Confusable with.** *Area Formulas and Heron*. Heron is for a *single* triangle from its sides. This archetype is for *decomposing* a figure into pieces you already know.

---

## Answers to Isomorphs
**Similar Triangles.** (1) $\frac{6}{4} = \frac{h}{30}$, so $h = 45$ feet. (2) $h = \sqrt{9\cdot16} = 12$; hypotenuse $25$; legs $\sqrt{25\cdot9} = 15$ and $\sqrt{25\cdot16} = 20$ — the $(15,20,25)$ triple. (3) $k^2 = \frac{75}{27} = \frac{25}{9}$, $k = \frac{5}{3}$; perimeter $18\cdot\frac{5}{3} = 30$. (4) $k = \frac{1}{3}$, so $[ADE] = \frac{1}{9}[ABC]$ and $[ADE]:[DBCE] = 1:8$. (5) $k = \frac{3}{2}$, area $20\cdot\frac{9}{4} = 45$. (6) $k = \frac{1}{2}$, volume ratio $\frac{1}{8}$. (7) $16$ --- ratio $\frac{AD}{AB}=\frac{3}{8}$. (8) $\frac{4}{7}$ --- the square root of the area ratio. (9) $40$ --- same sun angle. (10) $9$ --- geometric mean: $6^2=4x$. (11) $\frac{1}{9}$ --- $k^2$ with $k=\frac{1}{3}$. (12) $\frac{4}{25}$ --- $k=\frac{AD}{AB}=\frac{2}{5}$, so the ratio is $k^2$. (13) $\frac{4}{9}$ --- $k=\frac{2}{3}$, areas scale by $k^2$. (14) $36$ --- $k=\frac{3}{2}$. (15) $2$ --- the centroid divides $2:1$. (16) $18$ --- $k=\frac{3}{2}$, so $k^2=\frac{9}{4}$. (17) $12$ --- geometric mean $\sqrt{9\cdot16}$. (18) $15\text{ and }20$ --- $\sqrt{9\cdot25}$ and $\sqrt{16\cdot25}$. (19) $\frac{8}{27}$ --- $k=\frac{2}{3}$, volumes by $k^3$. (20) $75$ --- $27\cdot\frac{25}{9}$. (21) $\frac{\sqrt{2}}{2}$ --- $k^2=\frac{1}{2}$. (22) $4\sqrt{3}\text{ by }6\sqrt{3}$ --- $k=\sqrt{3}$. (23) $\frac{25}{64}$ --- $k^2$. (24) $\frac{1}{8}$ --- $\frac{k^2}{1-k^2}$ with $k=\frac{1}{3}$. (25) $16$ --- proportion. (26) $20$ --- $k=\frac{3}{4}$. (27) $45$ --- $\frac{6}{4}=\frac{h}{30}$. (28) $9$ --- $\frac{AD}{DB}=\frac{AE}{EC}$. (29) $15$ --- ratio $\sqrt{75/27}=5/3$. (30) $\frac{48}{5}$ --- $\frac{12\cdot16}{20}$. (31) $6$ --- geometric mean $\sqrt{4\cdot9}$.

**The Pythagorean Theorem and Triples.** (1) Other side $\sqrt{289-64} = 15$; area $120$. (2) $\sqrt{36+64} = 10$. (3) Height $3\sqrt{3}$; area $9\sqrt{3}$. (4) $121+3600 = 3721 = 61^2$, right. For 62: $3721 < 3844$, obtuse. (5) $2x+6 = 14$ so $x=4$; height $\sqrt{25-16} = 3$; area $\frac{1}{2}(6+14)(3) = 30$. (6) Top starts at $\sqrt{625-49} = 24$, ends at $\sqrt{625-225} = 20$; descends $4$. (7) $29$ --- a primitive triple. (8) $24$ --- $7$-$24$-$25$. (9) $41$ --- $9$-$40$-$41$. (10) $5$ --- $5$-$12$-$13$. (11) $13$ --- $\sqrt{9+16+144}$. (12) $\text{Yes}$ --- $64+225=289$. (13) $7$ --- $7$-$24$-$25$. (14) $5 \sqrt{3}$ --- $\frac{a\sqrt{3}}{2}$. (15) $\frac{36}{5}$ --- $\frac{ab}{c}$ with $c=15$. (16) $(16,63,65)\text{ and }(33,56,65)$ --- $65=5\cdot13$: two representations. (17) $17$ --- half-diagonals are legs. (18) $17$ --- $8$-$15$-$17$. (19) $30$ --- $5$-$12$-$13$. (20) $10$ --- $d=s\sqrt{2}$. (21) $\text{Yes}$ --- $\gcd(20,21)=1$ and $400+441=841$. (22) $12\text{ and }16$ --- $k=4$. (23) $3$ --- $3+6=9$. (24) $6 \sqrt{3}$ --- $a\sqrt{3}$. (25) $5$ --- $5$-$12$-$13$. (26) $10$ --- the other leg is 8. (27) $41$ --- the $9$-$40$-$41$ triple. (28) $8$ --- $x^2+(x+7)^2=289$. (29) $11$ --- $\sqrt{4+36+81}=\sqrt{121}$. (30) $10$ --- $\sqrt{36+64}$. (31) $17$ --- $\sqrt{8^2+15^2}$.

**Special Right Triangles.** (1) $\frac{14^2}{2} = 98$. (2) $s^2 = 64$, $s = 8$; height $4\sqrt{3}$. (3) Hypotenuse 10, long leg $5\sqrt{3}$. (4) Opposite sides $4\sqrt{3}$ apart; opposite vertices $8$ apart. (5) Legs 6, area 18. (6) $s = 2R\sin60^\circ = 6\sqrt{3}$; area $\frac{(6\sqrt{3})^2\sqrt{3}}{4} = 27\sqrt{3}$. (7) $6$ --- half the hypotenuse. (8) $5 \sqrt{2}$ --- $\frac{h}{\sqrt{2}}$. (9) $4 \sqrt{3}$ --- $\frac{a\sqrt{3}}{2}$. (10) $5 \sqrt{3}$ --- $\times\sqrt{3}$. (11) $32$ --- $\frac{d^2}{2}$. (12) $6 \sqrt{3}$ --- $a=\frac{2h}{\sqrt{3}}$. (13) $12$ --- shorter leg 6. (14) $9 \sqrt{3}$ --- $\frac{\sqrt{3}}{4}a^2$. (15) $7 \sqrt{2}$ --- $\times\sqrt{2}$. (16) $10$ --- twice the side. (17) $6\sqrt{2}$ --- the legs are 6, so the hypotenuse is $6\sqrt{2}$. (18) $12$ --- legs $6$ and $6\sqrt{3}$. (19) $2 \sqrt{3}$ --- the $30$-$60$-$90$ inside. (20) $5 \sqrt{2}$ --- side 5. (21) $6 \sqrt{3}$ --- $a=R\sqrt{3}$. (22) $6 \sqrt{3}$ --- legs $2\sqrt{3}$ and 6. (23) $10$ --- side $5\sqrt{2}$. (24) $4$ --- six equilateral triangles. (25) $9 \sqrt{3}$ --- side 6. (26) $25$ --- hypotenuse is the diameter 10. (27) $5$ --- opposite $30^\circ$ is half the hypotenuse. (28) $4 \sqrt{2}$ --- $\frac{8}{\sqrt{2}}$. (29) $3 \sqrt{3}$ --- $\frac{6\sqrt{3}}{2}$. (30) $25$ --- legs $\frac{10}{\sqrt{2}}$; area $\frac{1}{2}\cdot50$. (31) $6 \sqrt{3}$ --- longer leg $=\frac{\sqrt{3}}{2}\cdot$hyp.

**Area Ratios via Shared Height or Base.** (1) $\frac{3}{7}\cdot56 = 24$. (2) $[ABD] = \frac{2}{5}\cdot40 = 16$; $[ABE] = \frac{1}{2}\cdot16 = 8$. (3) $[ADC] = \frac{2}{3}$, then $[ADE] = \frac{1}{2}[ADC] = \frac{1}{3}$. (4) Each is $\frac{1}{6}$. (5) $[BDE]$: from $B$, $BD:BC = 1:5$ and $BE:BA = 2:5$, so $[BDE] = \frac{1}{5}\cdot\frac{2}{5} = \frac{2}{25}$. (6) Equal — same base, same height. (7) $\frac{2}{3}$ --- same height from $A$. (8) $\frac{1}{2}$ --- the median halves the area. (9) $\frac{1}{10}$ --- chain two ratios. (10) $6$ --- six. (11) $3$ --- shared height from $C$. (12) $\frac{3}{5}$ --- same height. (13) $1:2:3$ --- same height. (14) $8$ --- $\frac{1}{3}$ of 24. (15) $\frac{1}{2}$ --- a diagonal halves it. (16) $\frac{1}{6}$ --- $\frac{1}{3}\cdot\frac{1}{2}$. (17) $9$ --- $k=\frac{1}{2}$, area $k^2$. (18) $\frac{1}{3}$ --- the three centroid triangles are equal. (19) $20$ --- $\frac{2}{5}$ of 50. (20) $\frac{4}{7}$ --- linear in height. (21) $\frac{1}{4}$ --- $k=\frac{1}{2}$. (22) $\frac{2}{3}$ --- areas are proportional to the segments. (23) $\frac{1}{3}$ --- $\frac{1}{2}\cdot\frac{2}{3}$. (24) $\frac{1}{4}$ --- similar with $k=\frac{1}{2}$. (25) $20$ --- one third. (26) $\frac{3}{5}$ --- the area ratio is the segment ratio. (27) $12$ --- shared height, ratio of bases. (28) $14$ --- median halves area. (29) $\frac{1}{9}$ --- $\frac{1}{3}\cdot\frac{1}{3}$. (30) $1:2:3$ --- shared apex height. (31) $\frac{4}{9}$ --- similar triangles ratio $(4/6)^2$.

**Mass Points and Cevians.** (1) Masses all 1; $D$ carries 2; $AG:GD = 2:1$. (2) $m_A=2, m_B=3, m_C=2$; $E$ carries 5; $CP:PE = 5:2$. (3) $m_B = m_C = 1$ forces... on $AC$, $AE:EC = 1:2$ gives $m_A:m_C = 2:1$, so $m_A = 2$; $D$ carries $m_B+m_C = 2$; $AP:PD = 2:2 = 1:1$. (4) $BD:DC = 3:1$ gives $m_B:m_C = 1:3$; $AE:EC=1:1$ gives $m_A = m_C = 3$; $E$ carries $m_A+m_C = 6$; $BP:PE = 6:1$. (5) $2\cdot3\cdot\frac{CE}{EA} = 1$, so $\frac{CE}{EA} = \frac{1}{6}$. (6) Mass points balance *cevians*, which pass through a vertex; a line joining two side-points has no vertex to hang a mass on. (7) $2$ --- medians: the centroid divides $2:1$. (8) $2:1$ --- the centroid. (9) $6:1$ --- mass points, verified in coordinates. (10) $\frac{9}{2}:1$ --- mass points, verified in coordinates. (11) $\frac{BD}{DC}\cdot\frac{CE}{EA}\cdot\frac{AF}{FB}=1$ --- the product is 1. (12) $\frac{1}{6}$ --- Ceva: $2\cdot3\cdot\frac{AF}{FB}=1$. (13) $2:3$ --- the angle-bisector theorem. (14) $4$ --- $BD:DC=8:12=2:3$, and $BD+DC=10$. (15) $6$ --- six. (16) $1\text{ and }1$ --- equal masses balance at the midpoint. (17) $1\text{ and }3$ --- mass is inversely proportional to distance. (18) $1$ --- $3\cdot BD=1\cdot DC$? --- inverse proportion. (19) $\frac{BD}{DC}\cdot\frac{CE}{EA}\cdot\frac{AF}{FB}=-1$ --- signed ratios give $-1$. (20) $2:1$ --- always. (21) $\frac{21}{4}$ --- $BD:DC=5:7$, sum 9. (22) $\frac{4}{3}$ --- Ceva. (23) $12$ --- one third. (24) $c:b$ --- the bisector theorem. (25) $1:1$ --- mass points, verified in coordinates. (26) $1$ --- $1\cdot1\cdot1$. (27) $9:1$ --- masses $A{=}1,C{=}3$ (from $AE{:}EC{=}3{:}1$), then $B{=}6$ (from $BD{:}DC{=}1{:}2$), so $D{=}9$ and $AP{:}PD=D{:}A=9{:}1$. (28) $6$ --- centroid divides $2:1$. (29) $6$ --- $[ABM]=9$, and $P$ at $2:1$ gives $\frac{2}{3}\cdot9$. (30) $8$ --- centroid splits into three equal areas. (31) $5:3$ --- mass points / coordinates give $AP:PD$.

**Circles — The Inscribed Angle Theorem.** (1) $\angle ACB = 90^\circ$, so $\angle ABC = 70^\circ$. (2) Opposite angles supplementary: the fourth is $180-100 = 80^\circ$. (3) $\frac{1}{2}(90+30) = 60^\circ$. (4) $\frac{1}{2}(140-60) = 40^\circ$. (5) Arc $50^\circ$; central angle $50^\circ$. (6) Tangent-chord angle is half the arc, so the arc is $80^\circ$. (7) $40$ --- half the arc. (8) $35$ --- half. (9) $90$ --- Thales. (10) $25$ --- equal --- the point of the theorem. (11) $100$ --- twice. (12) $60$ --- half of 120. (13) $120$ --- half of the other arc $240^\circ$ --- the trap. (14) $110$ --- supplementary. (15) $50^\circ,\ 60^\circ,\ 70^\circ$ --- each is half its arc. (16) $10$ --- equilateral triangle. (17) $6$ --- $\frac{c}{2\sin\theta}$. (18) $60$ --- half the \emph{sum} of the arcs. (19) $30$ --- half the \emph{difference}. (20) $40$ --- half the arc --- the tangent-chord angle. (21) $90$ --- Thales. (22) $90$ --- double. (23) $72$ --- $\frac{360}{5}$. (24) $36$ --- half of $72^\circ$. (25) $75^\circ\text{ and }105^\circ$ --- half of each arc; they sum to $180^\circ$. (26) $\text{the diameter}$ --- the converse of Thales. (27) $50$ --- half the arc. (28) $90$ --- Thales. (29) $35$ --- equal. (30) $40$ --- half the central angle. (31) $110$ --- remaining arc $220^\circ$, half is $110^\circ$.

**Cyclic Quadrilaterals.** (1) $\angle C = 110^\circ$, $\angle D = 85^\circ$. (2) $PA = PB+PC = 8$. (3) A rectangle's opposite angles are $90^\circ+90^\circ = 180^\circ$; a general parallelogram's are equal, not supplementary, so it is cyclic only when both are $90^\circ$ — i.e. only rectangles. (4) $\angle B = 90^\circ$ makes $AC$ a diameter: $AC = \sqrt{25+144} = 13$; by symmetry $BD = 13$ too. (5) Equal angles subtending $AB$ from the same side put $C$ and $D$ on the same arc of the circle through $A$, $B$, $C$; the converse argument in the foundations chapter applies. (6) Yes — four sides determine a cyclic quadrilateral up to congruence, which is exactly the three-degrees-of-freedom proposition. (7) $70$ --- supplementary. (8) $6 \sqrt{10}$ --- Brahmagupta, $s=9$. (9) $\text{Yes}$ --- opposite angles are $90^\circ$ each, summing to $180^\circ$. (10) $\text{Only rectangles}$ --- opposite angles are equal, so they must each be $90^\circ$. (11) $85$ --- $180-95$. (12) $AC\cdot BD=AB\cdot CD+BC\cdot AD$ --- the product of the diagonals. (13) $25$ --- a square. (14) $25$ --- $5\cdot5=3\cdot3+4\cdot4$. (15) $36$ --- Brahmagupta, $s=13$. (16) $\text{Yes}$ --- base angles make opposite angles supplementary. (17) $70$ --- equal to the remote interior angle. (18) $13$ --- it is a rectangle: Ptolemy gives $AC^2=25+144$. (19) $\sqrt{2}$ --- a square of side 2. (20) $36$ --- a square. (21) $180$ --- the defining property. (22) $2 \sqrt{6}$ --- Brahmagupta, $s=5$. (23) $\text{No}$ --- $5>1+1+1$: it fails the quadrilateral inequality. (24) $\frac{72}{5}$ --- $10\cdot12=6\cdot8+5\cdot AD$. (25) $144$ --- the angles are $36^\circ,72^\circ,108^\circ,144^\circ$; for a cyclic quadrilateral they must be arranged so opposite pairs sum to $180^\circ$, namely $36+144$ and $72+108$. (26) $2 \sqrt{6}$ --- the cyclic one maximises it --- Brahmagupta. (27) $110$ --- opposite angles sum to $180^\circ$. (28) $\frac{39}{7}$ --- $AC\cdot BD=AB\cdot CD+BC\cdot DA$. (29) $8$ --- diagonal is $10$. (30) $110$ --- angle $=$ half the sum of the two opposite arcs. (31) $1$ --- leg$^2=h^2+(\frac{10-6}{2})^2$.

**Power of a Point.** (1) $64 = 4\cdot PB$, $PB = 16$, $AB = 12$. (2) $30 = x(x+7)$, $x^2+7x-30 = 0$, $(x+10)(x-3)=0$, $x = 3$. (3) $\sqrt{289-64} = 15$. (4) $3\cdot12 = 4y$, $y = 9$. (5) A chord bisected by $P$ has $PA = PB = t$ with $t^2 = r^2 - d^2 = 100-36 = 64$, $t = 8$; length 16. (6) Power is $|PO|^2 - r^2$, negative exactly when $|PO| < r$. (7) $6$ --- $3\cdot8=4x$. (8) $5$ --- $36=4(4+x)$. (9) $12$ --- $\sqrt{169-25}$. (10) $9$ --- $3\cdot12=4x$. (11) $64$ --- $d^2-r^2$. (12) $-33$ --- negative: the point is inside. (13) $3$ --- $6\cdot4=8\cdot PD$. (14) $4$ --- $64=x\cdot16$. (15) $-25$ --- power $=144-169$; also $-(5)(5)$. (16) $12$ --- $\sqrt{225-81}$. (17) $10$ --- $30=3x$. (18) $10$ --- $t^2=5\cdot20$. (19) $0$ --- $d=r$. (20) $7$ --- tangent lengths from a point are equal. (21) $16$ --- half-chord $=\sqrt{100-36}$. (22) $25$ --- power $=289-64=225$, so $9x=225$. (23) $6$ --- $24=4\cdot PD$. (24) $12$ --- $25=169-r^2$. (25) $-25$ --- $0-25$. (26) $12$ --- $2\cdot18=3x$. (27) $4$ --- $3\cdot8=x\cdot6$. (28) $6$ --- $t^2=4\cdot9$. (29) $9$ --- $3\cdot12=4\cdot L$. (30) $12$ --- $\sqrt{13^2-5^2}$. (31) $5$ --- $\sqrt{4^2+3^2}$.

**Tangents, Radii, and Tangent Lengths.** (1) Centres $13$ apart; tangent $\sqrt{169-25} = 12$. (2) Hypotenuse 15, $K = 54$, $s = 18$, $r = 3$; check $\frac{9+12-15}{2} = 3$ \checkmark (3) $\sqrt{225-81} = 12$. (4) $s = 12$; tangent lengths $s-a$: $12-7=5$, $12-8=4$, $12-9=3$. (5) $|7-2| = 5$. (6) Tangent lengths from the right-angle vertex are both $r$ and equal $s-c$; so $r = s-c = \frac{a+b-c}{2}$. (7) $90$ --- always perpendicular. (8) $9$ --- equal tangent lengths. (9) $8$ --- $r_1+r_2$. (10) $5$ --- $|r_2-r_1|$. (11) $3$ --- $\sqrt{25-16}$. (12) $8$ --- $\sqrt{100-36}$. (13) $10$ --- $\sin30^\circ=\frac{r}{OP}$. (14) $2$ --- $r=\frac{a+b-c}{2}$. (15) $3$ --- externally tangent: 3. (16) $4$ --- separate: 4. (17) $1$ --- internally tangent: 1. (18) $(4,4)$ --- the distance to each axis equals the radius. (19) $15$ --- $9$-$12$-$15$. (20) $6$ --- $OAPB$ is a square. (21) $\sqrt{3}$ --- $r=\frac{a}{2\sqrt{3}}$. (22) $(3,5)\text{ and }(3,-5)$ --- directly above or below. (23) $24$ --- half-chord $=\sqrt{169-25}$. (24) $2$ --- $8-6$. (25) $14$ --- $8+6$ --- the configuration matters. (26) $2$ --- $r=\frac{K}{s}=\frac{30}{15}$. (27) $7$ --- equal tangents. (28) $5$ --- $8-3$. (29) $12$ --- $\sqrt{(4+9)^2-(9-4)^2}$. (30) $2$ --- $r=\frac{a+b-c}{2}$. (31) $6$ --- $r=d\sin45^\circ$.

**Coordinate Geometry and the Shoelace Formula.** (1) Termwise: $(0\cdot0-6\cdot0)+(6\cdot4-7\cdot0)+(7\cdot5-2\cdot4)+(2\cdot0-0\cdot5) = 0+24+27+0 = 51$, so the area is $\frac{51}{2} = 25.5$. (2) Vertices $(0,0)$, $(6,0)$, $(3,3)$; area $9$. (3) Fourth vertices $(5,6)$, $(-3,4)$, $(3,-4)$; area $2\cdot\frac{1}{2}|0(1-5)+4(5-0)+1(0-1)| = 19$. (4) Slopes $\frac{5-1}{4-2} = 2$ and $\frac{11-5}{7-4} = 2$ — collinear. (5) $\frac{1}{2}|-2(-1-6)+4(6-3)+1(3+1)| = \frac{1}{2}|14+12+4| = 15$. (6) $\frac{1}{2}|0(0-b)+a(b-0)+0(0-0)| = \frac{1}{2}|ab|$ \checkmark (7) $6$ --- shoelace, or $\frac{1}{2}bh$. (8) $\frac{21}{2}$ --- shoelace. (9) $20$ --- a rectangle. (10) $\frac{65}{2}$ --- shoelace. (11) $(6,4)$ --- average the coordinates. (12) $13$ --- $5$-$12$-$13$. (13) $\frac{39}{2}$ --- shoelace, in order. (14) $\text{Yes}$ --- the shoelace area is 0. (15) $\tfrac{1}{2}|ab|$ --- the standard right triangle. (16) $(3,3)$ --- average the three vertices. (17) $21$ --- shoelace generalises to any polygon. (18) $2$ --- $\frac{\Delta y}{\Delta x}$. (19) $24$ --- shoelace handles negatives fine. (20) $12$ --- the area does not depend on $x$ --- the shear invariance. (21) $\frac{1}{2}$ --- shoelace. (22) $5$ --- $3$-$4$-$5$. (23) $15$ --- a rectangle. (24) $(5,3)$ --- swap the coordinates. (25) $12$ --- base 6, height 4. (26) $\text{Yes}$ --- take the absolute value --- orientation only flips the sign. (27) $15$ --- shoelace. (28) $\frac{29}{2}$ --- shoelace. (29) $6$ --- base $3$, height $4$. (30) $24$ --- base $6$, height $8$. (31) $16$ --- shoelace.

**Lines and Circles in Coordinates.** (1) $\frac{|10-12-3|}{13} = \frac{5}{13}$. (2) $x^2+(2x-1)^2 = 20 \Rightarrow 5x^2-4x-19 = 0$, $x = \frac{4\pm\sqrt{16+380}}{10} = \frac{2\pm3\sqrt{11}}{5}$. (3) Midpoint $(5,5)$, slope $\frac{4}{3}$, perpendicular $-\frac{3}{4}$: $y = -\frac{3}{4}x + \frac{35}{4}$. (4) $(x+5)^2+(y-2)^2 = 16$; centre $(-5,2)$, radius 4. (5) Tangent when the distance from the origin equals $2\sqrt{2}$: $\frac{|c|}{\sqrt{2}} = 2\sqrt{2}$, so $c = \pm4$. (6) $\frac{|5-15|}{5} = 2$. (7) $(3,-4),\ r=5$ --- complete the square. (8) $(x-2)^2+(y+1)^2=9$ --- the standard form. (9) $5$ --- $\frac{|c|}{\sqrt{a^2+b^2}}$. (10) $(2,2)\text{ and }(-2,-2)$ --- substitute. (11) $(2,1)$ --- complete the square. (12) $3$ --- $4+1+4=9$. (13) $\frac{3}{2}$ --- the negative reciprocal of $-\frac{2}{3}$. (14) $\text{No}$ --- the distance 5 exceeds the radius 4. (15) $4 \sqrt{6}$ --- $2\sqrt{25-1}$. (16) $y=3x-1$ --- point-slope. (17) $(3,4)\text{ and }(3,-4)$ --- two points. (18) $3$ --- centres are 5 apart and $r_1+r_2=5$, so they are externally tangent. (19) $\frac{3 \sqrt{2}}{2}$ --- $\frac{|1+1-5|}{\sqrt{2}}$. (20) $3x+4y=25$ --- perpendicular to the radius. (21) $(x-3)^2+(y-4)^2=25$ --- a right angle at the origin, so the hypotenuse is a diameter. (22) $(2,4)$ --- solve the system. (23) $\text{outside}$ --- $9+16=25>20$. (24) $3$ --- $5-2$. (25) $2x+3y=13$ --- through the midpoint $(2,3)$, slope $-\frac{2}{3}$. (26) $9 \pi$ --- $\pi r^2$. (27) $\frac{24}{5}$ --- $\frac{|9+16-1|}{5}$. (28) $5$ --- center $(3,-4)$, $r=\sqrt{9+16}$. (29) $4 \sqrt{2}$ --- the line through center; chord is a diameter... check. (30) $6$ --- radical axis $x=4$; chord half-length $3$. (31) $6$ --- intercepts $(4,0),(0,3)$.

**Area Formulas and Heron.** (1) $s = 9$, $K = \sqrt{9\cdot4\cdot3\cdot2} = 6\sqrt{6}$. (2) $r = \frac{36}{18} = 2$. (3) Right ($49+576 = 625$), $K = \frac{1}{2}(7)(24) = 84$. (4) **Two answers**, and no trigonometry needed. Take the side 14 as base; the area forces the height $h = \frac{2\cdot84}{14} = 12$. The apex lies at distance 13 from one end of the base, so its horizontal offset from that end is $\sqrt{169-144} = 5$ — and the foot of the altitude may fall *inside* the base or *outside* it. Inside, the far segment is $14-5 = 9$; outside, it is $14+5 = 19$. So
$$c = \sqrt{81+144} = 15 \qquad\text{or}\qquad c = \sqrt{361+144} = \sqrt{505}\approx 22.47.$$
The first is the familiar 13-14-15. The second is a genuinely different triangle with the same two sides and the same area, and a student who stops at 15 has found half the answer. (5) $R = \frac{9\cdot10\cdot17}{4\cdot36} = \frac{85}{8}$. (6) $s = 6.5$, $K = \sqrt{6.5\cdot3.5\cdot2.5\cdot0.5} = \sqrt{28.4375}\approx5.33$; obtuse since $36 > 9+16$. (7) $84$ --- $s=21$: a classic integer-area triangle. (8) $24$ --- right. (9) $24$ --- $s=16$. (10) $25 \sqrt{3}$ --- $\frac{\sqrt{3}}{4}a^2$. (11) $4$ --- $r=\frac{K}{s}=\frac{84}{21}$. (12) $\frac{65}{8}$ --- $R=\frac{abc}{4K}$. (13) $12$ --- isosceles: altitude 4. (14) $12$ --- the \emph{same} area, a different triangle --- the trap. (15) $\text{No}$ --- $2+3<7$: Heron would give an imaginary area. (16) $12$ --- $\frac{1}{2}ab\sin C$. (17) $12$ --- $\sin150^\circ=\sin30^\circ$ --- same area. (18) $28$ --- $\frac{(b_1+b_2)h}{2}$. (19) $120$ --- $\frac{d_1d_2}{2}$. (20) $36$ --- $s=18$. (21) $2$ --- $\frac{36}{18}$. (22) $\frac{\sqrt{455}}{4}$ --- $s=\frac{13}{2}$; it is obtuse since $9+16<36$. (23) $12 \text{ or }2 \sqrt{61}$ --- $K=\frac{1}{2}\cdot5\cdot13\sin C=30$ forces $\sin C=\frac{12}{13}$, so $\cos C=\pm\frac{5}{13}$; the law of cosines gives the two lengths. (24) $24$ --- $ab\sin\theta$. (25) $54 \sqrt{3}$ --- six equilateral triangles. (26) $42$ --- $s=21$. (27) $84$ --- Heron, $s=21$. (28) $84$ --- Heron with $s=24$. (29) $6$ --- $\frac{\sqrt{3}}{4} s^2=9\sqrt{3}$. (30) $42$ --- Heron, $s=21$. (31) $24$ --- $A=rs$.

**Solids — Volume, Surface Area, Diagonals.** (1) $\sqrt{36+36+49} = 11$. (2) $\pi(36)h = 144\pi$, $h = 4$; lateral $2\pi(6)(4) = 48\pi$. (3) Height $\sqrt{169-25} = 12$; $V = \frac{1}{3}\pi(25)(12) = 100\pi$; lateral $\pi(5)(13) = 65\pi$. (4) Space diagonal $= 12 = s\sqrt{3}$, so $s = 4\sqrt{3}$, $V = 192\sqrt{3}$. (5) $V = \frac{1}{3}(36)(4) = 48$; slant height $\sqrt{16+9} = 5$. (6) Edges $x, 2x, 3x$: surface $= 2(2x^2+6x^2+3x^2) = 22x^2 = 88$, so $x = 2$ and the edges are $2, 4, 6$; $V = 48$. (7) $60$ --- $lwh$. (8) $94$ --- $2(lw+lh+wh)$. (9) $5 \sqrt{2}$ --- $\sqrt{9+16+25}$. (10) $216$ --- $a^3$. (11) $36 \pi$ --- $4\pi r^2$. (12) $36 \pi$ --- $\frac{4}{3}\pi r^3$ --- numerically equal to the surface area here, a coincidence at $r=3$. (13) $20 \pi$ --- $\pi r^2h$. (14) $12 \pi$ --- $\frac{1}{3}\pi r^2h$. (15) $15 \pi$ --- $\pi r\ell$ with $\ell=5$. (16) $120$ --- $\frac{1}{3}Bh$. (17) $4 \sqrt{3}$ --- $a\sqrt{3}$. (18) $64$ --- edge 4. (19) $2$ --- $\frac{4}{3}\pi r^3$. (20) $90 \pi$ --- radius 3. (21) $28 \pi$ --- $2\pi r^2+2\pi rh$. (22) $9$ --- $\frac{1}{3}\pi\cdot16\cdot h=48\pi$. (23) $18 \sqrt{2}$ --- $\frac{a^3}{6\sqrt{2}}$. (24) $\frac{15}{2}$ --- $16h=120$. (25) $216$ --- edge 6. (26) $3$ --- the cone is one third. (27) $27$ --- face area $9$, edge $3$. (28) $90 \pi$ --- $\pi r^2 h$. (29) $10$ --- $\sqrt{36+64}$. (30) $3$ --- $\frac{4}{3}\pi r^3=36\pi$. (31) $7$ --- $\sqrt{4+9+36}$.

**Similar Solids and Scaling.** (1) $k^3 = \frac{8}{27}$, $k = \frac{2}{3}$, areas $\frac{4}{9}$. (2) Small $\frac{1}{64}$; frustum $\frac{63}{64}$; ratio $63:1$. (3) $8000\cdot\frac{1}{8000} = 1$ cm³. (4) $k = \frac{3}{5}$, areas $\frac{9}{25}$. (5) Area $\times9$, volume $\times27$. (6) $k^2 = \frac{50}{200} = \frac{1}{4}$, $k = \frac{1}{2}$, so the larger's volume is $30\cdot8 = 240$. (7) $\frac{8}{125}$ --- $k^3$. (8) $\frac{27}{125}$ --- $k=\frac{3}{5}$, so $k^3$. (9) $\frac{1}{8000}$ --- $k^3$. (10) $\frac{1}{4}$ --- $k^2$. (11) $\frac{3}{4}$ --- the cube root. (12) $4$ --- $k^2$. (13) $27$ --- $k^3$. (14) $\frac{4}{9}$ --- $k=\frac{2}{3}$. (15) $\frac{1}{26}$ --- small $=\frac{1}{27}$ of the whole, so frustum $=\frac{26}{27}$. (16) $\frac{331}{10}$ --- $1.1^3=1.331$. (17) $500$ --- $k=\frac{5}{2}$, $k^3=\frac{125}{8}$. (18) $1$ --- paint scales with area: $\frac{1}{2500}$. (19) $\frac{1}{2}$ --- the cube root. (20) $\frac{1}{8}$ --- $k=\frac{1}{2}$. (21) $\frac{7}{8}$ --- $1-\frac{1}{8}$. (22) $\frac{8}{27}$ --- $k^3$. (23) $\frac{1}{4}$ --- $k^2$. (24) $\frac{64}{343}$ --- $k=\frac{4}{7}$. (25) $64$ --- weight tracks volume. (26) $\frac{8}{27}$ --- $k=\frac{2}{3}$. (27) $\frac{4}{9}$ --- $(2/3)^2$. (28) $250$ --- volume scales as $50^3$: $2\cdot125000$ mL. (29) $54$ --- $16\cdot(3/2)^3$. (30) $\frac{1}{8}$ --- $(1/2)^3$. (31) $\frac{4}{9}$ --- $(2/3)^2$.

**Angle Chasing and Polygons.** (1) $\frac{360}{n} = 18$, $n = 20$. (2) $n = 15$; interior $156^\circ$. (3) $\angle B = 65^\circ$. (4) Sum $540^\circ$; $18$ parts, each $30^\circ$; largest $180^\circ$ — degenerate, so no such convex pentagon exists. (A deliberate check that ratios must be tested against reality.) (5) $\angle B = \angle C = 80^\circ$; $\angle BAD = \angle ABD = 80^\circ$, so $\angle ADB = 20^\circ$ and $\angle ADC = 160^\circ$. (6) Interior $= 2\times$ exterior and they sum to $180^\circ$, so exterior $= 60^\circ$, $n = 6$. (7) $720$ --- $(n-2)180$. (8) $108$ --- $\frac{540}{5}$. (9) $45$ --- $\frac{360}{8}$. (10) $10$ --- $(n-2)180=1440$. (11) $150$ --- $180-30$. (12) $15$ --- $\frac{360}{24}$. (13) $360$ --- always, regardless of $n$. (14) $110$ --- the remote interior angles sum. (15) $15$ --- exterior $24^\circ$. (16) $35$ --- $\frac{n(n-3)}{2}$. (17) $110$ --- supplementary. (18) $70$ --- $\frac{180-40}{2}$. (19) $6$ --- $i=2e$ and $i+e=180$. (20) $3240$ --- $18\cdot180$. (21) $170$ --- $180-10$. (22) $15$ --- $12x=180$. (23) $\text{No}$ --- the exterior would be $25^\circ$, and $\frac{360}{25}$ is not an integer. (24) $20$ --- exterior $18^\circ$. (25) $144$ --- $10x=360$. (26) $140$ --- $\frac{1260}{9}$. (27) $150$ --- $\frac{(12-2)180}{12}$. (28) $10$ --- $(n-2)180=1440$. (29) $15$ --- $360/24$. (30) $80$ --- $\frac{4}{9}\cdot180$. (31) $132$ --- angles around a point.

**Transformations and the Reflection Trick.** (1) Reflect $A$ to $(2,-1)$; minimum $= \sqrt{16+16} = 4\sqrt{2}$; $P$ on line from $(2,-1)$ to $(6,3)$, slope 1, $y = x-3$, so $P = (3,0)$. (2) Maximum $= AB = \sqrt{16+4} = 2\sqrt{5}$, at $P$ on line $AB$ extended to the axis: slope $\frac{1}{2}$, $y = \frac{1}{2}x$, meets $y=0$ at $(0,0)$. (3) Reflect target to $(7,-4)$; slope $\frac{-4-2}{7-1} = -1$; $y = -x+3$; strikes $(3,0)$. (4) Reflect $A$ to $(0,-2)$; minimum $\sqrt{16+64} = 4\sqrt{5}$; $P = (1,0)$. (5) If they're on opposite sides, the segment $AB$ already crosses $\ell$ and the minimum is just $AB$ — reflecting would solve a different problem. (6) The Fermat point; the three angles at $P$ are each $120^\circ$. (7) $10$ --- reflect $B$ to $(7,-5)$; the answer is $|AB'|$. (8) $\frac{13}{4}$ --- the segment $AB'$ crosses $y=0$ at $x=\frac{1\cdot5+7\cdot3}{3+5}$. (9) $(4,-7)$ --- negate $y$. (10) $(-4,7)$ --- negate $x$. (11) $(7,4)$ --- swap. (12) $(-4,-7)$ --- negate both --- a $180^\circ$ rotation. (13) $(2,1)$ --- $y\mapsto 2\cdot3-y$. (14) $(-4,5)$ --- $x\mapsto 2(-1)-x$. (15) $6 \sqrt{2}$ --- reflect the target: the path length is $|A B'|$ with $B'=(6,-4)$. (16) $(0,3)$ --- $(x,y)\mapsto(-y,x)$. (17) $(-2,1)$ --- $(x,y)\mapsto(-y,x)$. (18) $(-1,-2)$ --- negate both. (19) $(2,5)$ --- add componentwise. (20) $\text{a }90^\circ\text{ clockwise rotation}$ --- two reflections in lines meeting at $45^\circ$ compose to a rotation by $90^\circ$; composing in this order sends $(1,0)\mapsto(0,-1)$, so it turns clockwise. (21) $6$ --- $n$ for a regular $n$-gon. (22) $2$ --- not four --- the diagonals are not axes of symmetry. (23) $4$ --- $\frac{360}{90}$. (24) $y=-2x-1$ --- negate $y$ throughout. (25) $(-b,-a)$ --- swap and negate. (26) $\text{a }180^\circ\text{ rotation}$ --- the composition negates both coordinates. (27) $(4,3)$ --- swap coordinates. (28) $(-5,-2)$ --- negate both. (29) $8 \sqrt{2}$ --- reflect $(8,5)\mapsto(8,-5)$; straight-line distance from $(0,3)$. (30) $\sqrt{41}$ --- reflect: $(1,-1)\to(5,4)$. (31) $(3,4)$ --- vector $(3,4)$.

**Inscribed and Circumscribed Circles.** (1) $s = 15$, $K = 30$, so $r = \frac{K}{s} = 2$; the triangle is right, so $R = \frac{13}{2}$ — the hypotenuse is a diameter. (2) $K = \frac{\sqrt{3}}{4}\cdot100 = 25\sqrt{3}$ and $s = 15$, so $r = \frac{25\sqrt{3}}{15} = \frac{5\sqrt{3}}{3}$; and $R = \frac{abc}{4K} = \frac{1000}{100\sqrt{3}} = \frac{10\sqrt{3}}{3}$. Note $R = 2r$ — equality in Euler's inequality, as part (6) predicts. (3) $s = 18$, so $K = \sqrt{18\cdot9\cdot8\cdot1} = \sqrt{1296} = 36$ and $r = \frac{36}{18} = 2$. (4) A right triangle's hypotenuse is a diameter, so the hypotenuse is $2R = 10$, and $6$-$8$-$10$ is right since $36+64=100$; the third side is $10$. (5) At the midpoint of the hypotenuse — that is Thales read backwards. For an acute triangle it is strictly inside; for an obtuse triangle it falls outside. (6) On $3$-$4$-$5$: $K=6$, $s=6$, so $r=1$ and $R=\frac{60}{24}=\frac{5}{2}$, giving $R = 2.5 \ge 2 = 2r$. On the equilateral triangle $R = 2r$ exactly, so the bound is sharp and equality characterises the equilateral case. (7) $2$ --- $r=\frac{K}{s}$. (8) $1$ --- $r=\frac{a+b-c}{2}=\frac{3+4-5}{2}$. (9) $5$ --- half the hypotenuse. (10) $\frac{35 \sqrt{6}}{24}$ --- $R=\frac{abc}{4K}$ with $K=6\sqrt{6}$. (11) $\frac{2 \sqrt{6}}{3}$ --- $r=\frac{K}{s}$ with $s=9$. (12) $\sqrt{3}$ --- $\frac{a}{2\sqrt{3}}$. (13) $2 \sqrt{3}$ --- $\frac{a}{\sqrt{3}}$ --- exactly twice the inradius. (14) $2$ --- always $2:1$. (15) $4$ --- half the side. (16) $4 \sqrt{2}$ --- half the diagonal. (17) $2$ --- $\frac{(4\sqrt{2})^2}{4^2}$. (18) $3 \sqrt{3}$ --- the apothem. (19) $6$ --- equal to the side. (20) $3$ --- right: $\frac{9+12-15}{2}$. (21) $\frac{15}{2}$ --- half the hypotenuse. (22) $24$ --- $K=rs=2\cdot12$. (23) $0$ --- they coincide --- the trap. (24) $\sqrt{5}$ --- $\sqrt{5\cdot1}$. (25) $\text{No}$ --- Euler's inequality forces $R\ge2r$. (26) $30$ --- $r=\frac{a+b-c}{2}$ gives $a+b=17$. (27) $2$ --- $\frac{a+b-c}{2}=\frac{5+12-13}{2}$. (28) $7$ --- $s-a=15-8$. (29) $2$ --- $\frac{6+8-10}{2}$. (30) $5$ --- half the hypotenuse. (31) $\sqrt{3}$ --- $\frac{s}{2\sqrt{3}}$. (32) $3$ --- $A=rs$. (33) $\frac{65}{8}$ --- $\frac{abc}{4A}=\frac{2730}{336}$.

**Regular Polygons and Decomposition.** (1) $\frac{3\sqrt{3}}{2}(25) = \frac{75\sqrt{3}}{2}$. (2) $s = 10$; hexagon $150\sqrt{3}$; circle $100\pi$; difference $100\pi - 150\sqrt{3} \approx 54.4$. (3) Twelve triangles, each $\frac{1}{2}(1)(1)\sin30^\circ = \frac{1}{4}$; total $3$. (4) Square $36$ plus four semicircles of radius 3, total $4\cdot\frac{1}{2}\pi(9) = 18\pi$; figure $36+18\pi$. (5) $r = \frac{K}{s} = \frac{9\sqrt{3}}{9} = \sqrt{3}$; circle $3\pi$; difference $9\sqrt{3} - 3\pi\approx 6.16$. (6) Apothem $= \sqrt{3}$; hexagon $6\sqrt{3}$; circle $3\pi$; difference $6\sqrt{3} - 3\pi\approx 0.97$. (7) $54 \sqrt{3}$ --- six equilateral triangles of side 6, each $9\sqrt{3}$. (8) $24 \sqrt{3}$ --- six equilateral triangles of side 4. (9) $3 \sqrt{3}$ --- the altitude of one equilateral triangle. (10) $54 \sqrt{3}$ --- $\frac{1}{2}\cdot3\sqrt{3}\cdot36$. (11) $54 \sqrt{3}$ --- the side equals the radius. (12) $\frac{3 \sqrt{3}}{2 \pi}$ --- $\frac{54\sqrt{3}}{36\pi}$. (13) $32 + 32 \sqrt{2}$ --- cut off four corner triangles from a square, or use $\frac{1}{2}ap$. (14) $2 \sqrt{2}$ --- the leg $x$ satisfies $x\sqrt{2}=4$. (15) $3$ --- twelve isosceles triangles, each $\frac{1}{2}\sin30^\circ$. (16) $\tfrac{1}{2}nR^2\sin\tfrac{2\pi}{n}$ --- $n$ isosceles triangles. (17) $8$ --- $\frac{3\sqrt{3}}{2}a^2=96\sqrt{3}$. (18) $9 \sqrt{3}$ --- $\frac{\sqrt{3}}{4}a^2$. (19) $6$ --- six equilateral triangles. (20) $9$ --- $\frac{6\cdot3}{2}$. (21) $3 \sqrt{3}$ --- the triangle's side is $2\sqrt{3}$. (22) $\frac{1}{2}$ --- the triangle takes exactly half. (23) $120$ --- $\frac{720}{6}$. (24) $\frac{3}{2}$ --- hexagon side 6, triangle side 12. (25) $\frac{20}{\sqrt{5 - 2 \sqrt{5}}}$ --- $\frac{5s^2}{4\tan36^\circ}$. (26) $\frac{3}{4}$ --- the ratio of the apothem to the radius is $\frac{\sqrt{3}}{2}$, so areas go as $\frac{3}{4}$. (27) $2 \sqrt{6}$ --- $\frac{3\sqrt{3}}{2}a^2=36\sqrt{3}$. (28) $3$ --- three rhombi tile a hexagon. (29) $30$ --- side $=$ radius. (30) $24 \sqrt{3}$ --- $6\cdot\frac{\sqrt{3}}{4}\cdot16$. (31) $54 \sqrt{3}$ --- $\frac{3\sqrt{3}}{2} R^2$. (32) $2 + 2 \sqrt{2}$ --- $2(1+\sqrt{2})s^2$. (33) $\sqrt{2}$ --- $\frac{3\sqrt{3}}{2}s^2=6\sqrt{3}$. (34) $12$ --- $\frac{n}{2}R^2\sin\frac{2\pi}{n}=6\cdot4\sin30^\circ$.