# Counting and Probability

Twenty-two archetypes, and a foundation beneath them.

Counting is the chapter where students most often *get the right answer for the wrong reason*, and where they most often cannot tell whether their answer is right at all. A number theory error announces itself — you can test $n=5$. A counting error is silent. You produce 240, the answer is 120, and nothing in your work looks wrong.

The cure is structural. Every legitimate counting argument is one of exactly four moves:

$$\textbf{add} \quad\big|\quad \textbf{multiply} \quad\big|\quad \textbf{divide} \quad\big|\quad \textbf{biject}$$

Add when the cases are disjoint. Multiply when the choices are independent. Divide when you have counted each object the same number of times. Biject when the thing you want is hard but is secretly the same as something easy. Everything in this chapter — every formula, every trick — is one of these four, and the great majority of student errors come from using one when the situation calls for another.

So this chapter opens by proving those four principles rather than assuming them. It is a short chapter, and it is the difference between a student who *has* formulas and a student who can *derive* the one they forgot.

One more remark before we start. Combinatorics is the chapter where **the same problem can be legitimately counted two ways**, and where doing so is the best available error check. If you count a set by multiplying and get 240, then count it by casework and get 120, you have learned something no amount of re-reading would have told you. Use this. It is the only self-check in the chapter that actually works.

---

## Foundations

### What a count is

\begin{definition}
For a finite set $S$, write $|S|$ for the number of elements of $S$. A \emph{bijection} $f: A \to B$ is a map that is injective (no two inputs share an output) and surjective (every output is hit).
\end{definition}

\begin{theorem}[The Bijection Principle]
If there is a bijection $f : A\to B$ between finite sets, then $|A| = |B|$.
\end{theorem}

\begin{proof}
This is essentially the definition of cardinality: $|A| = n$ means precisely that there is a bijection $\{1,\dots,n\}\to A$. If $g:\{1,\dots,n\}\to A$ is a bijection and $f: A \to B$ is a bijection, then $f\circ g : \{1,\dots,n\}\to B$ is a bijection (composites of bijections are bijections), so $|B| = n$.
\end{proof}

Trivial to state, and it is the most powerful idea in the chapter. **You do not have to count the set you were given.** You may count any set you can put in bijection with it. Half of the archetypes below are, at bottom, a specific bijection worth remembering.

### Induction, stated once

Nearly every proof in this book that ends "and so on" is really an induction, and the principle deserves to be stated before it is used rather than after.

\begin{definition}[Principle of Mathematical Induction]
Let $P(n)$ be a statement about positive integers. If

\begin{itemize}
\item $P(1)$ is true (the \emph{base case}), and
\item for every $k \ge 1$, $P(k)$ implies $P(k+1)$ (the \emph{inductive step}),
\end{itemize}

then $P(n)$ is true for every positive integer $n$.
\end{definition}

\begin{definition}[Strong induction]
Same base case, but the step may assume $P(1), P(2), \dots, P(k)$ all at once in proving $P(k+1)$. This is what the Number Theory chapter uses to factor an integer into primes, where the factors are smaller but not necessarily one smaller.
\end{definition}

Induction is not a trick and it is not a separate axiom bolted on: **it is the same assumption as the Well-Ordering Principle**, which the Number Theory chapter takes as its starting point. Each implies the other, and it costs three lines to see it.

\begin{proposition}[Induction and Well-Ordering are the same assumption]
Well-Ordering — every non-empty set of non-negative integers has a least element — implies induction, and conversely.
\end{proposition}

\begin{proof}
\emph{Well-Ordering $\Rightarrow$ induction.} Suppose $P(1)$ holds and $P(k)\Rightarrow P(k+1)$ for all $k$, but that $P$ fails somewhere. Let
$$S = \{n \ge 1 : P(n) \text{ is false}\},$$
a non-empty set of positive integers, so by Well-Ordering it has a least element $m$. Now $m \ne 1$, since $P(1)$ holds. So $m-1 \ge 1$, and by minimality $P(m-1)$ is true. But the inductive step then forces $P(m)$ true — contradicting $m \in S$. So $S$ is empty.

\emph{Induction $\Rightarrow$ Well-Ordering.} Let $S$ be a set of non-negative integers with no least element; we show $S$ is empty. Let $P(n)$ be the statement "no element of $S$ is less than $n$". $P(0)$ holds trivially. If $P(k)$ holds and $k \in S$, then $k$ would be least in $S$ — excluded — so $k \notin S$, and hence no element of $S$ is below $k+1$, which is $P(k+1)$. By induction $P(n)$ holds for all $n$, so $S$ contains no element below any $n$, i.e. $S = \varnothing$.
\end{proof}

**Why this matters for a contest.** It does not, directly — no AMC problem asks you to prove something by induction. It matters because this book claims to prove what it uses, and induction is the single most-used tool in it: the addition principle below, the binomial theorem, the division algorithm, the bound on a polynomial's roots, telescoping, and AM--GM all run on it. Stating it once here is the price of that claim.

The other reason is that induction and Well-Ordering are the same idea seen from two ends — *"it is true for all $n$"* and *"there is no smallest counterexample"* — and the second phrasing is exactly infinite descent, which the Number Theory chapter uses to kill $x^2+y^2=3z^2$ and which reappears as Vieta jumping in that chapter's olympiad section. **One assumption, three disguises.**

### The four moves

\begin{theorem}[Addition Principle]
If $A_1,\dots,A_k$ are pairwise disjoint finite sets, then
$$\left|A_1\cup\cdots\cup A_k\right| = |A_1|+\cdots+|A_k|.$$
\end{theorem}

\begin{proof}
Induct on $k$. For $k=2$: list the elements of $A_1$ as $a_1,\dots,a_m$ and those of $A_2$ as $b_1,\dots,b_n$. Because $A_1\cap A_2 = \varnothing$, the list $a_1,\dots,a_m,b_1,\dots,b_n$ has no repeats and contains every element of $A_1\cup A_2$ exactly once, so it exhibits a bijection with $\{1,\dots,m+n\}$. The inductive step applies this to $\left(A_1\cup\cdots\cup A_{k-1}\right)$ and $A_k$, which are disjoint.
\end{proof}

**Disjointness is a hypothesis, not a formality.** Every "I double-counted" error in this chapter is the addition principle applied to sets that overlap. When you split into cases, *say out loud* why no object lies in two cases. If you cannot, you are not doing casework; you are doing inclusion–exclusion and don't know it yet.

\begin{theorem}[Multiplication Principle]
For finite sets $A,B$, $\;|A\times B| = |A|\cdot|B|$.

More usefully, in sequential form: if a procedure consists of $k$ successive choices, where choice $i$ has $n_i$ options \emph{available regardless of how the earlier choices went}, then the number of outcomes is $n_1n_2\cdots n_k$.
\end{theorem}

\begin{proof}
For the product form: $A\times B = \bigcup_{a\in A}\left(\{a\}\times B\right)$, a union of $|A|$ pairwise disjoint sets each of size $|B|$. By the addition principle the total is $|A|$ copies of $|B|$, i.e. $|A|\cdot|B|$.

The sequential form follows by induction on $k$, once we note the hypothesis: the set of outcomes is in bijection with the product of the option-sets \emph{precisely because} the number of options at step $i$ does not depend on the earlier choices.
\end{proof}

That italicized hypothesis is the whole ballgame. The count is $n_1n_2\cdots n_k$ when the *number* of options is constant across earlier choices — the options themselves may change, only the count must not. In arranging 3 of 5 books, the second slot has 4 options *whichever* book went first; the identity of those 4 differs, the count does not. The principle applies.

When the count genuinely varies, multiplication is illegal and you must split into cases first (casework). Recognizing that moment is a real skill, and the source of a large fraction of wrong answers.

\begin{theorem}[Division Principle]
Suppose $f: A\to B$ is surjective and every element of $B$ has exactly $k$ preimages. Then
$$|B| = \frac{|A|}{k}.$$
\end{theorem}

\begin{proof}
The sets $f^{-1}(b)$ for $b \in B$ are pairwise disjoint (a point maps to one place) and cover $A$ (as $f$ is defined on all of $A$). By the addition principle,
$$|A| = \sum_{b\in B}\left|f^{-1}(b)\right| = \sum_{b\in B} k = k|B|. \qedhere$$
\end{proof}

Read the hypothesis carefully: **exactly $k$, the same $k$ for every $b$.** When the fibres have different sizes, dividing is simply wrong, and the correct tool is Burnside — which is precisely the repair.

\begin{theorem}[Complementary Counting]
For $A\subseteq U$ finite, $|A| = |U| - |U\setminus A|$.
\end{theorem}

\begin{proof}
$A$ and $U\setminus A$ are disjoint with union $U$; apply the addition principle.
\end{proof}

### Two families of counts

\begin{theorem}[Permutations]
The number of ways to arrange $k$ objects chosen from $n$ distinct objects in order is
$$P(n,k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}.$$
In particular the number of orderings of all $n$ is $n!$.
\end{theorem}

\begin{proof}
Fill the slots left to right. The first has $n$ options; whatever was chosen, the second has $n-1$ remaining options; and so on, the $i$-th having $n-i+1$. The count at each step is independent of the earlier choices, so the multiplication principle applies.
\end{proof}

\begin{theorem}[Combinations]
The number of $k$-element subsets of an $n$-element set is
$$\binom{n}{k} = \frac{n!}{k!(n-k)!}.$$
\end{theorem}

\begin{proof}
Count ordered selections of $k$ distinct objects two ways. On one hand there are $P(n,k) = \frac{n!}{(n-k)!}$ of them.

On the other, build one by first choosing the underlying $k$-element subset — say there are $X$ ways — and then ordering it, which by the permutation theorem can be done in $k!$ ways, independently of which subset was chosen. So the count is $X\cdot k!$.

Equating, $X \cdot k! = \frac{n!}{(n-k)!}$, so $X = \frac{n!}{k!(n-k)!}$.
\end{proof}

That is a **double count**: one set, two computations, equate. It is the most reliable proof technique in combinatorics and it will reappear in combinations, Pascal's identity, the binomial theorem, Burnside, and Legendre's formula. When a student asks "how would I ever think of that?", the answer is: count something twice.

\begin{corollary}[Symmetry]
$\binom{n}{k} = \binom{n}{n-k}$.
\end{corollary}

\begin{proof}
The map $S \mapsto S^c$ (complement within the $n$-set) is a bijection from $k$-subsets to $(n-k)$-subsets: it is its own inverse, hence bijective. Apply the bijection principle.
\end{proof}

Note we did *not* prove this by manipulating factorials. The bijective proof explains *why* it is true; the algebraic one only verifies that it is. Prefer the former when teaching, and the latter when in a hurry.

---

## The Multiplication Principle and Constrained Slots

\begin{trigger}
"How many ways to arrange/choose/form," with independent successive decisions. License plates, passwords, seating, outfits. A constraint on one specific slot ("must start with a vowel," "cannot be 0").
\end{trigger}

### Theory

The theorem is the multiplication principle from the foundations chapter. The archetype is the **procedure** for applying it under constraints:

> **Fill the most constrained slot first.**

Reason: the multiplication principle requires the option *count* at each step to be independent of earlier choices. Handling a restricted slot last usually breaks that; handling it first usually preserves it.

\begin{proposition}[Arrangements with a forbidden leading value]
The number of $k$-digit strings from an alphabet of size $n$ whose first character is not a designated one is $(n-1)n^{k-1}$ if repetition is allowed, and $(n-1)(n-1)(n-2)\cdots(n-k+1)$ if it is not.
\end{proposition}

\begin{proof}
Repetition allowed: the first slot has $n-1$ options, each later slot has $n$, all independent.

No repetition: the first slot has $n-1$ options (everything but the forbidden character). The second slot must avoid only the character already used, so it has $n-1$ options — \emph{whichever} character was placed first, hence the count is constant and multiplication is legal. The third has $n-2$, and so on.
\end{proof}

The second formula is the one students get wrong, because $(n-1)$ appears twice for different reasons. Its recurrence is worth spelling out: the leading slot loses the forbidden character; the next slot gets the forbidden character back but loses the one just used. Net: $n-1$ both times.

### Worked examples

\begin{example}
\emph{How many 3-letter strings from A–Z have no repeated letter?}
$$26\cdot 25\cdot 24 = 15600.$$
\end{example}

\begin{example}
\emph{How many 4-digit numbers have all distinct digits?}

The leading digit cannot be 0, so it has 9 options. The second slot may now use 0 but not the digit already used: 9 options — regardless of what the first digit was. Then 8, then 7:
$$9\cdot 9\cdot 8\cdot 7 = 4536.$$

Note the two 9's. The trap is writing $9\cdot 10\cdot 9\cdot 8$ (forgetting the second slot lost a digit) or $9\cdot 8\cdot 7\cdot 6$ (forgetting it regained the 0).
\end{example}

\begin{example}
\emph{A license plate is 3 letters followed by 3 digits, with no repeated letter and no repeated digit. How many are there?}

Letters and digits are independent alphabets, so multiply the two counts:
$$(26\cdot25\cdot24)\cdot(10\cdot9\cdot8) = 15600\cdot 720 = 11232000.$$
\end{example}

\begin{example}
\emph{How many 4-digit numbers with distinct digits are even?}

Now two slots are constrained — the leading digit ($\ne 0$) and the units digit (even) — and they interact. Multiplication is illegal; split into cases on the units digit (casework).

\emph{Case units $=0$:} remaining three slots from the 9 non-zero digits... more carefully, the leading digit has 9 options (1–9), then the two middle slots have 8 and 7: $9\cdot 8\cdot 7 = 504$.

\emph{Case units $\in\{2,4,6,8\}$:} 4 options for the units digit. The leading digit must avoid 0 and the units digit: 8 options. The middle two: 8 and 7. Total $4\cdot 8\cdot 8\cdot 7 = 1792$.

$$504+1792 = 2296.$$

The moment two constraints touch the same digits, "fill the constrained slot first" is not enough — you must case-split on it. That is exactly the boundary between the multiplication principle and casework.
\end{example}

### Isomorphs

1. How many 5-letter strings from A–Z have no repeated letters?
2. How many 3-digit numbers have all distinct digits?
3. How many 4-digit numbers with distinct digits are odd?
4. A password is 2 letters then 4 digits, repetition allowed. How many?
5. How many 5-digit numbers have distinct digits and begin with an even digit? (Careful: 0 is even.)
6. How many 5-digit numbers have distinct digits and are divisible by 4?
7. How many 4-digit numbers have distinct digits and are divisible by 25?
8. In how many ways can 4 non-attacking rooks be placed on a $6\times6$ board?
9. A $2\times4$ grid is coloured with 3 colours so that no two cells sharing an edge get the same colour. How many colourings are there?
10. How many 4-digit numbers $\overline{abcd}$ satisfy $a<b>c<d$?
11. How many injections $f:\{1,2,3,4\}\to\{1,\dots,8\}$ satisfy $f(i)\ne 2i$ for every $i$?
12. How many 4-digit numbers have distinct digits with no two adjacent digits differing by 1?
13. How many 5-digit palindromes are divisible by 11?
14. Six people sit in a row. In how many arrangements are $A$ and $B$ not adjacent \emph{and} $C$ and $D$ not adjacent?
15. How many permutations of $1,\dots,6$ have no two consecutive integers adjacent?
16. How many 6-digit numbers have distinct digits and are divisible by 3?
17. How many 5-digit numbers $\overline{abcde}$ have distinct digits with $a>b>c$ and $c<d<e$?
18. In how many ways can the 6 vertices of a regular hexagon be coloured with 4 colours so that adjacent vertices get different colours?
19. How many 4-digit numbers have distinct digits summing to exactly 20?
20. How many permutations of $1,\dots,5$ leave no element in its own position?
21. How many 5-digit numbers have distinct digits, an odd first digit and an even last digit?
22. How many binary strings of length 8 contain no three consecutive equal digits?
23. How many distinguishable arrangements of the letters $AABBCC$ have no two identical letters adjacent?
24. How many 3-digit numbers with distinct digits are divisible by 7?
25. Nine cards numbered $1$ through $9$ are dealt into a $3\times3$ grid. In how many ways can this be done so that every row reads left-to-right in increasing order?
26. How many $4$-digit numbers have all distinct digits and are even?
27. How many ways to seat $5$ people in a row if two specific people refuse to sit at either end?
28. How many $3$-letter strings from $\{A,B,C,D,E\}$ have no two adjacent letters equal?
29. A license plate is $2$ letters then $3$ digits, letters distinct, digits distinct. How many?
30. How many ways to place $3$ distinct books on a shelf of $7$ slots (rest empty)?

**Confusable with.** *Combinations and Selection*. Multiplication counts *ordered* outcomes. The instant order stops mattering, you have overcounted by $k!$ and you are in combinations.

---

## Complementary Counting

\begin{trigger}
"At least one," "at least two," "not all," "no two are." Any problem where the forbidden set is small and the allowed set is a mess.
\end{trigger}

### Theory

\begin{theorem}
$|A| = |U| - |A^c|$, where $A^c = U\setminus A$.
\end{theorem}

\begin{proof}
Proved in the foundations chapter from the addition principle.
\end{proof}

The archetype is the recognition rule, not the theorem:

> **"At least one" is the complement of "none".** And "none" is usually a clean multiplication.

The reason this works so often: "at least one" spreads over many overlapping cases (exactly one, exactly two, …) which are painful and easy to double-count; "none" is a single constraint applied uniformly to every slot, which is the multiplication principle.

\begin{proposition}[The canonical instance]
Among $n$ independent trials each succeeding with probability $p$,
$$\mathbb{P}(\text{at least one success}) = 1 - (1-p)^n.$$
\end{proposition}

\begin{proof}
The complement of "at least one success" is "zero successes", which requires every trial to fail. By independence the probability is $(1-p)^n$.
\end{proof}

### Worked examples

\begin{example}
\emph{How many 4-digit strings over $\{0,\dots,9\}$ contain at least one 7?}

Total: $10^4 = 10000$. No 7: $9^4 = 6561$.
$$10000 - 6561 = 3439.$$

Try it directly and you will be doing inclusion–exclusion over which positions hold 7s. It works, but it is four times the labour.
\end{example}

\begin{example}
\emph{Roll 3 dice. Probability of at least one 6?}
$$1 - \left(\frac{5}{6}\right)^3 = 1 - \frac{125}{216} = \frac{91}{216}.$$
\end{example}

\begin{example}
\emph{How many ways can 5 people sit in a row so that at least two of Alice, Bob are adjacent — i.e. Alice and Bob are adjacent?}

Total arrangements: $5! = 120$. The complement is "Alice and Bob are not adjacent". Easier to count the event directly here via blocks (the block method): glue them, giving $4!\cdot 2 = 48$.

So the complement, non-adjacent, is $120-48 = 72$. In this instance the \emph{event} is easier than the complement — complementary counting is a tool, not a reflex. Check which side is cleaner before committing.
\end{example}

\begin{example}
\emph{A fair coin is flipped 10 times. Probability of at least 2 heads?}

Complement is "0 or 1 heads":
$$\mathbb{P} = 1 - \frac{\binom{10}{0}+\binom{10}{1}}{2^{10}} = 1 - \frac{11}{1024} = \frac{1013}{1024}.$$

"At least two" has a complement with exactly two cases. "At least two" done directly has nine. That ratio is the whole reason the archetype exists.
\end{example}

### Isomorphs

1. How many 5-digit strings over $\{0,\dots,9\}$ contain at least one 0?
2. Roll 4 dice. Probability of at least one 1?
3. Flip a fair coin 8 times. Probability of at least 2 tails?
4. How many 3-element subsets of $\{1,\dots,10\}$ contain at least one even number?
5. Six people sit in a row. Probability that at least two of three specified people are adjacent. (Harder — use inclusion–exclusion or count the complement carefully.)
6. How many permutations of $1,\dots,8$ have at least one fixed point?
7. How many subsets of $\{1,\dots,12\}$ contain at least one pair summing to 13?
8. Five dice are rolled. In how many outcomes do at least two show the same value?
9. How many functions $f:\{1,\dots,5\}\to\{1,\dots,5\}$ are not injective?
10. How many 4-digit numbers have at least two equal digits?
11. A 5-card hand is dealt from a standard deck. How many contain at least one ace?
12. A row of 6 cells is coloured with 3 colours. In how many colourings do at least two adjacent cells match?
13. How many 4-element subsets of $\{1,\dots,10\}$ contain at least one multiple of 3?
14. How many permutations of $1,\dots,6$ have at least two consecutive integers adjacent?
15. How many binary strings of length 8 contain the block $111$?
16. A fair coin is flipped 10 times. In how many outcomes do at least two heads appear?
17. How many 3-element subsets of $\{1,\dots,15\}$ contain at least two consecutive integers?
18. Four balls are placed independently into 4 boxes. In how many ways is at least one box empty?
19. How many 3-element subsets of $\{1,\dots,10\}$ have an even sum?
20. Three dice are rolled. In how many outcomes is the maximum at least 5?
21. How many 5-element subsets of $\{1,\dots,20\}$ contain at least one even number?
22. How many distinguishable arrangements of $AABBC$ have at least two identical letters adjacent?
23. How many functions $\{1,2,3,4\}\to\{1,2,3\}$ miss at least one value?
24. Three dice are rolled. In how many outcomes does at least one 6 appear?
25. How many 4-element subsets of $\{1,\dots,9\}$ contain 1 or 9 (or both)?
26. How many $4$-digit numbers have at least one digit equal to $7$?
27. In how many ways can $8$ people be seated in a row so that a specific pair is NOT adjacent?
28. How many subsets of $\{1,\dots,10\}$ contain at least one odd number?
29. How many $5$-card hands (from $52$) contain at least one ace?
30. How many ways to roll $3$ dice so that not all three show the same value?

**Confusable with.** *Inclusion–Exclusion*. If the complement is a *single* clean condition, it's *Complementary Counting*. If the complement splits into overlapping conditions ("not divisible by 2 or 3"), you need inclusion–exclusion.

---

## Casework on a Pivot Variable

\begin{trigger}
A constraint that behaves differently in different regimes. "The number is divisible by 3 or contains a 7." Small parameters with awkward interactions. Anything where you catch yourself saying "well, it depends."
\end{trigger}

### Theory

Casework is the addition principle plus judgement. The theorem is free; the skill is choosing the pivot.

\begin{theorem}[Casework]
If $S = S_1\sqcup S_2\sqcup\cdots\sqcup S_k$ (a partition — pairwise disjoint, union everything), then $|S| = \sum|S_i|$.
\end{theorem}

\begin{proof}
The addition principle.
\end{proof}

**Two obligations, both non-negotiable:**

1. **Exhaustive** — every object lands in some case. Miss one and you undercount.
2. **Disjoint** — no object lands in two. Overlap and you overcount.

State both explicitly when you set up the cases. A student who writes "Case 1: units digit 0. Case 2: units digit even." has violated disjointness and will not notice.

**Choosing the pivot.** Pivot on the variable that, once fixed, makes everything else a clean multiplication. Good pivots are usually: the most constrained slot, a parity, a smallest/largest element, or the value of an awkward interaction. If your cases are still messy, you pivoted on the wrong thing — back up and pivot elsewhere rather than pushing through.

### Worked examples

\begin{example}
\emph{How many 3-digit numbers have digits summing to 5?}

Pivot on the leading digit $a \in \{1,\dots,5\}$; then $b+c = 5-a$ with $b,c \in\{0,\dots,9\}$, which has $6-a$ solutions (namely $b = 0,\dots,5-a$).

$$a=1:5,\quad a=2:4,\quad a=3:3,\quad a=4:2,\quad a=5:1$$
$$5+4+3+2+1 = 15.$$

Cross-check by stars and bars: solutions to $a+b+c=5$ with $a\ge1$ is $\binom{4+2}{2} = 15$, and the digit cap $\le 9$ never binds. Two methods agree. \checkmark
\end{example}

\begin{example}
\emph{How many 4-digit numbers are divisible by 5 and have distinct digits?}

Pivot on the units digit, which must be 0 or 5 — and the two cases behave differently, which is exactly why we pivot there.

\emph{Units $=0$:} leading digit has 9 options (1–9), then 8, then 7: $9\cdot8\cdot7 = 504$.

\emph{Units $=5$:} leading digit avoids 0 and 5, so 8 options; then the two middle slots have 8 and 7: $8\cdot 8\cdot 7 = 448$.

$$504+448 = 952.$$

Disjoint (different units digits), exhaustive (5 divides a number iff it ends in 0 or 5). \checkmark
\end{example}

\begin{example}
\emph{How many subsets of $\{1,2,\dots,10\}$ contain no two consecutive integers?}

Pivot on the subset's size $k$. Choosing $k$ non-consecutive elements from $n$ in a row can be done in $\binom{n-k+1}{k}$ ways (proved in the gap method — it's the gap method).

$$\sum_{k=0}^{5}\binom{11-k}{k} = \binom{11}{0}+\binom{10}{1}+\binom{9}{2}+\binom{8}{3}+\binom{7}{4} = 1+10+36+56+35 = 138.$$

That is $F_{12} = 144$? No — and the discrepancy is instructive. The Fibonacci count for subsets of $\{1,\dots,n\}$ with no two consecutive is $F_{n+2}$ with $F_1=F_2=1$: $F_{12} = 144$. Our sum gives 138, so one of the two is wrong. Recount the terms: $\binom{11}{0}=1$, $\binom{10}{1}=10$, $\binom{9}{2}=36$, $\binom{8}{3}=56$, $\binom{7}{4}=35$, $\binom{6}{5}=6$ — \textbf{the $k=5$ term is $\binom{6}{5}=6$, not $\binom{7}{4}=35$.} I mis-indexed. Correctly:
$$1+10+36+56+35+6 = 144 = F_{12}.\;\checkmark$$

Left in deliberately: this is what the check is \emph{for}. Two methods disagreed, so one was wrong, and finding out which took ten seconds. Had I only computed one, I'd have shipped 138.
\end{example}

### Isomorphs

1. How many 3-digit numbers have digits summing to 6?
2. How many 4-digit numbers are divisible by 25 and have distinct digits?
3. How many 2-digit numbers have digits differing by at most 2?
4. How many subsets of $\{1,\dots,8\}$ contain no two consecutive integers? (Two ways: casework, and recursion — recursion.)
5. How many ordered pairs $(a,b)$ with $1\le a,b\le 6$ have $a+b$ prime?
6. How many triangles with integer sides have perimeter 30?
7. How many triples $a<b<c$ of positive integers satisfy $a+b+c=20$?
8. How many 4-digit numbers have all digits nonzero with digit product 24?
9. How many ordered pairs $(a,b)$ of positive integers satisfy $\operatorname{lcm}(a,b)=1000$?
10. In how many ways can 50 cents be made from pennies, nickels, dimes and quarters?
11. How many integers from 1 to 1000 have digit sum 10?
12. How many triples $(x,y,z)$ with $1\le x\le5$, $1\le y\le6$, $1\le z\le7$ satisfy $x+y+z=12$?
13. Three dice are rolled. In how many outcomes is the product divisible by 4?
14. How many 3-digit numbers use exactly two distinct digits?
15. How many 3-element subsets of $\{1,\dots,10\}$ sum to 18?
16. How many lattice points $(a,b)\ne(0,0)$ satisfy $a^2+b^2\le25$?
17. How many integers from 1 to 200 have exactly 6 positive divisors?
18. Two dice are rolled. In how many outcomes do the faces differ by at most 1?
19. How many 4-digit palindromes are divisible by 7?
20. How many ordered pairs of positive integers $(a,b)$ satisfy $\frac{1}{a}+\frac{1}{b}=\frac{1}{6}$?
21. Three dice are rolled. In how many outcomes is the range exactly 3?
22. For how many $n\le100$ does $n$ have an odd number of divisors?
23. How many 4-element subsets of $\{1,\dots,8\}$ sum to 18?
24. How many ordered pairs $(a,b)$ with $1\le a,b\le12$ have $\gcd(a,b)=3$?
25. How many integers from 1 to 1000 contain the digit 1 exactly once?
26. How many ordered pairs $(a,b)$ of positive integers satisfy $a+b\le5$?
27. How many triangles with integer sides have perimeter $12$?
28. How many ways to make \$0.30 using dimes, nickels, and pennies?
29. How many positive divisors of $720$ are less than $\sqrt{720}$?
30. How many two-digit numbers have digit sum equal to $10$?

**Confusable with.** *Inclusion–Exclusion*. Casework needs *disjoint* cases. If your cases overlap and you cannot fix it, stop forcing it — that's inclusion–exclusion.

---

## Overcounting and Division by Symmetry

\begin{trigger}
Arranging objects with repeats (MISSISSIPPI). Dealing hands where the order of dealing is irrelevant. Any time you counted an ordered thing but wanted an unordered one.
\end{trigger}

### Theory

\begin{theorem}[Multiset permutations]
The number of distinguishable arrangements of $n$ objects of which $n_1$ are of type 1, $n_2$ of type 2, …, $n_r$ of type $r$ (with $\sum n_i = n$) is
$$\frac{n!}{n_1!\,n_2!\cdots n_r!}.$$
\end{theorem}

\begin{proof}
Temporarily make the identical objects distinct (label the four S's in MISSISSIPPI as $S_1,S_2,S_3,S_4$). There are then $n!$ arrangements.

Define $f$ from these labelled arrangements to the genuine ones by erasing subscripts. $f$ is surjective. And every genuine arrangement has exactly $\prod_i n_i!$ preimages: to recover a labelled arrangement, distribute the $n_1$ labels among the $n_1$ positions holding type-1 objects ($n_1!$ ways), independently for each type.

Crucially, this count $\prod n_i!$ is \emph{the same for every} genuine arrangement — so the division principle applies and gives $\frac{n!}{\prod n_i!}$.
\end{proof}

That "the same for every" clause is the hypothesis students never check, and it is exactly what fails in Burnside, where fibres have different sizes and naive division gives nonsense.

\begin{corollary}
$\binom{n}{k} = \frac{n!}{k!(n-k)!}$ is the $r=2$ case: arrangements of $k$ Y's and $n-k$ N's.
\end{corollary}

\begin{proof}
A $k$-subset corresponds bijectively to a yes/no string with $k$ Y's — mark the chosen elements. Apply the theorem with $n_1 = k$, $n_2 = n-k$.
\end{proof}

This is worth internalizing: $\binom{n}{k}$ *is* a word-counting problem. That identification is what makes lattice paths obvious later.

### Worked examples

\begin{example}
\emph{How many distinguishable arrangements of the letters of MISSISSIPPI?}

11 letters: M$\times$1, I$\times$4, S$\times$4, P$\times$2.
$$\frac{11!}{1!\,4!\,4!\,2!} = \frac{39916800}{1\cdot24\cdot24\cdot2} = 34650.$$
\end{example}

\begin{example}
\emph{How many arrangements of BANANA?}

6 letters: B$\times$1, A$\times$3, N$\times$2.
$$\frac{6!}{1!\,3!\,2!} = \frac{720}{12} = 60.$$
\end{example}

\begin{example}
\emph{A standard deck is dealt into a 5-card hand. How many hands?}

Ordered deals: $52\cdot51\cdot50\cdot49\cdot48$. Each hand arises from exactly $5!$ orders — the same number for every hand — so divide:
$$\frac{52\cdot51\cdot50\cdot49\cdot48}{5!} = \binom{52}{5} = 2598960.$$
\end{example}

\begin{example}
\emph{How many arrangements of MISSISSIPPI have no two S's adjacent?}

Combine division by symmetry with the gap method. Arrange the 7 non-S letters (M, I$\times$4, P$\times$2):
$$\frac{7!}{1!\,4!\,2!} = 105.$$
These create 8 gaps (including the ends). Choose 4 for the S's: $\binom{8}{4} = 70$. The S's are identical so no further ordering.
$$105\cdot 70 = 7350.$$
\end{example}

### Isomorphs

1. Arrangements of the letters of BOOKKEEPER.
2. Arrangements of the letters of ALABAMA.
3. How many arrangements of BANANA have no two N's adjacent?
4. How many ways to split 12 distinct people into 3 unlabelled groups of 4? (Careful — the groups being unlabelled is a *second* division.)
5. How many paths of 3 R's and 2 U's are there? Interpret combinatorially.
6. How many distinguishable arrangements of $MISSISSIPPI$ are there?
7. How many distinguishable arrangements of $ABRACADABRA$ are there?
8. How many arrangements of $BANANA$ have no two $A$'s adjacent?
9. How many arrangements of $AAABBB$ have no two $A$'s adjacent?
10. In how many ways can 12 distinct people be split into 3 unlabelled groups of 4?
11. In how many ways can 12 distinct people be split into groups of sizes 5, 4 and 3?
12. In how many ways can 8 people be seated around a round table, rotations considered the same?
13. In how many ways can 8 keys be put on a keyring, rotations \emph{and} reflections considered the same?
14. In how many ways can the 6 faces of a cube be coloured with 3 colours, rotations considered the same?
15. How many arrangements of $AABBCC$ have no two identical letters adjacent?
16. How many distinct necklaces of 6 beads use 3 black and 3 white beads, rotations considered the same?
17. How many distinguishable arrangements of $AAABBB$ are there?
18. In how many ways can 6 people be seated at a round table if two specified people must sit together?
19. How many distinguishable arrangements of $TOMORROW$ are there?
20. In how many ways can 10 distinct people be split into 5 unlabelled pairs?
21. In how many ways can 9 distinct books be split into 3 unlabelled stacks of 3?
22. How many distinguishable arrangements of $AABC$ are there?
23. How many distinct bracelets of 5 beads use 5 different colours, rotations and reflections the same?
24. In how many ways can 4 identical apples and 3 identical oranges be arranged in a row?
25. How many distinguishable arrangements of $LEVEL$ are there?
26. How many distinct arrangements of the letters in MISSISSIPPI?
27. How many ways to split $6$ distinct people into $3$ unordered pairs?
28. How many distinct necklaces (rotation only) of $4$ distinct beads?
29. How many ways to arrange $5$ people around a round table (rotations identical)?
30. How many distinct arrangements of the letters in BALLOON?

**Confusable with.** *Counting Under Group Action (Burnside)*. Division by $k!$ is legal only when *every* object is overcounted the same number of times. Rotational/reflective symmetry breaks that (a symmetric object is overcounted less), and then you need Burnside.

---

## Combinations and Selection

\begin{trigger}
"Choose a committee," "how many subsets," "how many ways to pick $k$ from $n$" — with order irrelevant. A hand of cards. A team.
\end{trigger}

### Theory

\begin{theorem}
$\displaystyle\binom{n}{k} = \frac{n!}{k!(n-k)!}$ counts the $k$-element subsets of an $n$-element set.
\end{theorem}

\begin{proof}
Given in the foundations chapter, by double counting ordered selections.
\end{proof}

\begin{theorem}[Subset count]
A set with $n$ elements has $2^n$ subsets, and consequently
$$\sum_{k=0}^{n}\binom{n}{k} = 2^n.$$
\end{theorem}

\begin{proof}
\emph{First count:} a subset is determined by $n$ independent in/out decisions, so $2^n$ by the multiplication principle.

\emph{Second count:} partition the subsets by size $k$; there are $\binom{n}{k}$ of size $k$, and these classes are disjoint and exhaustive, so the total is $\sum_k \binom{n}{k}$.

Equate. (Double counting again.)
\end{proof}

\begin{theorem}[Committee–chair identity]
$$k\binom{n}{k} = n\binom{n-1}{k-1}.$$
\end{theorem}

\begin{proof}
Count pairs (committee of size $k$, chair chosen from the committee).

Choose the committee first ($\binom{n}{k}$), then the chair from its $k$ members: $k\binom{n}{k}$.

Choose the chair first ($n$ ways, from everyone), then the remaining $k-1$ members from the other $n-1$ people: $n\binom{n-1}{k-1}$.

Same set of pairs, two counts.
\end{proof}

This identity is a good example of the chapter's philosophy. As algebra it is a chore. As a story about committees it is obvious. **When you meet a binomial identity, look for the set it is counting.**

### Worked examples

\begin{example}
\emph{How many 5-card hands from a 52-card deck?}
$$\binom{52}{5} = 2598960.$$
\end{example}

\begin{example}
\emph{A committee of 4 is chosen from 7 men and 5 women. How many have exactly 2 women?}

Choose 2 women from 5, and 2 men from 7 — independent choices, so multiply:
$$\binom{5}{2}\binom{7}{2} = 10\cdot 21 = 210.$$
\end{example}

\begin{example}
\emph{Same committee. How many have at least 1 woman?}

Complement (complementary counting): all-male committees number $\binom{7}{4} = 35$; total is $\binom{12}{4} = 495$.
$$495 - 35 = 460.$$

Directly, we'd sum $\binom{5}{1}\binom{7}{3}+\binom{5}{2}\binom{7}{2}+\binom{5}{3}\binom{7}{1}+\binom{5}{4}\binom{7}{0} = 175+210+70+5 = 460$ \checkmark — four times the work, and it agrees, which is a real check.
\end{example}

\begin{example}
\emph{How many 5-card hands contain exactly one pair (and no better)?}

Choose the pair's rank (13), the 2 suits from 4 ($\binom{4}{2} = 6$), then 3 distinct other ranks ($\binom{12}{3} = 220$) and a suit for each ($4^3 = 64$):
$$13\cdot 6\cdot 220\cdot 64 = 1098240.$$

The subtlety: choosing the 3 kickers as a \emph{set} of ranks and then suits, rather than $12\cdot11\cdot10$, avoids counting the same hand $3!$ times. This is division by symmetry sneaking in — the moment you write $12\cdot 11\cdot 10$ you have ordered something unordered.
\end{example}

### Isomorphs

1. How many 3-element subsets of $\{1,\dots,10\}$?
2. A committee of 5 from 8 men and 6 women with exactly 3 men?
3. How many 5-card hands are flushes (all one suit)?
4. From 10 points in general position, how many triangles?
5. How many 5-card hands contain exactly two pairs? (Careful: choose the two ranks as a *set*.)
6. How many 5-card hands contain exactly one pair?
7. How many 5-card hands are a full house?
8. How many 5-card hands are a straight (ace high or low), including straight flushes?
9. How many 5-card hands contain at least one card from every suit?
10. How many 4-element subsets of $\{1,\dots,15\}$ have every pair differing by at least 3?
11. A committee of 6 is chosen from 7 men and 8 women, with at least 2 of each. How many ways?
12. From 12 points on a circle, how many convex quadrilaterals can be formed?
13. From 12 points on a circle, how many interior intersection points do the diagonals make, in general position?
14. How many 5-card hands contain exactly two pairs?
15. How many 3-element subsets of $\{1,\dots,10\}$ have a sum divisible by 3?
16. How many ways can 5 identical prizes be given to 8 people, at most one each?
17. In how many ways can a 10-person club choose a committee of 4 and, separately, a president who is not on it?
18. How many paths of length 8 on a grid go from $(0,0)$ to $(5,3)$ using unit right and up steps?
19. How many 5-element subsets of $\{1,\dots,12\}$ have largest element 12?
20. How many 5-card hands have all cards of distinct ranks?
21. How many 4-element subsets of $\{1,\dots,10\}$ contain exactly two even numbers?
22. How many triangles are formed by 8 points on a circle together with all their chords, using only the original points as vertices?
23. A bag holds 5 red and 7 blue balls. In how many ways can 4 be drawn with at least 3 red?
24. How many 6-element subsets of $\{1,\dots,20\}$ contain no two consecutive integers?
25. In how many ways can 3 of 10 identical flags be placed on 5 distinct poles, at most one flag per pole?
26. How many ways to choose a committee of $4$ from $10$ people?
27. From $6$ men and $4$ women, how many committees of $4$ have exactly $2$ women?
28. How many diagonals does a convex $12$-gon have?
29. How many $5$-card hands contain exactly $2$ hearts?
30. In how many ways can $8$ people be split into a group of $3$ and a group of $5$?

**Confusable with.** *The Multiplication Principle and Constrained Slots*. Order matters $\Rightarrow$ the multiplication principle. Order doesn't $\Rightarrow$ *Combinations and Selection*. Ask "would swapping two chosen items give a different outcome?"

---

## Stars and Bars

\begin{trigger}
"How many solutions in non-negative integers to $x_1+\cdots+x_k = n$." Distributing identical objects into distinct boxes. Candy to children, dollars to charities.
\end{trigger}

### Theory

\begin{theorem}[Stars and Bars]
The number of solutions in non-negative integers to
$$x_1+x_2+\cdots+x_k = n$$
is $\displaystyle\binom{n+k-1}{k-1}$.
\end{theorem}

\begin{proof}
Encode a solution as a string of $n$ stars and $k-1$ bars: write $x_1$ stars, a bar, $x_2$ stars, a bar, …, a bar, $x_k$ stars.

This is a bijection. It is well-defined (each solution gives one string) and injective (different solutions give different strings, since the star-runs differ). It is surjective: any arrangement of $n$ stars and $k-1$ bars decodes to a solution by reading the run lengths, and those lengths are non-negative and sum to $n$.

So the count is the number of such strings, which by division by symmetry is the number of ways to place the $k-1$ bars among $n+k-1$ positions:
$$\binom{n+k-1}{k-1}. \qedhere$$
\end{proof}

\begin{corollary}[Positive solutions]
The number of solutions with every $x_i \ge 1$ is $\displaystyle\binom{n-1}{k-1}$.
\end{corollary}

\begin{proof}
Substitute $y_i = x_i - 1 \ge 0$. Then $\sum y_i = n-k$, and the substitution is a bijection between the two solution sets. Apply the theorem: $\binom{(n-k)+k-1}{k-1} = \binom{n-1}{k-1}$.
\end{proof}

\begin{corollary}[Lower bounds]
The number with $x_i \ge c_i$ is $\binom{n - \sum c_i + k-1}{k-1}$, provided $\sum c_i \le n$.
\end{corollary}

\begin{proof}
Same substitution, $y_i = x_i - c_i$.
\end{proof}

**Upper bounds are different in kind.** There is no substitution trick for $x_i \le c$; you must subtract off the violations with inclusion–exclusion. This asymmetry — lower bounds are free, upper bounds are expensive — is the single most useful thing to know about the archetype.

\begin{proposition}[Why the coefficients must all be 1]
Stars and bars counts solutions to $x_1+\cdots+x_k = n$. It does \emph{not} apply to $3x+7y = 100$.
\end{proposition}

\begin{proof}
The bijection encodes $x_i$ as a run of $x_i$ stars, which implicitly weights every variable equally. With unequal coefficients no such encoding exists, and the count is genuinely different — that is linear Diophantine equations's territory.
\end{proof}

### Worked examples

\begin{example}
\emph{How many ways to distribute 10 identical candies among 4 children?}
$$\binom{10+3}{3} = \binom{13}{3} = 286.$$
\end{example}

\begin{example}
\emph{Same, but every child gets at least one.}
$$\binom{10-1}{3} = \binom{9}{3} = 84.$$
\end{example}

\begin{example}
\emph{Same, but every child gets at least two.}

Subtract 2 from each: $\sum y_i = 10-8 = 2$, giving
$$\binom{2+3}{3} = \binom{5}{3} = 10.$$
\end{example}

\begin{example}
\emph{How many ways to distribute 10 identical candies among 4 children with no child getting more than 4?}

Upper bounds — so inclusion–exclusion. Let $A_i$ be the set of distributions where child $i$ gets $\ge 5$.

Total: $\binom{13}{3} = 286$.

$|A_i|$: give child $i$ five candies up front, distribute the remaining 5 freely: $\binom{5+3}{3} = \binom{8}{3} = 56$. There are 4 such sets: $4\cdot 56 = 224$.

$|A_i\cap A_j|$: both get 5, leaving 0 to distribute: $\binom{0+3}{3} = 1$. There are $\binom{4}{2} = 6$ pairs: $6$.

Triple intersections need 15 candies: impossible, 0.

$$286 - 224 + 6 = 68.$$
\end{example}

### Isomorphs

1. Solutions in non-negative integers to $x+y+z = 12$.
2. Solutions in positive integers to $x+y+z+w = 15$.
3. Ways to distribute 8 identical balls into 3 distinct boxes with each box non-empty.
4. Solutions to $x+y+z = 10$ with $x \ge 2, y\ge1, z\ge 0$.
5. Solutions to $x+y+z=10$ in non-negative integers with each $\le 5$.
6. How many terms are in the expansion of $(a+b+c)^{10}$ after collecting like terms?
7. How many non-negative integer solutions does $a+b+c+d=10$ have?
8. How many positive integer solutions does $a+b+c=10$ have?
9. How many solutions does $a+b+c+d=10$ have with $0\le a,b,c,d\le5$?
10. How many non-negative integer solutions does $a+b+c\le20$ have?
11. In how many ways can 15 identical balls be placed in 4 distinct boxes with each box non-empty?
12. How many solutions does $a+b+c=12$ have with each variable at least 2?
13. How many non-negative solutions does $a+b+c=12$ have with $a$ even?
14. How many terms are in the expansion of $(x+y+z)^{10}$ after collecting like terms?
15. In how many ways can 20 identical sweets be shared among 5 children so each gets at least 2?
16. How many non-negative solutions does $a+b+c+d=8$ have with $a\ge1$ and $b\ge2$?
17. How many monomials of degree exactly 6 are there in 4 variables?
18. Three dice are rolled. In how many outcomes is the sum 10?
19. In how many ways can 12 identical books be split among 3 shelves, order on a shelf irrelevant?
20. How many pairs of non-negative multiples of 3 satisfy $a+b\le30$?
21. How many non-negative integer solutions does $x_1+x_2+x_3+x_4+x_5=8$ have?
22. How many non-negative solutions does $2a+b+c=10$ have?
23. In how many ways can 10 identical coins be split among 4 people with one specified person getting at least 3?
24. How many 3-subsets of $\{1,\dots,15\}$ have no two elements consecutive?
25. How many ways can 7 identical apples be shared among 3 children with no restriction?
26. How many solutions does $a+b+c+d=15$ have with $0\le$ each $\le6$?
27. How many non-negative integer solutions does $a+b+c+d+e=12$ have with $a\ge3$?
28. How many positive integer solutions to $a+b+c=12$?
29. How many ways to distribute $15$ identical candies to $4$ kids, each getting at least $2$?
30. How many non-negative solutions to $a+b+c\le8$?
31. How many monomials $x^iy^jz^kw^\ell$ of total degree exactly $6$ are there in four variables?
**Confusable with.** *Linear Diophantine Equations*. Coefficients all 1 $\Rightarrow$ stars and bars. Coefficients differ $\Rightarrow$ Diophantine, linear Diophantine equations. This is the single most common misapplication in the chapter.

---

## Inclusion–Exclusion

\begin{trigger}
"Divisible by 2 or 3." Overlapping categories. Venn diagrams. Derangements. Surjections. "None of the above" where the conditions interact.
\end{trigger}

### Theory

\begin{theorem}[Inclusion–Exclusion]
For finite sets $A_1,\dots,A_m$,
$$\left|\bigcup_{i=1}^m A_i\right| = \sum_i |A_i| - \sum_{i<j}|A_i\cap A_j| + \sum_{i<j<k}|A_i\cap A_j\cap A_k| - \cdots + (-1)^{m+1}\left|\bigcap_{i=1}^m A_i\right|.$$
\end{theorem}

\begin{proof}
Count the contribution of a single element $x \in \bigcup A_i$ to each side.

On the left, $x$ contributes exactly 1.

On the right, suppose $x$ lies in exactly $d\ge1$ of the sets. Then $x$ is counted in $\binom{d}{1}$ of the singleton terms, $\binom{d}{2}$ of the pairwise terms, and generally $\binom{d}{j}$ of the $j$-fold terms (choose which $j$ of its $d$ sets). So its total contribution is
$$\sum_{j=1}^{d}(-1)^{j+1}\binom{d}{j}.$$
By the binomial theorem, $\sum_{j=0}^{d}(-1)^j\binom{d}{j} = (1-1)^d = 0$ for $d\ge1$. Separating the $j=0$ term:
$$1 + \sum_{j=1}^d (-1)^j \binom{d}{j} = 0 \implies \sum_{j=1}^{d}(-1)^{j+1}\binom{d}{j} = 1.$$
So $x$ contributes exactly 1 to the right side as well. Since every element contributes equally to both sides, the sides are equal.
\end{proof}

That proof is worth showing in full to a student, because it explains *why* the signs alternate — they are the binomial expansion of $(1-1)^d$, engineered so that every element is counted exactly once. It is not a rule to memorize; it is $0 = (1-1)^d$ in disguise.

\begin{corollary}[Two and three sets]
$$|A\cup B| = |A|+|B|-|A\cap B|$$
$$|A\cup B\cup C| = |A|+|B|+|C| - |A\cap B| - |A\cap C| - |B\cap C| + |A\cap B\cap C|$$
\end{corollary}

\begin{proof}
Both are the theorem at $m=2$ and $m=3$. At $m=2$ the alternating sum has two layers: the singletons, contributing $|A|+|B|$, and the one pair, contributing $-|A\cap B|$. At $m=3$ there are three layers: three singletons with sign $+$, three pairs with sign $-$, and the single triple with sign $(-1)^{3+1} = +$.
\end{proof}

\begin{theorem}[Derangements]
The number of permutations of $n$ objects with no fixed point is
$$D_n = n!\sum_{j=0}^n \frac{(-1)^j}{j!}.$$
\end{theorem}

\begin{proof}
Let $A_i$ be the set of permutations fixing $i$. We want $n! - |\bigcup A_i|$.

A $j$-fold intersection $A_{i_1}\cap\cdots\cap A_{i_j}$ fixes $j$ specified points and permutes the rest arbitrarily, so it has $(n-j)!$ elements. There are $\binom{n}{j}$ such intersections. By inclusion–exclusion,
$$\left|\bigcup A_i\right| = \sum_{j=1}^{n}(-1)^{j+1}\binom{n}{j} (n-j)!.$$
So
$$D_n = n! - \sum_{j=1}^n (-1)^{j+1}\binom{n}{j} (n-j)! = \sum_{j=0}^{n}(-1)^j\binom{n}{j}(n-j)! = \sum_{j=0}^n (-1)^j\frac{n!}{j!}. \qedhere$$
\end{proof}

Worth knowing the small values by heart: $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$, $D_5 = 44$. (And $D_n \approx n!/e$, which is a memorable sanity check.)

### Worked examples

\begin{example}
\emph{How many integers in $[1,100]$ are divisible by 2 or 3?}
$$\left\lfloor\frac{100}{2}\right\rfloor + \left\lfloor\frac{100}{3}\right\rfloor - \left\lfloor\frac{100}{6}\right\rfloor = 50+33-16 = 67.$$
\end{example}

\begin{example}
\emph{How many integers in $[1,100]$ are divisible by none of 2, 3, 5?}

$$|A_2\cup A_3\cup A_5| = (50+33+20) - (16+10+6) + 3 = 103 - 32 + 3 = 74,$$
using $\lfloor100/6\rfloor=16$, $\lfloor100/10\rfloor = 10$, $\lfloor 100/15\rfloor = 6$, $\lfloor 100/30\rfloor = 3$.

So the answer is $100 - 74 = 26$.

Cross-check with Euler (the Chinese Remainder Theorem): among $1..100$ the count coprime to 30... not directly $\varphi(30)$, but the density argument gives $100\cdot\frac{1}{2}\cdot\frac{2}{3}\cdot\frac{4}{5} = 26.67$, close to 26 — consistent, since the density is only approximate over a range that isn't a multiple of 30. \checkmark
\end{example}

\begin{example}
\emph{Five people check coats; the coats are returned at random. Probability nobody gets their own?}
$$\frac{D_5}{5!} = \frac{44}{120} = \frac{11}{30}.$$
\end{example}

\begin{example}
\emph{How many surjections from a 5-element set onto a 3-element set?}

Let $A_i$ be the functions missing target $i$. Total functions: $3^5 = 243$.

$|A_i| = 2^5 = 32$, and there are 3 of them: 96.
$|A_i\cap A_j| = 1^5 = 1$, and there are 3 pairs: 3.
Triple intersection: $0^5 = 0$.

$$\left|\bigcup A_i\right| = 96 - 3 + 0 = 93 \implies \text{surjections} = 243 - 93 = 150.$$
\end{example}

### Isomorphs

1. Integers in $[1,200]$ divisible by 3 or 5.
2. Integers in $[1,100]$ divisible by none of 2, 3, 7.
3. Four people check hats; probability nobody gets their own.
4. Surjections from a 4-element set onto a 3-element set.
5. How many permutations of $\{1,\dots,5\}$ fix at least one point?
6. Solutions to $x+y+z = 15$ in non-negative integers with each $\le 6$.
7. How many integers from 1 to 1000 are divisible by 2, 3 or 5?
8. How many permutations of $1,\dots,6$ have no fixed point?
9. How many surjections are there from a 5-element set onto a 3-element set?
10. How many integers from 1 to 1000 are coprime to 30?
11. How many permutations of $1,\dots,6$ have no two consecutive integers adjacent?
12. How many solutions does $a+b+c+d=10$ have with $0\le$ each $\le5$?
13. How many arrangements of $AABBCC$ have no two identical letters adjacent?
14. How many 3-subsets of $\{1,\dots,20\}$ are all-odd or all-multiples-of-3?
15. How many integers from 1 to 100 are divisible by none of 4, 6, 9?
16. Six people sit in a row. In how many arrangements is none of the three couples $AB$, $CD$, $EF$ adjacent?
17. How many surjections are there from a 6-element set onto a 4-element set?
18. How many permutations of $1,\dots,5$ have exactly one fixed point?
19. How many integers from 1 to 200 are divisible by none of 3, 5, 7?
20. How many 4-subsets of $\{1,\dots,12\}$ contain no two consecutive integers?
21. Three dice show a sum of 12. In how many ways?
22. How many permutations of $1,2,3,4$ have no fixed point?
23. How many integers from 1 to 1000 are divisible by 6 but not by 5?
24. How many functions $\{1,\dots,5\}\to\{1,\dots,5\}$ are bijections?
25. How many arrangements of $AAABBB$ have no two $A$'s adjacent?
26. How many integers from 1 to 500 contain no digit 7?
27. How many integers in $[1,100]$ are divisible by $2,3,$ or $5$?
28. How many permutations of $\{1,2,3,4\}$ are derangements (no fixed point)?
29. How many onto functions from a $4$-set to a $3$-set?
30. In a class, $18$ like tea, $15$ like coffee, $7$ like both, $5$ like neither. How many students?
31. How many integers in $[1,1000]$ are divisible by neither $6$ nor $10$?

**Confusable with.** *Complementary Counting*. One clean complement $\Rightarrow$ complementary counting. Overlapping conditions that must be corrected term by term $\Rightarrow$ *Inclusion–Exclusion*.

---

## Blocks (Forced Adjacency)

\begin{trigger}
"Must sit together," "must be adjacent," "the three vowels are consecutive."
\end{trigger}

### Theory

\begin{theorem}[Block principle]
The number of arrangements of $n$ distinct objects in a row in which a specified set of $b$ objects appears consecutively (in some order) is
$$(n-b+1)!\cdot b!.$$
\end{theorem}

\begin{proof}
Define a map from such arrangements to pairs (arrangement of $n-b+1$ items, internal order of the block), where the $n-b+1$ items are the $n-b$ loose objects plus one "super-object" representing the block.

This is a bijection: given an arrangement with the $b$ objects consecutive, glue them into a super-object and record their internal order; conversely, given the pair, expand the super-object in the recorded order. The two constructions invert one another.

By the multiplication principle the pairs number $(n-b+1)!\cdot b!$.
\end{proof}

The glue-and-count move is the archetype. The universally forgotten factor is $b!$ — the block has an internal order, and forgetting it is the standard error.

\begin{corollary}[Multiple blocks]
With disjoint blocks of sizes $b_1,\dots,b_r$ among $n$ objects, the count is
$$\left(n - \sum b_i + r\right)!\cdot \prod_i b_i!$$
\end{corollary}

\begin{proof}
Glue each block; there are now $n - \sum b_i + r$ items to arrange, and each block independently has $b_i!$ internal orders.
\end{proof}

### Worked examples

\begin{example}
\emph{5 people in a row, Alice and Bob adjacent. How many?}

Glue: 4 units, $4! = 24$ arrangements; the block has $2! = 2$ internal orders.
$$24\cdot 2 = 48.$$
\end{example}

\begin{example}
\emph{7 books in a row; 3 specified books must be together.}
$$5!\cdot 3! = 120\cdot 6 = 720.$$
\end{example}

\begin{example}
\emph{8 people in a row; Alice and Bob together AND Carol and Dave together.}

Two blocks: $8-4+2 = 6$ units.
$$6!\cdot 2!\cdot 2! = 720\cdot 4 = 2880.$$
\end{example}

\begin{example}
\emph{Arrangements of the letters of EQUATION with all 5 vowels together.}

EQUATION has 8 distinct letters; vowels E, U, A, I, O (5) and consonants Q, T, N (3).

Glue the vowels: $3+1 = 4$ units, $4! = 24$; internal vowel orders $5! = 120$.
$$24\cdot120 = 2880.$$
\end{example}

### Isomorphs

1. 6 people in a row with 2 specified together.
2. 6 people in a row with 3 specified together.
3. Arrangements of MATH with the vowels together.
4. 9 people in a row with 3 specified together and 2 others together.
5. Arrangements of the letters of NUMBER with the vowels together.
6. Six people sit in a row. In how many arrangements are $A$ and $B$ adjacent?
7. Seven people sit in a row. In how many arrangements are $A,B$ adjacent \emph{and} $C,D$ adjacent?
8. Five people sit in a row. In how many arrangements do $A,B,C$ appear in that exact order and adjacent?
9. Five people sit in a row. In how many arrangements are $A,B,C$ mutually adjacent as a block with $B$ in the middle?
10. In how many arrangements of the letters of $COMPUTER$ do the vowels appear together?
11. In how many arrangements of $MATHEMATICS$ do both $M$'s stand together?
12. Six people form three couples. In how many row arrangements is every couple adjacent?
13. In how many ways can 8 people sit around a round table with two specified people adjacent?
14. Five people sit in a row. In how many arrangements is $A$ next to $B$ but not next to $C$?
15. In how many arrangements of $SUCCESS$ do the three $S$'s stand together?
16. Five people sit in a row. In how many arrangements does $A$ sit immediately to the left of $B$?
17. In how many ways can 5 maths books and 4 physics books be shelved so that all maths books are together?
18. In how many ways can 5 maths and 4 physics books be shelved with each subject together?
19. Six people sit in a row. In how many arrangements are $A,B$ adjacent with neither at the left end?
20. In how many arrangements of $BANANA$ do the three $A$'s stand together?
21. Seven people sit in a row. In how many arrangements are $A,B,C$ adjacent with $B$ between $A$ and $C$?
22. In how many ways can the letters of $ALGEBRA$ be arranged with both $A$'s together?
23. Four people sit in a row. In how many arrangements are $A$ and $B$ adjacent?
24. In how many ways can 4 boys and 4 girls sit in a row with all boys together and all girls together?
25. Five people sit in a row. In how many arrangements is $A$ next to $B$ \emph{or} $C$ next to $D$?
26. How many arrangements of $6$ people in a row keep a specific $3$ together?
27. How many ways to arrange the letters of NUMBER with the vowels together?
28. In how many ways can $4$ math and $3$ physics books be arranged so all math books are together?
29. How many arrangements of $5$ couples in a row keep each couple together?
30. How many ways to seat $7$ people in a row with two specific pairs each adjacent?

**Confusable with.** *The Gap Method (Forbidden Adjacency)*. "Together" $\Rightarrow$ glue (*Blocks (Forced Adjacency)*). "Apart" $\Rightarrow$ gaps (the gap method). They are opposites, and neither is the complement of the other in general — with three or more objects, "not all together" is not "all apart".

---

## The Gap Method (Forbidden Adjacency)

\begin{trigger}
"No two together," "must be separated," "no two adjacent."
\end{trigger}

### Theory

\begin{theorem}[Gap method]
Arrange $m$ "other" objects; they create $m+1$ gaps (including both ends). To place $k$ objects with no two adjacent, choose $k$ distinct gaps. If the $k$ objects are distinct, order them within the chosen gaps.
$$\text{count} = (\text{arrangements of the } m) \cdot \binom{m+1}{k}\cdot (\text{orderings of the } k).$$
\end{theorem}

\begin{proof}
Given a valid arrangement, delete the $k$ special objects; the $m$ others remain in some order, and each special object occupied one of the $m+1$ gaps — no two in the same gap, else they would have been adjacent.

Conversely, given the others' arrangement, a choice of $k$ gaps, and an assignment of the specials to those gaps, reinserting yields a valid arrangement, since distinct gaps guarantee a non-special object between any two specials.

The two constructions are mutually inverse, so this is a bijection; count the triples by the multiplication principle.
\end{proof}

\begin{corollary}[Non-consecutive subsets]
The number of $k$-element subsets of $\{1,2,\dots,n\}$ with no two elements consecutive is $\displaystyle\binom{n-k+1}{k}$.
\end{corollary}

\begin{proof}
The $n-k$ unchosen elements sit in a row and create $n-k+1$ gaps; choose $k$ of them for the chosen elements, which are unordered. So the count is $\binom{n-k+1}{k}$.
\end{proof}

That corollary is the one that shows up disguised — "how many ways to choose 3 non-consecutive days in a week", and so on. It is also the summand in the Fibonacci identity of casework.

### Worked examples

\begin{example}
\emph{5 men and 3 women in a row, no two women adjacent.}

Arrange the men: $5! = 120$. They create 6 gaps. Choose 3 gaps for the women: $\binom{6}{3} = 20$. Order the women: $3! = 6$.
$$120\cdot20\cdot6 = 14400.$$
\end{example}

\begin{example}
\emph{How many 3-element subsets of $\{1,\dots,10\}$ have no two consecutive?}
$$\binom{10-3+1}{3} = \binom{8}{3} = 56.$$
\end{example}

\begin{example}
\emph{Arrangements of BANANA with no two N's adjacent.}

Non-N letters: B, A, A, A — arrangements $\frac{4!}{3!} = 4$. Gaps: 5. Choose 2 for the N's: $\binom{5}{2} = 10$. N's identical, so no ordering.
$$4\cdot10 = 40.$$
\end{example}

\begin{example}
\emph{6 people around a circular table; 2 specified people must not be adjacent.}

Circular, so use circular arrangements and complementary counting. Total circular arrangements: $(6-1)! = 120$. Those with the two adjacent: glue them into a block, giving 5 units in a circle: $(5-1)!\cdot 2! = 24\cdot 2 = 48$.
$$120 - 48 = 72.$$

The gap method needs care in a circle (there are $m$ gaps, not $m+1$), so complementary counting is usually cleaner here. Knowing which tool degrades in a circle is itself the lesson.
\end{example}

### Isomorphs

1. 4 men and 3 women in a row, no two women adjacent.
2. How many 4-element subsets of $\{1,\dots,12\}$ have no two consecutive?
3. Arrangements of MISSISSIPPI with no two I's adjacent.
4. 7 people in a row, 3 specified no two adjacent.
5. In how many ways can 5 books be chosen from 20 on a shelf so that no two are adjacent?
6. Seven people sit in a row. In how many arrangements are $A$ and $B$ \emph{not} adjacent?
7. How many 5-subsets of $\{1,\dots,20\}$ have no two consecutive elements?
8. How many arrangements of $AAABBBB$ have no two $A$'s adjacent?
9. Three couples sit in a row of 6. In how many arrangements is no couple adjacent?
10. How many 4-subsets of $\{1,\dots,15\}$ have all pairwise gaps at least 3?
11. How many arrangements of $MISSISSIPPI$ have no two $S$'s adjacent?
12. How many arrangements of $AABBCC$ have no two $A$'s adjacent?
13. Six people are to sit in a row of 10 chairs with no two adjacent. In how many ways? (Think before computing.)
14. In how many ways can 4 of 10 chairs in a row be occupied with no two occupied chairs adjacent?
15. How many arrangements of $AABBB$ have no two $A$'s adjacent?
16. Seven people sit in a row. In how many arrangements is $A$ adjacent to neither $B$ nor $C$?
17. How many arrangements of $AAAABBBBB$ have no two $A$'s adjacent?
18. How many 3-subsets of $\{1,\dots,12\}$ have all pairwise gaps at least 4?
19. Five people sit in a row. In how many arrangements is $A$ not at the left end and not adjacent to $B$?
20. How many arrangements of $BANANA$ have no two $N$'s adjacent?
21. In how many ways can 5 of 12 chairs in a row be occupied with no two adjacent?
22. In how many ways can 3 of 8 chairs \emph{around a circle} be occupied with no two adjacent?
23. How many arrangements of $AABBCCD$ have no two $B$'s adjacent?
24. How many permutations of $1,\dots,5$ have no two consecutive integers adjacent?
25. How many 3-subsets of $\{1,\dots,10\}$ have no two consecutive elements?
26. How many arrangements of $5$ people in a row so that two specific people are NOT adjacent?
27. In how many ways can $4$ men and $3$ women stand in a row with no two women adjacent?
28. How many ways to arrange $6$ books so that $2$ specific books are not next to each other?
29. How many $7$-letter arrangements of ABCDEFG have no two vowels (A,E) adjacent?
30. Seat $3$ boys and $3$ girls in a row alternating. How many ways?

**Confusable with.** *Blocks (Forced Adjacency)*. Opposites. And in a circle, both change — see *Circular Arrangements*.

---

## Circular Arrangements

\begin{trigger}
"Around a round table," "in a circle," "a necklace," "a bracelet."
\end{trigger}

### Theory

\begin{theorem}[Circular arrangements]
The number of distinct arrangements of $n$ distinct objects in a circle, where arrangements differing by a rotation are considered the same, is $(n-1)!$.
\end{theorem}

\begin{proof}
Consider the $n!$ linear arrangements. Map each to the circular arrangement obtained by joining the ends.

This map is surjective. Every circular arrangement has exactly $n$ preimages: cut the circle at any of the $n$ positions to get a linear arrangement, and these $n$ cuts give distinct linear arrangements because the objects are distinct.

Crucially, this fibre size is $n$ for \emph{every} circular arrangement — the objects being distinct means no rotation fixes an arrangement. So the division principle applies:
$$\frac{n!}{n} = (n-1)!. \qedhere$$
\end{proof}

The equivalent and faster way to think about it: **fix one person's seat** to kill the rotational freedom, then arrange the other $n-1$ freely. Both arguments are the same fact; the second is what you should do on the contest.

\begin{theorem}[Bracelets]
If reflections are also considered the same, the count is $\dfrac{(n-1)!}{2}$ for $n\ge 3$.
\end{theorem}

\begin{proof}
Reflection pairs up circular arrangements. For $n\ge3$ and distinct objects, no arrangement equals its own reflection — a reflection fixing an arrangement would force a symmetry the distinctness forbids — so all fibres have size exactly 2 and the division principle gives $(n-1)!/2$.
\end{proof}

**Note the hypothesis that made both proofs work:** distinct objects, so no arrangement is fixed by a non-trivial symmetry, so all fibres are equal. Repeat objects and the hypothesis dies. That is why "how many distinct necklaces with 3 red and 3 blue beads" cannot be done by dividing — it needs Burnside.

### Worked examples

\begin{example}
\emph{6 people around a round table.}
$$(6-1)! = 120.$$
\end{example}

\begin{example}
\emph{6 people around a round table with Alice and Bob adjacent.}

Glue (the block method): 5 units in a circle, $(5-1)! = 24$, times $2!$ for the block's internal order:
$$24\cdot 2 = 48.$$
\end{example}

\begin{example}
\emph{6 keys on a keyring (reflections identical).}
$$\frac{(6-1)!}{2} = \frac{120}{2} = 60.$$
\end{example}

\begin{example}
\emph{4 men and 4 women around a round table, alternating.}

Seat the men first: fix one man to kill rotation, then the other 3 in $3! = 6$ ways. That determines the 4 alternating slots for the women, who can be seated in $4! = 24$ ways.
$$6\cdot 24 = 144.$$

The trap is writing $\frac{4!\cdot4!}{8}$ or similar. Fixing a seat is cleaner and harder to get wrong — the rotation was already killed by fixing the man, so the women are then unconstrained.
\end{example}

### Isomorphs

1. 8 people around a round table.
2. 5 people around a round table with 2 specified adjacent.
3. 7 beads on a bracelet (reflections identical).
4. 3 men and 3 women around a round table, alternating.
5. 6 people around a round table with 2 specified NOT adjacent.
6. In how many ways can 7 people sit around a round table, rotations the same?
7. In how many ways can 7 people sit around a round table if two specified people must not be adjacent?
8. In how many ways can 4 men and 4 women sit alternately around a round table?
9. In how many ways can 6 keys be placed on a keyring (rotations and reflections the same)?
10. In how many ways can 8 people sit around a round table with 3 specified people all together?
11. In how many ways can 3 of 9 seats around a circle be chosen with no two adjacent?
12. In how many ways can 5 couples sit around a round table with each couple adjacent?
13. How many distinct necklaces of 7 beads use 7 different colours (rotations and reflections the same)?
14. In how many ways can 10 people sit around a round table if two specified people must sit together?
15. In how many ways can 6 people sit around a round table with a specified person's two neighbours fixed as a given pair?
16. In how many ways can 4 of 10 seats around a circle be chosen with no two adjacent?
17. In how many ways can 3 men and 3 women sit alternately around a round table?
18. How many distinct necklaces of 4 beads use 2 black and 2 white (rotations only)?
19. In how many ways can 9 people sit around a round table in 3 groups of 3, each group together?
20. In how many ways can 6 people sit around a round table if $A$ refuses to sit next to $B$ or $C$?
21. Around a round table of 8, in how many ways can 4 couples sit with no couple adjacent?
22. In how many ways can 12 people sit around a round table with 4 specified people together in a block?
23. In how many ways can 5 people sit around a round table, rotations the same but reflections distinct?
24. How many distinct ways can 6 differently-coloured beads form a bracelet?
25. In how many ways can 8 people sit around a round table with two specified people diametrically opposite?
26. How many ways to seat $6$ people around a round table?
27. How many ways to seat $4$ couples around a round table with couples together?
28. In how many ways can $5$ keys be arranged on a keyring (rotations and flips identical)?
29. How many ways to seat $7$ people around a table if two specific people must be adjacent?
30. Seat $3$ men and $3$ women around a round table alternating. How many ways?

**Confusable with.** *Counting Under Group Action (Burnside)*. Rotations of *distinct* objects give equal fibres, so plain division works. Identical objects break it, and only Burnside repairs it.

---

## Lattice Paths and the Word Bijection

\begin{trigger}
Moving on a grid, only right and up. "How many paths from $(0,0)$ to $(m,n)$." A staircase. Any monotone route.
\end{trigger}

### Theory

\begin{theorem}[Lattice paths]
The number of paths from $(0,0)$ to $(m,n)$ using only unit steps right and up is
$$\binom{m+n}{m} = \binom{m+n}{n}.$$
\end{theorem}

\begin{proof}
A path is determined by its sequence of steps, a word in $\{R,U\}$. Any such path has exactly $m$ R's (to advance $m$ in $x$) and $n$ U's, so it is a word of length $m+n$ with $m$ R's.

Conversely every such word traces a valid path. The correspondence is a bijection, so the count is the number of such words, which by division by symmetry is $\binom{m+n}{m}$.
\end{proof}

**The general lesson, which is the real content of the archetype:** a path *is* a word. Once you see that, path problems become subset problems and every tool in combinations applies.

\begin{corollary}[Paths through a checkpoint]
The number of paths from $A$ to $C$ through $B$ is (paths $A\to B$)$\times$(paths $B\to C$).
\end{corollary}

\begin{proof}
A path through $B$ splits uniquely into its $A\to B$ portion and its $B\to C$ portion, and any pair of such portions concatenates to a path through $B$. This is a bijection with the product set; apply the multiplication principle.
\end{proof}

\begin{corollary}[Paths avoiding a point]
$$\#\{A \to C \text{ avoiding } B\} = \#\{A\to C\} - \#\{A\to C\text{ through } B\}.$$
\end{corollary}

\begin{proof}
Complementary counting on the set of all $A\to C$ paths.
\end{proof}

For several forbidden points, the "through" sets overlap and you need inclusion–exclusion — inclusion–exclusion again.

### Worked examples

\begin{example}
\emph{Paths from $(0,0)$ to $(4,3)$?}
$$\binom{7}{3} = 35.$$
\end{example}

\begin{example}
\emph{Paths from $(0,0)$ to $(5,5)$ through $(2,3)$?}
$$\binom{5}{2} \cdot \binom{5}{3} = 10\cdot 10 = 100.$$
(Here $(0,0)\to(2,3)$ is $\binom{5}{2} = 10$, and $(2,3)\to(5,5)$ requires 3 R's and 2 U's, giving $\binom{5}{2} = 10$.)
\end{example}

\begin{example}
\emph{Paths from $(0,0)$ to $(5,5)$ avoiding $(2,2)$?}

Total: $\binom{10}{5} = 252$. Through $(2,2)$: $\binom{4}{2}\cdot\binom{6}{2} = 6\cdot 15 = 90$.
$$252 - 90 = 162.$$
\end{example}

\begin{example}
\emph{How many paths from $(0,0)$ to $(4,4)$ never go above the line $y=x$?}

This is the Catalan number $C_4 = \frac{1}{5}\binom{8}{4} = 14$, and the formula is worth proving rather than quoting.

Beyond AMC 10's core, but worth seeing the reflection proof once: bad paths (those touching $y = x+1$) are in bijection with paths to $(3,5)$, obtained by reflecting the portion after the first touch. So the count is $\binom{8}{4} - \binom{8}{3} = 70-56 = 14$ \checkmark

A bijection turned an intractable constraint into a subtraction. That is bijection's whole thesis, and it is worth showing a strong student even though the contest rarely demands it.
\end{example}

\begin{theorem}[Catalan numbers]
The number of lattice paths from $(0,0)$ to $(n,n)$ using unit right and up steps that never rise above the line $y=x$ is
$$C_n = \frac{1}{n+1}\binom{2n}{n}.$$
\end{theorem}

\begin{proof}
The reflection principle, made exact.

There are $\binom{2n}{n}$ paths in total. Call a path \emph{bad} if it ever goes strictly above $y=x$ — equivalently, if it touches the line $y = x+1$.

Take a bad path and let $T$ be the first lattice point at which it touches $y=x+1$. Reflect the portion of the path \emph{after} $T$ in the line $y=x+1$: the reflection sends a right step to an up step and vice versa, so the image is still a lattice path. The endpoint $(n,n)$ reflects to $(n-1,\,n+1)$, since reflecting $(u,v)$ in $y=x+1$ gives $(v-1,\,u+1)$.

This is a bijection from bad paths to \emph{all} paths from $(0,0)$ to $(n-1,n+1)$. It is injective because the reflection is invertible, and surjective because every path to $(n-1,n+1)$ must cross $y=x+1$ — its endpoint lies above the line — so reflecting after its first touch returns a bad path to $(n,n)$.

A path to $(n-1,n+1)$ takes $2n$ steps of which $n-1$ are right, so there are $\binom{2n}{n-1}$ of them. Hence
$$C_n = \binom{2n}{n} - \binom{2n}{n-1}.$$
Finally, $\dfrac{\binom{2n}{n-1}}{\binom{2n}{n}} = \dfrac{n!\,n!}{(n-1)!\,(n+1)!} = \dfrac{n}{n+1}$, so
$$C_n = \binom{2n}{n}\left(1 - \frac{n}{n+1}\right) = \frac{1}{n+1}\binom{2n}{n}. \qedhere$$
\end{proof}

**The $\frac{1}{n+1}$ is not a fudge factor** — it is what is left after subtracting the reflected paths, and the reflection is the only idea in the proof. Catalan numbers also count balanced bracket strings, triangulations of a polygon, and binary trees, all by bijection with these paths; the Bijection archetype is the reason one proof does all four.


### Isomorphs

1. Paths from $(0,0)$ to $(3,5)$.
2. Paths from $(0,0)$ to $(6,6)$ through $(3,3)$.
3. Paths from $(0,0)$ to $(4,4)$ avoiding $(1,1)$.
4. Paths from $(0,0)$ to $(5,4)$ avoiding both $(2,2)$ and $(3,3)$. (Inclusion–exclusion.)
5. How many arrangements of 3 R's and 4 U's? How is this the same question as (1)?
6. How many lattice paths go from $(0,0)$ to $(7,5)$ using unit right and up steps?
7. How many such paths pass through $(3,2)$?
8. How many paths from $(0,0)$ to $(6,6)$ avoid the point $(3,3)$?
9. How many paths from $(0,0)$ to $(8,8)$ never rise above the line $y=x$?
10. How many paths from $(0,0)$ to $(5,5)$ pass through neither $(1,4)$ nor $(4,1)$?
11. How many distinguishable arrangements has the word $LEVEL$?
12. How many paths from $(0,0)$ to $(4,4)$ have three consecutive $R$ steps somewhere?
13. How many paths from $(0,0)$ to $(3,3,3)$ in 3-D use unit steps in the three axis directions?
14. How many paths from $(0,0)$ to $(3,3)$ never go above $y=x$?
15. How many paths from $(0,0)$ to $(6,4)$ take their first step upward?
16. In how many ways can one walk from $(0,0)$ to $(5,5)$ using R, U and diagonal steps $(1,1)$?
17. How many paths from $(0,0)$ to $(10,10)$ stay strictly below $y=x$ after the first step?
18. How many arrangements of $AAABBBCCC$ are there?
19. How many paths from $(0,0)$ to $(7,7)$ pass through $(2,5)$ but not $(5,2)$?
20. How many binary strings of length 12 have exactly 5 ones?
21. How many shortest paths run along the edges of a $3\times3\times3$ box from one corner to the opposite corner?
22. How many arrangements of $MISSISSIPPI$ are there?
23. How many lattice paths from $(0,0)$ to $(6,6)$ touch the diagonal only at the endpoints?
24. How many paths from $(0,0)$ to $(5,5)$ have their first step right and last step up?
25. How many paths from $(0,0)$ to $(4,4)$ pass through exactly one of $(2,1)$ and $(1,2)$?
26. How many arrangements of the letters $BOOKKEEPER$ are there?
27. How many shortest lattice paths from $(0,0)$ to $(4,3)$?
28. How many shortest paths from $(0,0)$ to $(5,5)$ avoiding the point $(2,2)$?
29. How many paths from $(0,0)$ to $(6,6)$ stay weakly below the diagonal $y=x$?
30. How many shortest paths from $(0,0)$ to $(3,3)$ pass through $(1,2)$?
31. How many arrangements of the word LEVEL?

**Confusable with.** *Combinations and Selection*. It *is* combinations — a path is a subset of step-positions. If a student sees these as different archetypes, they have not yet understood either.

---

## Pascal's Identity and the Hockey Stick

\begin{trigger}
A sum of binomial coefficients. Pascal's triangle. $\binom{n}{k}$ appearing with a recursive structure. Diagonal sums.
\end{trigger}

### Theory

\begin{theorem}[Pascal's Identity]
$$\binom{n}{k} = \binom{n-1}{k-1}+\binom{n-1}{k}.$$
\end{theorem}

\begin{proof}
Count the $k$-subsets of $\{1,2,\dots,n\}$ by splitting on whether they contain the element $n$ — a partition, so the addition principle applies.

\emph{Contains $n$:} the other $k-1$ elements come from $\{1,\dots,n-1\}$: $\binom{n-1}{k-1}$ ways.

\emph{Omits $n$:} all $k$ elements come from $\{1,\dots,n-1\}$: $\binom{n-1}{k}$ ways.

The cases are disjoint and exhaustive, so the total is their sum.
\end{proof}

Notice what we did *not* do: expand factorials. The identity is a statement about a choice, and the proof is that choice. This is the model for every identity in this section.

\begin{theorem}[Hockey Stick]
For $0\le r\le n$,
$$\sum_{i=r}^{n}\binom{i}{r} = \binom{n+1}{r+1}.$$
\end{theorem}

\begin{proof}
Count the $(r+1)$-subsets of $\{1,2,\dots,n+1\}$, partitioned by their \textbf{largest element}.

If the largest element is $i+1$ (which ranges over $r+1,\dots,n+1$), the remaining $r$ elements are chosen from $\{1,\dots,i\}$, giving $\binom{i}{r}$ ways.

These cases are disjoint (a set has one largest element) and exhaustive. Summing over $i = r,\dots,n$ gives $\sum_{i=r}^n \binom{i}{r}$, which must equal the total $\binom{n+1}{r+1}$.
\end{proof}

**"Partition by the largest element" is the move.** It is worth naming, because it is the answer to a whole family of sum identities and a student who has it will re-derive the hockey stick in ten seconds rather than memorizing which index shifts.

\begin{corollary}[Sum of the first $n$ integers, again]
$$1+2+\cdots+n = \sum_{i=1}^{n}\binom{i}{1} = \binom{n+1}{2} = \frac{n(n+1)}{2}.$$
\end{corollary}

\begin{proof}
Hockey Stick at $r=1$ gives $\sum_{i=1}^{n}\binom{i}{1} = \binom{n+1}{2}$. Now $\binom{i}{1} = i$, so the left side is $1+2+\cdots+n$; and $\binom{n+1}{2} = \frac{(n+1)n}{2}$ by the definition of the binomial coefficient.
\end{proof}

So arithmetic series's formula is the hockey stick at $r=1$. Likewise $\sum \binom{i}{2} = \binom{n+1}{3}$ sums the triangular numbers. The chapters are one subject.

\begin{theorem}[Vandermonde]
$$\sum_{j=0}^{k}\binom{m}{j}\binom{n}{k-j} = \binom{m+n}{k}.$$
\end{theorem}

\begin{proof}
Count $k$-subsets of a set with $m$ red and $n$ blue elements, partitioned by the number $j$ of red elements chosen: $\binom{m}{j}$ ways for the reds, $\binom{n}{k-j}$ for the blues, independently.
\end{proof}

\begin{corollary}
$$\sum_{j=0}^{n}\binom{n}{j}^2 = \binom{2n}{n}.$$
\end{corollary}

\begin{proof}
Vandermonde with $m=n$, $k=n$, then use $\binom{n}{n-j} = \binom{n}{j}$.
\end{proof}

### Worked examples

\begin{example}
\emph{Compute $\binom{3}{0}+\binom{4}{1}+\binom{5}{2}+\binom{6}{3}$.}

Not a hockey stick — the \emph{lower} index varies too. Just evaluate: $1+4+10+20 = 35$. (And $35 = \binom{7}{3}$, which is Vandermonde-ish, but here direct evaluation is faster. Not every binomial sum has a slick identity; recognizing that is also a skill.)
\end{example}

\begin{example}
\emph{Compute $\binom{2}{2}+\binom{3}{2}+\binom{4}{2}+\cdots+\binom{10}{2}$.}

Hockey stick with $r=2$, $n=10$:
$$\binom{11}{3} = 165.$$
Check by brute force: $1+3+6+10+15+21+28+36+45 = 165$ \checkmark
\end{example}

\begin{example}
\emph{Compute $\sum_{k=0}^{5}\binom{5}{k}^2$.}

By the corollary, $\binom{10}{5} = 252$. Check: $1+25+100+100+25+1 = 252$ \checkmark
\end{example}

\begin{example}
\emph{In Pascal's triangle, find the sum of the entries in row 10, and the alternating sum.}

Sum: $2^{10} = 1024$ (combinations).
Alternating sum: $\sum_k (-1)^k\binom{10}{k} = (1-1)^{10} = 0$ (the binomial theorem).

The alternating sum vanishing is exactly the fact that powered the inclusion–exclusion proof in inclusion–exclusion. It says the even-size subsets and odd-size subsets of a non-empty set are equinumerous — which has a lovely bijective proof: toggle the membership of element 1.
\end{example}

### Isomorphs

1. Compute $\binom{3}{3}+\binom{4}{3}+\cdots+\binom{9}{3}$.
2. Compute $\sum_{k=0}^{6}\binom{6}{k}^2$.
3. Use Pascal's identity to show $\binom{n}{k}$ is an integer, by induction.
4. Compute $\sum_{i=1}^{20} i$ using the hockey stick.
5. Simplify $\binom{10}{3}+\binom{10}{4}$.
6. Prove $\sum_{k=0}^{n}k\binom{n}{k} = n2^{n-1}$ by a committee-with-chair argument.
7. Evaluate $\sum_{k=3}^{10}\binom{k}{3}$.
8. Evaluate $\sum_{k=0}^{8}\binom{k}{2}$.
9. Evaluate $\sum_{k=2}^{12}\binom{k}{2}$.
10. Show $\binom{20}{9}+\binom{20}{10}$ equals a single binomial coefficient. Which?
11. Evaluate $\sum_{k=1}^{9} k$ using the hockey stick.
12. Evaluate $\sum_{k=1}^{8}\binom{k+2}{3}$.
13. How many triples $1\le a<b<c\le 12$ are there? Express as a hockey-stick sum over $c$.
14. Evaluate $\sum_{k=0}^{6}\binom{6}{k}$.
15. Evaluate $\sum_{k=0}^{6}(-1)^k\binom{6}{k}$.
16. Evaluate $\sum_{k=0}^{10}\binom{10}{k}^2$.
17. Evaluate $\sum_{k=0}^{5}\binom{5}{k}\binom{7}{3-k}$ (terms with $3-k<0$ are zero).
18. Evaluate $\sum_{k=0}^{8} k\binom{8}{k}$.
19. How many lattice paths from $(0,0)$ to $(4,4)$ pass through exactly one of the points on the anti-diagonal $x+y=4$? (Every path does -- explain why the count is $\binom{8}{4}$.)
20. Evaluate $\sum_{k=4}^{9}\binom{k}{4}$.
21. Prove $\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k}$ by a committee argument, then use it to compute $\binom{15}{4}$ from row 14.
22. Evaluate $\sum_{k=0}^{7}\binom{7}{k} 2^k$.
23. In Pascal's triangle, what is the sum of the entries in row 12?
24. What is the sum of the squares of the entries in row 8 of Pascal's triangle?
25. Evaluate $\sum_{k=2}^{10}\binom{k}{2}\big/\binom{11}{3}$.
26. How many subsets of $\{1,\dots,10\}$ have size at most 3?
27. Compute $\displaystyle\sum_{k=3}^{8}\binom{k}{3}$.
28. Evaluate $\binom{10}{4}+\binom{10}{5}$.
29. Compute $\displaystyle\sum_{k=0}^{6}\binom{k+2}{2}$.
30. Find $\displaystyle\sum_{k=2}^{10}\binom{k}{2}$.
31. Evaluate $\binom{20}{0}+\binom{20}{1}+\cdots+\binom{20}{20}$.

**Confusable with.** *The Binomial Theorem and Coefficient Extraction*. The binomial *theorem* expands a power; these identities relate coefficients. Both are $\binom{n}{k}$, different questions.

---

## The Binomial Theorem and Coefficient Extraction

\begin{trigger}
"Find the coefficient of $x^5$ in $(2x-3)^8$." An expansion. A constant term. A sum like $\sum\binom{n}{k}$.
\end{trigger}

### Theory

\begin{theorem}[Binomial Theorem]
$$(x+y)^n = \sum_{k=0}^{n}\binom{n}{k} x^k y^{n-k}.$$
\end{theorem}

\begin{proof}
Expand the product $(x+y)(x+y)\cdots(x+y)$ ($n$ factors) by the distributive law, without collecting terms. Each term of the expansion is formed by choosing either $x$ or $y$ from each factor, so the terms correspond bijectively to the $2^n$ words in $\{x,y\}^n$.

A word contributes $x^ky^{n-k}$ exactly when it selects $x$ from precisely $k$ of the factors. The number of such words is the number of $k$-element subsets of the factors, i.e. $\binom{n}{k}$ (combinations).

Collecting, the coefficient of $x^ky^{n-k}$ is $\binom{n}{k}$.
\end{proof}

**The binomial theorem is a counting theorem.** $\binom{n}{k}$ appears not by accident but because expanding a product *is* choosing one term from each factor — which is the multiplication principle. A student who sees this will never wonder why combinations show up in algebra.

\begin{corollary}
$\sum_k \binom{n}{k} = 2^n$, and $\sum_k(-1)^k\binom{n}{k} = 0$ for $n \ge 1$.
\end{corollary}

\begin{proof}
Both are the binomial theorem evaluated at a point. Put $x=y=1$: the left side is $2^n$ and the right is $\sum_k\binom{n}{k}$. Put $x=-1$, $y=1$: the left side is $0^n = 0$ (here $n \ge 1$ is needed, since $0^0 = 1$), and the right is $\sum_k\binom{n}{k}(-1)^k$.
\end{proof}

**Substitution is the technique.** Any identity of the form "sum of binomial coefficients with weights" is probably the binomial theorem evaluated somewhere. Try $x = 1, -1, 2$.

\begin{theorem}[General term]
The term containing $x^k$ in $(ax^p + bx^q)^n$ is
$$\binom{n}{j} (ax^p)^j(bx^q)^{n-j}, \qquad\text{where } pj + q(n-j) = k.$$
\end{theorem}

\begin{proof}
The binomial theorem gives the $j$-th term as $\binom{n}{j} (ax^p)^j (bx^q)^{n-j}$, whose $x$-exponent is $pj+q(n-j)$. Solve for $j$; if the solution is not an integer in $[0,n]$, the coefficient is 0.
\end{proof}

**Solve for the index first.** Do not expand. The single equation $pj+q(n-j)=k$ tells you which term to compute, and then you compute exactly one term.

\begin{theorem}[Multinomial]
$$(x_1+\cdots+x_r)^n = \sum_{\substack{k_1+\cdots+k_r = n \\ k_i \ge 0}}\frac{n!}{k_1!\cdots k_r!}x_1^{k_1}\cdots x_r^{k_r},$$
and the number of distinct terms is $\binom{n+r-1}{r-1}$.
\end{theorem}

\begin{proof}
As before, each term of the raw expansion chooses one $x_i$ from each of the $n$ factors — a word of length $n$ over an $r$-letter alphabet. The words yielding $x_1^{k_1}\cdots x_r^{k_r}$ are exactly those using letter $i$ precisely $k_i$ times, and there are $\frac{n!}{\prod k_i!}$ of them by division by symmetry.

The number of distinct monomials is the number of solutions to $\sum k_i = n$, which is stars and bars.
\end{proof}

### Worked examples

\begin{example}
\emph{Coefficient of $x^3$ in $(2x+1)^5$.}
$$\binom{5}{3} (2x)^3(1)^2 = 10\cdot 8x^3 = 80x^3.$$
Coefficient: 80.
\end{example}

\begin{example}
\emph{Coefficient of $x^5$ in $(2x-3)^8$.}
$$\binom{8}{5}(2x)^5(-3)^3 = 56\cdot 32x^5\cdot(-27) = -48384x^5.$$
Coefficient: $-48384$.
\end{example}

\begin{example}
\emph{Constant term of $\left(x + \frac{1}{x}\right)^{10}$.}

The general term is $\binom{10}{j}x^j\left(\frac{1}{x}\right)^{10-j} = \binom{10}{j}x^{2j-10}$. Constant requires $2j-10 = 0$, so $j=5$:
$$\binom{10}{5} = 252.$$
\end{example}

\begin{example}
\emph{Constant term of $\left(x^2 - \frac{2}{x}\right)^{9}$.}

General term: $\binom{9}{j} (x^2)^j\left(-\frac{2}{x}\right)^{9-j} = \binom{9}{j}(-2)^{9-j}x^{2j-(9-j)} = \binom{9}{j}(-2)^{9-j}x^{3j-9}$.

Constant: $3j = 9$, so $j=3$:
$$\binom{9}{3}(-2)^6 = 84\cdot 64 = 5376.$$
\end{example}

### Isomorphs

1. Coefficient of $x^4$ in $(3x+2)^6$.
2. Coefficient of $x^2$ in $(x-2)^7$.
3. Constant term of $\left(x+\frac{2}{x}\right)^8$.
4. Constant term of $\left(x^3 - \frac{1}{x}\right)^{8}$.
5. Compute $\sum_{k=0}^{n}\binom{n}{k} 2^k$ in closed form.
6. Coefficient of $x^2y^3z$ in $(x+y+z)^6$.
7. Find the coefficient of $x^5$ in $(1+x)^{12}$.
8. Find the coefficient of $x^4$ in $(2+3x)^7$.
9. Find the coefficient of $x^6$ in $\left(x^2+\frac{1}{x}\right)^9$.
10. Find the constant term in $\left(x-\frac{2}{x}\right)^{10}$.
11. Find the coefficient of $x^3y^4$ in $(x+y)^7$.
12. Find the coefficient of $x^2y^3z^4$ in $(x+y+z)^9$.
13. Find the sum of the coefficients of $(3x-2)^8$.
14. Find the coefficient of $x^{10}$ in $(1+x)^{10}(1+x)^{10}$.
15. Find the coefficient of $x^4$ in $(1+x+x^2)^5$.
16. Find the coefficient of $x^7$ in $(1-2x)^{11}$.
17. Find the constant term in $\left(2x^2-\frac{1}{x}\right)^{12}$.
18. Find the sum of the coefficients of the odd powers of $x$ in $(1+x)^9$.
19. Find the coefficient of $x^5$ in $(1+x)^3(1+x)^4(1+x)^5$.
20. Find the coefficient of $x^3$ in $\frac{1}{(1-x)^4}$ (as a power series).
21. Find the coefficient of $x^8$ in $(x^2+2)^7$.
22. Find the coefficient of $x^6$ in $(1+x^2+x^4)^4$.
23. Find the coefficient of $x^{12}$ in $\left(x^3+\frac{1}{x^2}\right)^9$.
24. Find the sum of all coefficients of $(x+2y)^6$.
25. Find the coefficient of $x^4$ in $(1+2x)^5(1-x)^4$.
26. Find the middle coefficient of $(2x-3)^6$.
27. Find the coefficient of $x^3$ in $(2x+1)^5$.
28. Find the constant term of $\left(x+\dfrac{2}{x}\right)^6$.
29. What is the sum of the coefficients of $(3x-2)^4$?
30. Find the coefficient of $x^2y^3$ in $(x+y)^5$.
31. Find the coefficient of $x^4$ in $(1+x)^4(1+x)^6$? i.e. in $(1+x)^{10}$.

**Confusable with.** *Combinations and Selection*. $\binom{n}{k}$ appears in both, and for the same reason — expanding a product is making a choice. If you find that surprising, reread the proof.

---

## Probability as Ratio (Uniform Sample Space)

\begin{trigger}
"What is the probability," with a finite, symmetric, equally likely sample space. Dice, coins, cards, random selection.
\end{trigger}

### Theory

\begin{definition}
A \emph{uniform} probability space on a finite set $\Omega$ assigns each outcome probability $\frac{1}{|\Omega|}$. For $E \subseteq \Omega$,
$$\mathbb{P}(E) = \frac{|E|}{|\Omega|}.$$
\end{definition}

\begin{theorem}[Basic properties]
$0\le\mathbb{P}(E)\le1$; $\mathbb{P}(\Omega)=1$; and for disjoint $E,F$, $\mathbb{P}(E\cup F) = \mathbb{P}(E)+\mathbb{P}(F)$.
\end{theorem}

\begin{proof}
All three are the addition principle divided by $|\Omega|$.
\end{proof}

So **uniform probability is counting with a denominator**, and every archetype the multiplication principle through the binomial theorem applies unchanged. That is the entire content of this archetype, and it is worth saying plainly, because students treat probability as a separate subject and it is not.

**The one real skill: choosing $\Omega$ so that outcomes are equally likely.** This is where probability problems are won and lost.

\begin{proposition}[The classic error]
For two dice, the sample space of \emph{sums} $\{2,3,\dots,12\}$ is not uniform, but the space of ordered pairs $\{(a,b) : 1\le a,b\le 6\}$ is.
\end{proposition}

\begin{proof}
A sum of 2 arises from one ordered pair, a sum of 7 from six. If sums were equally likely, both would have probability $\frac{1}{11}$; but by symmetry of the physical dice each of the 36 ordered pairs is equally likely, giving $\mathbb{P}(2) = \frac{1}{36}\ne\frac{6}{36} = \mathbb{P}(7)$.
\end{proof}

**Rule of thumb: keep the objects distinguishable, even when the problem says they're identical.** Two identical dice are still two dice; treating them as unordered produces a non-uniform space and a wrong answer. Distinguish them (colour them mentally), count ordered outcomes, and the space is uniform.

### Worked examples

\begin{example}
\emph{Two dice. Probability the sum is 7?}

$\Omega$ = ordered pairs, $|\Omega| = 36$. Favourable: $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$ — six.
$$\frac{6}{36} = \frac{1}{6}.$$
\end{example}

\begin{example}
\emph{Two dice. Probability the sum is 8?}

Favourable: $(2,6),(3,5),(4,4),(5,3),(6,2)$ — five.
$$\frac{5}{36}.$$
Note $(4,4)$ contributes once while $(3,5)$ and $(5,3)$ are two distinct outcomes. Students who count unordered pairs get $\frac{3}{21}$ and are wrong twice over.
\end{example}

\begin{example}
\emph{Five cards from a deck. Probability of a flush (all one suit, not counting straight flushes separately)?}
$$\frac{4\binom{13}{5}}{\binom{52}{5}} = \frac{4\cdot 1287}{2598960} = \frac{5148}{2598960} = \frac{33}{16660}.$$
\end{example}

\begin{example}
\emph{Three balls drawn without replacement from an urn with 5 red and 3 blue. Probability exactly 2 red?}
$$\frac{\binom{5}{2}\binom{3}{1}}{\binom{8}{3}} = \frac{10\cdot 3}{56} = \frac{30}{56} = \frac{15}{28}.$$
\end{example}

### Isomorphs

1. Two dice. Probability the sum is 9?
2. Two dice. Probability the sum is even?
3. Five cards. Probability all are hearts?
4. From 5 red and 4 blue balls, draw 3. Probability exactly 1 blue?
5. Three dice. Probability all show different values?
6. Two dice are rolled. What is the probability the sum is 7?
7. A 3-element subset of $\{1,\dots,10\}$ is chosen at random. Probability its sum is even?
8. Five letters go randomly into five addressed envelopes. Probability none is correct?
9. Three dice are rolled. Probability all three faces differ?
10. Probability a 5-card hand contains exactly two aces?
11. A fair coin is flipped 6 times. Probability of exactly 3 heads?
12. Four people are seated at random in a row. Probability a specified person is first?
13. Two distinct numbers are chosen from $\{1,\dots,15\}$. Probability they are consecutive?
14. Two dice are rolled. Probability the product is even?
15. Three of ten chairs in a row are chosen at random. Probability no two are adjacent?
16. Four dice are rolled. Probability the maximum is exactly 6?
17. The letters $A,A,B,B$ are arranged at random. Probability the first letter is $A$?
18. Six numbers are drawn from $\{1,\dots,49\}$. Probability that 1 is among them?
19. Two dice are rolled. Probability the first exceeds the second?
20. Four balls are placed at random into 3 boxes. Probability all land in the same box?
21. Three numbers are drawn from $\{1,\dots,20\}$. Probability their sum is divisible by 3?
22. Six people sit at random in a row. Probability two specified people are adjacent?
23. Probability a 5-card hand is all spades?
24. Three dice are rolled. Probability the sum is 10?
25. A fair coin is flipped 5 times. Probability every head precedes every tail?
26. Two dice are rolled. Find the probability the sum is $7$.
27. A card is drawn from $52$. Find the probability it is a face card or a heart.
28. From $\{1,\dots,20\}$, one number is chosen. Probability it is prime?
29. Three coins are flipped. Probability of exactly two heads?
30. A committee of $3$ is chosen from $4$ boys and $5$ girls. Probability all girls?

**Confusable with.** *Conditional Probability*. If information is given that restricts the sample space ("given that at least one is a 6"), you are conditioning, and the denominator changes.

---

## Conditional Probability

\begin{trigger}
"Given that," "if we know that," a two-stage experiment where the first stage affects the second. Drawing without replacement.
\end{trigger}

### Theory

\begin{definition}
For $\mathbb{P}(B)>0$,
$$\mathbb{P}(A\mid B) = \frac{\mathbb{P}(A\cap B)}{\mathbb{P}(B)}.$$
\end{definition}

\begin{proposition}[Why this is the right definition]
In a uniform space, $\mathbb{P}(A\mid B) = \frac{|A\cap B|}{|B|}$.
\end{proposition}

\begin{proof}
$\frac{\mathbb{P}(A\cap B)}{\mathbb{P}(B)} = \frac{|A\cap B|/|\Omega|}{|B|/|\Omega|} = \frac{|A\cap B|}{|B|}$.
\end{proof}

So conditioning is **restricting the sample space to $B$ and recounting**. That is the intuition to give a student: it is not a new formula, it is the old formula with a smaller universe.

\begin{theorem}[Multiplication rule]
$$\mathbb{P}(A\cap B) = \mathbb{P}(B)\,\mathbb{P}(A\mid B).$$
\end{theorem}

\begin{proof}
Rearrange the definition.
\end{proof}

\begin{theorem}[Law of total probability]
If $B_1,\dots,B_k$ partition $\Omega$, each with positive probability, then
$$\mathbb{P}(A) = \sum_{i=1}^{k}\mathbb{P}(B_i)\mathbb{P}(A\mid B_i).$$
\end{theorem}

\begin{proof}
The sets $A\cap B_i$ are pairwise disjoint with union $A$, so $\mathbb{P}(A) = \sum_i \mathbb{P}(A\cap B_i)$ by the addition rule. Apply the multiplication rule to each term.
\end{proof}

\begin{theorem}[Bayes]
$$\mathbb{P}(B\mid A) = \frac{\mathbb{P}(A\mid B)\,\mathbb{P}(B)}{\mathbb{P}(A)}.$$
\end{theorem}

\begin{proof}
Both $\mathbb{P}(A\mid B)\mathbb{P}(B)$ and $\mathbb{P}(B\mid A)\mathbb{P}(A)$ equal $\mathbb{P}(A\cap B)$ by the multiplication rule; equate and divide by $\mathbb{P}(A)$.
\end{proof}

**The universal trap: $\mathbb{P}(A\mid B)\ne \mathbb{P}(B\mid A)$.** These differ by the factor $\mathbb{P}(B)/\mathbb{P}(A)$, which is rarely 1. Bayes is precisely the bookkeeping that converts one into the other, and the reason it feels counterintuitive is that people's intuition silently assumes the factor is 1.

### Worked examples

\begin{example}
\emph{Two cards drawn without replacement. Probability both are aces?}
$$\mathbb{P}(\text{1st ace})\cdot\mathbb{P}(\text{2nd ace}\mid\text{1st ace}) = \frac{4}{52}\cdot\frac{3}{51} = \frac{12}{2652} = \frac{1}{221}.$$
\end{example}

\begin{example}
\emph{Two dice. Given that the sum is 7, probability one die shows 3?}

Restrict the sample space to the 6 outcomes summing to 7. Of those, $(3,4)$ and $(4,3)$ show a 3.
$$\frac{2}{6} = \frac{1}{3}.$$
\end{example}

\begin{example}
\emph{An urn has 3 red, 2 blue. Two balls drawn without replacement. Given the first is red, probability the second is blue?}

After removing one red, 2 red and 2 blue remain.
$$\frac{2}{4} = \frac{1}{2}.$$
\end{example}

\begin{example}[A Bayes problem worth doing slowly]
\emph{A test for a disease is 99\% accurate in both directions. 1 person in 1000 has the disease. Given a positive test, what is the probability of having it?}

Let $D$ = has disease, $+$ = tests positive.
$$\mathbb{P}(D) = 0.001,\quad \mathbb{P}(+\mid D) = 0.99,\quad \mathbb{P}(+\mid D^c) = 0.01.$$

Total probability: $\mathbb{P}(+) = (0.001)(0.99)+(0.999)(0.01) = 0.00099+0.00999 = 0.01098$.

$$\mathbb{P}(D\mid +) = \frac{0.00099}{0.01098} \approx 0.0902.$$

About 9\% — not 99\%. The reason is that healthy people vastly outnumber sick ones, so even a 1\% false-positive rate produces ten times more false positives than there are true positives. This is the most important applied fact in the whole chapter, and it is worth making sure a student \emph{feels} why before moving on.
\end{example}

### Isomorphs

1. Two cards without replacement. Probability both are hearts?
2. Two dice. Given the sum is 8, probability one shows 5?
3. Urn with 4 red, 3 blue. Two drawn. Given first is blue, probability second is blue?
4. 2\% of a population has a condition; a test is 95\% accurate both ways. Probability of the condition given a positive test?
5. Three cards drawn without replacement. Probability all are face cards?
6. Two dice are rolled. Given the sum is even, what is the probability both are even?
7. Two dice are rolled. Given at least one shows 6, probability the sum is 9?
8. Two dice are rolled. Given the first is 4, probability the sum exceeds 7?
9. A family has two children. Given at least one is a boy, probability both are boys?
10. A family has two children. Given the elder is a boy, probability both are boys?
11. Three dice are rolled. Given all faces differ, probability the sum is 10?
12. A card is drawn from a deck. Given it is a face card, probability it is a king?
13. Two cards are drawn without replacement. Given the first is an ace, probability the second is too?
14. A bag has 3 red and 5 blue. Two are drawn without replacement. Given the first is red, probability the second is red?
15. Two dice are rolled. Given the product is 12, probability one die shows 2?
16. Three fair coins are flipped. Given at least two are heads, probability all three are?
17. Two dice are rolled. Given the sum is 8, probability the dice show the same?
18. A test is 99\% accurate for a disease affecting 1 in 1000. Given a positive test, probability of disease?
19. Two dice are rolled. Given the sum is at least 10, probability at least one is 6?
20. Three dice are rolled. Given the sum is 5, probability a 3 appears?
21. A bag has 4 white and 6 black. Three are drawn. Given the first two are white, probability the third is white?
22. Two dice are rolled. Given the two faces differ, probability the sum is 7?
23. A random 3-subset of $\{1,\dots,10\}$ is chosen. Given it contains 1, probability it contains 2?
24. Four fair coins are flipped. Given the first is heads, probability of exactly two heads overall?
25. Two dice are rolled. Given at least one shows an odd number, probability the sum is odd?
26. Two dice; given the sum is even, find the probability both are even.
27. A family has two children; given at least one is a boy, probability both are boys?
28. From a deck, two cards drawn without replacement. $P(\text{2nd is ace}\mid\text{1st is ace})$?
29. A test is $90\%$ accurate; disease prevalence $1\%$. Given a positive test, probability of disease (nearest percent)? Use $\frac{.9\cdot.01}{.9\cdot.01+.1\cdot.99}$.
30. Given a roll of two dice sums to $8$, probability a $5$ appears?

**Confusable with.** *Independence and "At Least One"*. Independence means the conditioning does nothing: $\mathbb{P}(A\mid B)=\mathbb{P}(A)$. Drawing *with* replacement is independent; *without* replacement is not.

---

## Independence and "At Least One"

\begin{trigger}
Repeated independent trials. "With replacement." Coin flips. "At least one success in $n$ tries."
\end{trigger}

### Theory

\begin{definition}
Events $A,B$ are \emph{independent} if $\mathbb{P}(A\cap B) = \mathbb{P}(A)\mathbb{P}(B)$.
\end{definition}

\begin{proposition}
If $\mathbb{P}(B)>0$, then $A,B$ are independent iff $\mathbb{P}(A\mid B) = \mathbb{P}(A)$.
\end{proposition}

\begin{proof}
$\mathbb{P}(A\mid B) = \frac{\mathbb{P}(A\cap B)}{\mathbb{P}(B)}$, which equals $\mathbb{P}(A)$ iff $\mathbb{P}(A\cap B) = \mathbb{P}(A)\mathbb{P}(B)$.
\end{proof}

Independence is *defined* by the product rule and *characterized* by "knowing $B$ tells you nothing about $A$." The second is the intuition; the first is what you check.

\begin{theorem}[At least one]
For $n$ independent events each of probability $p$,
$$\mathbb{P}(\text{at least one occurs}) = 1-(1-p)^n.$$
\end{theorem}

\begin{proof}
Complementary counting: the complement is that all $n$ fail. Independence of the events implies independence of their complements, so the probability of all failing is $(1-p)^n$.
\end{proof}

\begin{theorem}[Binomial distribution]
In $n$ independent trials each succeeding with probability $p$,
$$\mathbb{P}(\text{exactly } k \text{ successes}) = \binom{n}{k} p^k(1-p)^{n-k}.$$
\end{theorem}

\begin{proof}
Fix which $k$ trials succeed — $\binom{n}{k}$ choices. For each such pattern, the probability of that exact sequence is $p^k(1-p)^{n-k}$ by independence. The patterns are disjoint events, so add: $\binom{n}{k}$ identical terms.
\end{proof}

The $\binom{n}{k}$ is there because the successes could be *anywhere*; the $p^k(1-p)^{n-k}$ is one specific pattern. Students who omit the binomial coefficient have computed the probability of one particular sequence, which is a different (and much smaller) question.

**Warning: pairwise independence is weaker than mutual independence.** Flip two coins; let $A$ = first is heads, $B$ = second is heads, $C$ = the flips match. Any two of these are independent, but $\mathbb{P}(A\cap B\cap C) = \frac{1}{4} \ne \frac{1}{8}$. Beyond AMC 10, but a good inoculation against sloppy reasoning.

### Worked examples

\begin{example}
\emph{Flip a fair coin 5 times. Probability of at least one head?}
$$1 - \left(\frac{1}{2}\right)^5 = \frac{31}{32}.$$
\end{example}

\begin{example}
\emph{Flip a fair coin 5 times. Probability of exactly 3 heads?}
$$\binom{5}{3}\left(\frac{1}{2}\right)^5 = \frac{10}{32} = \frac{5}{16}.$$
\end{example}

\begin{example}
\emph{Roll a die 4 times. Probability of at least one 6?}
$$1-\left(\frac{5}{6}\right)^4 = 1 - \frac{625}{1296} = \frac{671}{1296}.$$
\end{example}

\begin{example}
\emph{A basketball player makes 70\% of free throws. Probability of exactly 4 out of 6?}
$$\binom{6}{4}(0.7)^4(0.3)^2 = 15\cdot 0.2401\cdot 0.09 = 0.3241\ldots \approx 0.324.$$
\end{example}

### Isomorphs

1. Flip a fair coin 6 times. Probability of at least one tail?
2. Flip a fair coin 6 times. Probability of exactly 4 heads?
3. Roll a die 3 times. Probability of at least one odd?
4. A player makes 80\% of shots. Probability of exactly 3 of 5?
5. Probability that in 10 flips, the number of heads is at least 8?
6. A fair coin is flipped 6 times. Probability of at least one head?
7. Four dice are rolled. Probability of at least one 6?
8. A player hits a target with probability $\frac{1}{3}$ each shot, independently. Probability of at least one hit in 4 shots?
9. Two independent events have probabilities $\frac{1}{3}$ and $\frac{1}{4}$. Probability at least one occurs?
10. A coin is flipped until the first head. Probability more than 3 flips are needed?
11. Five dice are rolled. Probability at least two show the same?
12. Three independent switches each close with probability $\frac{1}{2}$. Probability at least one is closed?
13. Two dice are rolled twice. Probability of at least one 7-sum?
14. A bag has 2 red of 5 balls. Three draws with replacement. Probability of at least one red?
15. A bag has 2 red of 5 balls. Three draws \emph{without} replacement. Probability of at least one red?
16. A student guesses on 5 true/false questions. Probability of at least 3 correct?
17. Events $A$, $B$ are independent with $P(A)=0.6$, $P(B)=0.5$. Find $P(A\cup B)$.
18. Six dice are rolled. Probability every face value appears?
19. A fair coin is flipped 10 times. Probability of at least one run $HH$?
20. Three cards are drawn with replacement. Probability at least one is a spade?
21. Two dice are rolled. Let $A$ be 'the first die is even' and $B$ be 'the sum is 7'. Compute $P(A)$, $P(B)$ and $P(A\cap B)$, and decide whether $A$ and $B$ are independent.
22. A machine has 3 parts failing independently with probability $0.1$. Probability at least one fails?
23. Eight dice are rolled. Probability at least one shows 1 or 2?
24. A coin lands heads with probability $p$. For which $p$ is 'at least one head in 2 flips' equal to $\frac{3}{4}$?
25. Two dice are rolled. Probability of at least one 6 \emph{or} a sum of 4?
26. A coin is flipped $5$ times. Probability of at least one head?
27. Probability of rolling at least one $6$ in four rolls of a die?
28. Two independent events have $P(A)=0.3,P(B)=0.4$. Find $P(A\cup B)$.
29. A basketball player makes $80\%$ of free throws. Probability of making all of $3$?
30. Probability that at least one of two dice shows an even number?

**Confusable with.** *Conditional Probability*. With replacement $\Rightarrow$ independent $\Rightarrow$ *Independence and "At Least One"*. Without replacement $\Rightarrow$ conditional $\Rightarrow$ conditional probability. This single distinction resolves most probability confusion at this level.

---

## Expected Value and Linearity

\begin{trigger}
"Expected number of," "average value," "on average how many." A sum of many small random contributions.
\end{trigger}

### Theory

\begin{definition}
For a random variable $X$ on a finite space,
$$\mathbb{E}[X] = \sum_{\omega\in\Omega}\mathbb{P}(\omega)X(\omega) = \sum_{x}x\cdot\mathbb{P}(X=x).$$
\end{definition}

\begin{theorem}[Linearity of Expectation]
For any random variables $X,Y$ on the same space and constants $a,b$,
$$\mathbb{E}[aX+bY] = a\,\mathbb{E}[X]+b\,\mathbb{E}[Y].$$
\textbf{No independence is required.}
\end{theorem}

\begin{proof}
Work from the outcome-wise definition:
$$\mathbb{E}[aX+bY] = \sum_{\omega}\mathbb{P}(\omega)\left(aX(\omega)+bY(\omega)\right) = a\sum_\omega \mathbb{P}(\omega)X(\omega) + b\sum_\omega\mathbb{P}(\omega)Y(\omega) = a\mathbb{E}[X]+b\mathbb{E}[Y].$$
The middle step is just rearranging a finite sum — which is why no independence is needed anywhere.
\end{proof}

**This is the most powerful theorem in the chapter, and the reason is the sentence in bold.** Almost every other rule in probability requires independence. Linearity does not. So even when the variables are hopelessly entangled — and in the good problems they always are — you may still add their expectations.

\begin{definition}[Indicator]
For an event $A$, the indicator $\mathbf{1}_A$ is 1 if $A$ occurs and 0 otherwise.
\end{definition}

\begin{proposition}
$\mathbb{E}[\mathbf 1_A] = \mathbb{P}(A)$.
\end{proposition}

\begin{proof}
$\mathbb{E}[\mathbf 1_A] = 1\cdot\mathbb{P}(A) + 0\cdot\mathbb{P}(A^c) = \mathbb{P}(A)$.
\end{proof}

\begin{corollary}[The indicator method]
If $X$ counts how many of the events $A_1,\dots,A_n$ occur, then $X = \sum_i \mathbf 1_{A_i}$ and
$$\mathbb{E}[X] = \sum_{i=1}^{n}\mathbb{P}(A_i).$$
\end{corollary}

\begin{proof}
Linearity applied to the sum of indicators, then the proposition.
\end{proof}

**This corollary is the archetype.** The recipe: write the quantity as a sum of indicators, compute one probability, multiply by $n$. It converts problems that are impossible by direct enumeration into one line.

\begin{theorem}[Binomial expectation]
For $n$ trials with success probability $p$, the expected number of successes is $np$.
\end{theorem}

\begin{proof}
Let $A_i$ be "trial $i$ succeeds." Then the count is $\sum \mathbf 1_{A_i}$, so its expectation is $\sum_i p = np$. Note that we never needed the trials to be independent — only each to have probability $p$.
\end{proof}

### Worked examples

\begin{example}
\emph{Expected value of one die roll.}
$$\frac{1+2+3+4+5+6}{6} = \frac{21}{6} = 3.5.$$
\end{example}

\begin{example}
\emph{Expected number of heads in 10 flips.}
$$10\cdot\frac{1}{2} = 5.$$
\end{example}

\begin{example}
\emph{Five people randomly receive their own hats back. Expected number who get their own hat?}

Let $A_i$ = person $i$ gets their own hat, so $\mathbb{P}(A_i) = \frac{1}{5}$.
$$\mathbb{E} = \sum_{i=1}^{5}\frac{1}{5} = 1.$$

These events are emphatically \emph{not} independent — if four people have their own hats, so does the fifth. Linearity does not care. The answer is 1 for every $n$, which is a striking and memorable fact.
\end{example}

\begin{example}
\emph{A fair die is rolled 6 times. Expected number of distinct values seen?}

Let $A_v$ = value $v$ appears at least once. By complementary counting, $\mathbb{P}(A_v) = 1-\left(\frac{5}{6}\right)^6$.
$$\mathbb{E} = 6\left(1-\left(\frac{5}{6}\right)^6\right) = 6\left(1 - \frac{15625}{46656}\right) = 6\cdot\frac{31031}{46656} = \frac{31031}{7776}\approx 3.99.$$

Try this by summing over the number of distinct values times its probability and you will be there all day. Indicators reduce it to one line — and note the events $A_v$ are dependent, and again it does not matter.
\end{example}

### Isomorphs

1. Expected number of heads in 20 flips.
2. Expected number of 6's in 12 die rolls.
3. Four people randomly receive hats. Expected number getting their own?
4. Expected number of distinct values in 4 rolls of a die.
5. A random permutation of $\{1,\dots,n\}$. Expected number of fixed points?
6. 10 balls into 10 boxes at random. Expected number of empty boxes?
7. A fair die is rolled. What is the expected value?
8. Two dice are rolled. Expected sum?
9. Five letters go at random into five addressed envelopes. Expected number correct?
10. A fair coin is flipped 20 times. Expected number of (overlapping) $HH$ pairs?
11. A random permutation of $1,\dots,n$. Expected number of fixed points?
12. Three dice are rolled. Expected number of distinct face values shown?
13. A random 5-card hand. Expected number of aces?
14. Balls numbered 1--10; three drawn without replacement. Expected sum?
15. A fair die is rolled until a 6 appears. Expected number of rolls?
16. A coin with $P(H)=\frac{1}{3}$ is flipped 9 times. Expected number of heads?
17. $n$ people randomly swap hats. Expected number who recover their own?
18. A random permutation of $1,\dots,6$. Expected number of positions $i$ with $p_i>i$?
19. Two dice are rolled. Expected value of the larger face (ties count once)?
20. A random subset of $\{1,\dots,10\}$. Expected size?
21. A random subset of $\{1,\dots,10\}$. Expected sum of its elements?
22. 20 people are each late with probability $\frac{1}{10}$, independently. Expected number late?
23. A fair coin is flipped 5 times. Expected number of maximal runs?
24. Cards are dealt from a shuffled deck. Expected position of the first ace?
25. A random permutation of $1,\dots,5$. Expected number of $i$ with $p_i=i$ or $p_i=i+1$?
26. Roll a die; if it shows 6, roll again and add. Expected total?
27. Find the expected value of the sum of two dice.
28. A fair die is rolled; you win \$$2$ per pip. Expected winnings (dollars)?
29. $5$ people randomly grab from $5$ labeled hats. Expected number who get their own?
30. A coin is flipped until the first head. Expected number of flips?
31. Find the expected number of distinct values showing when two dice are rolled.

**Confusable with.** *Probability as Ratio (Uniform Sample Space)*. Expected value is an *average*, not a probability. It need not be an outcome — 3.5 is not a face of a die, and a family cannot have 2.3 children.

---

## Geometric Probability

\begin{trigger}
A continuous sample space. "A point is chosen at random in a square." "Two people arrive at random times." Any probability whose answer is an area ratio.
\end{trigger}

### Theory

\begin{definition}
For a uniform distribution on a region $R$ (of finite positive measure), and $E \subseteq R$,
$$\mathbb{P}(E) = \frac{\text{measure}(E)}{\text{measure}(R)},$$
where measure is length in 1D, area in 2D, volume in 3D.
\end{definition}

This is probability as ratio with counting replaced by measuring. The addition rule survives (disjoint regions have additive areas), so the entire counting toolkit transfers.

**The method:**

1. Identify the free parameters; make them coordinates.
2. Draw the sample space as a region — usually a square or a cube.
3. Draw the event as a subregion; the constraints are almost always lines.
4. Take the area ratio, using coordinate geometry or elementary geometry.

**The universal trap** is that the two random quantities are almost always *independent uniform*, which is what makes the sample space a square. If they are not, the region is not uniform and area ratios are wrong.

\begin{theorem}[The meeting problem]
Two people arrive independently and uniformly at random during a time interval of length $T$, and each waits $w$ minutes. The probability they meet is
$$1 - \left(\frac{T-w}{T}\right)^2.$$
\end{theorem}

\begin{proof}
Let $x,y$ be the arrival times; the sample space is the square $[0,T]^2$ with area $T^2$, uniform by independence.

They meet iff $|x-y| \le w$. The complement is $|x-y|>w$, which is the union of two congruent right triangles with legs $T-w$ (the corners above $y = x+w$ and below $y = x-w$). Their total area is $2\cdot\frac{(T-w)^2}{2} = (T-w)^2$.

So $\mathbb{P}(\text{meet}) = 1 - \frac{(T-w)^2}{T^2}$.
\end{proof}

### Worked examples

\begin{example}
\emph{Two people arrive independently at random between 1:00 and 2:00, each waiting 15 minutes. Probability they meet?}

$T=60$, $w=15$:
$$1 - \left(\frac{45}{60}\right)^2 = 1-\frac{9}{16} = \frac{7}{16}.$$
\end{example}

\begin{example}
\emph{A point is chosen at random in the unit square. Probability it is within $\frac{1}{2}$ of the center?}

The favourable region is a disc of radius $\frac{1}{2}$ centred at $\left(\frac{1}{2},\frac{1}{2}\right)$, which is inscribed in the square, so entirely inside.
$$\frac{\pi(1/2)^2}{1} = \frac{\pi}{4}.$$
\end{example}

\begin{example}
\emph{Break a stick of length 1 at a uniformly random point. Probability the longer piece is at least twice the shorter?}

Break at $x\in[0,1]$. The longer is at least twice the shorter iff $x \le \frac{1}{3}$ or $x\ge\frac{2}{3}$.
$$\frac{1}{3}+\frac{1}{3} = \frac{2}{3}.$$
\end{example}

\begin{example}
\emph{Two numbers $x,y$ are chosen independently and uniformly from $[0,1]$. Probability that $x+y\le 1$ and $xy \le \frac{3}{16}$?}

Sample space: unit square, area 1. The region $x+y\le1$ is the lower triangle, area $\frac{1}{2}$. Within it we must remove where $xy>\frac{3}{16}$.

The hyperbola $xy = \frac{3}{16}$ meets $x+y=1$ where $x(1-x) = \frac{3}{16}$, i.e. $16x^2-16x+3=0$, giving $x = \frac{1}{4}, \frac{3}{4}$.

The area between the line and the hyperbola for $x\in\left[\frac{1}{4},\frac{3}{4}\right]$:
$$\int_{1/4}^{3/4}\left[(1-x) - \frac{3}{16x}\right]dx = \left[x - \frac{x^2}{2} - \frac{3}{16}\ln x\right]_{1/4}^{3/4} = \frac{1}{4} - \frac{3}{16}\ln 3.$$

So the answer is $\frac{1}{2} - \frac{1}{4}+\frac{3}{16}\ln 3 = \frac{1}{4}+\frac{3}{16}\ln 3 \approx 0.456$.

Well past AMC 10 (calculus), and included to mark the boundary: when the constraint curve is not a line, the contest will not ask. \textbf{If your geometric probability problem needs an integral, you have misread it} — look for the linear formulation you missed.
\end{example}

### Isomorphs

1. Two people arrive at random in an hour, each waiting 20 minutes. Probability they meet?
2. A point is chosen at random in a unit square. Probability it is closer to the center than to any edge? (Hard.)
3. Break a stick at random. Probability the shorter piece is less than $\frac{1}{4}$?
4. $x,y$ chosen uniformly from $[0,1]$. Probability $x+y\le 1$?
5. $x,y$ uniform on $[0,1]$. Probability $|x-y|\le\frac{1}{3}$?
6. A point in a unit square. Probability it is within $\frac{1}{4}$ of a side?
7. Two numbers are chosen independently and uniformly from $[0,1]$. Probability their sum is less than 1?
8. Two numbers from $[0,1]$. Probability they differ by less than $\frac{1}{3}$?
9. A stick of length 1 is broken at a uniform random point. Expected length of the longer piece?
10. Two points are chosen uniformly on a stick of length 1, cutting it into three. Probability the pieces form a triangle?
11. Two people each arrive at a uniform time in a one-hour window and wait 15 minutes. Probability they meet?
12. Two numbers from $[0,1]$. Probability $|x-y|>\frac{1}{2}$?
13. A point is chosen uniformly in $[0,1]^2$. Probability $y>x^2$?
14. A point is chosen uniformly in $[0,1]^2$. Probability $y>2x$?
15. Three numbers from $[0,1]$. Probability the largest exceeds $\frac{1}{2}$?
16. Three numbers from $[0,1]$. Probability all lie in $\left[\frac{1}{4},\frac{3}{4}\right]$?
17. Two numbers from $[0,2]$. Probability their sum exceeds 3?
18. A point is chosen uniformly on a segment of length 12. Probability it is more than 3 from both ends?
19. $x$ from $[0,1]$ and $y$ from $[0,2]$, independently. Probability $y<2x$?
20. Two numbers from $[0,1]$. Probability $\max(x,y)<\frac{3}{4}$?
21. Two numbers from $[0,1]$. Probability $\min(x,y)>\frac{1}{3}$?
22. A point is chosen uniformly in $[0,1]^2$. Probability $x+2y<1$?
23. A stick of length 1 is broken at two uniform points. Probability the longest piece exceeds $\frac{1}{2}$?
24. A point is chosen uniformly in a $3\times4$ rectangle. Probability it lies within 1 of the boundary?
25. Two numbers from $[0,6]$. Probability both exceed 4?
26. $x,y$ uniform on $[0,1]$. Probability $x+y<\frac{1}{2}$?
27. A point is chosen at random in a unit square. Find the probability it lies within $\frac{1}{2}$ of some corner.
28. Two numbers chosen in $[0,1]$. Probability their sum is less than $1$?
29. A stick of length $1$ is broken at a random point. Expected length of the longer piece?
30. Two people arrive at random in $[0,60]$ min, each waits $10$ min. Probability they meet?
31. A point in $[0,1]^2$: probability that $y>x^2$.

**Confusable with.** *Probability as Ratio (Uniform Sample Space)*. Finite outcomes $\Rightarrow$ count. Continuous $\Rightarrow$ measure. The logic is identical; only the measuring instrument changes.

---

## Recursion and State Counting

\begin{trigger}
"How many ways to climb $n$ stairs." A process with steps where the count for $n$ depends on smaller cases. Tilings. Strings avoiding a pattern. A frog jumping.
\end{trigger}

### Theory

The method:

1. Define $a_n$ precisely — *what*, exactly, does it count?
2. Find a recurrence by conditioning on the **last decision**.
3. Get base cases right by hand.
4. Iterate.

\begin{theorem}[Stair-climbing]
The number $a_n$ of ways to climb $n$ stairs taking steps of size 1 or 2 satisfies
$$a_n = a_{n-1}+a_{n-2}, \qquad a_1 = 1,\; a_2 = 2,$$
so $a_n = F_{n+1}$ in the convention $F_1=F_2=1$.
\end{theorem}

\begin{proof}
Partition the climbs of $n$ stairs by the size of the \textbf{last} step — disjoint and exhaustive, so the addition principle applies.

If the last step is a 1, the preceding steps form an arbitrary climb of $n-1$ stairs: $a_{n-1}$ ways. If the last step is a 2, they form a climb of $n-2$: $a_{n-2}$ ways.

The correspondence is bijective in each case (delete the last step; conversely append it), so $a_n = a_{n-1}+a_{n-2}$. Base cases by inspection: $a_1 = 1$ (just "1"), $a_2 = 2$ ("1,1" and "2").
\end{proof}

\begin{theorem}[Non-consecutive subsets, recursively]
The number $b_n$ of subsets of $\{1,\dots,n\}$ with no two consecutive elements satisfies $b_n = b_{n-1}+b_{n-2}$, with $b_0=1$, $b_1 = 2$; hence $b_n = F_{n+2}$.
\end{theorem}

\begin{proof}
Condition on whether $n\in S$. If not, $S$ is any valid subset of $\{1,\dots,n-1\}$: $b_{n-1}$. If so, then $n-1\notin S$ and the rest is any valid subset of $\{1,\dots,n-2\}$: $b_{n-2}$. Disjoint and exhaustive.

Base: $b_0 = 1$ (the empty set), $b_1 = 2$ ($\varnothing, \{1\}$).
\end{proof}

So casework's casework sum and this recursion count the same thing — which gives the identity $\sum_k \binom{n-k+1}{k} = F_{n+2}$ for free. **Two archetypes, one set, one identity.** That is what the chapter is for.

**Where students go wrong: base cases.** The recurrence is usually easy and the base cases usually wrong. Compute $a_1$ and $a_2$ by explicit enumeration, then verify $a_3$ both by the recurrence and by hand. If they disagree, your recurrence or your base is wrong, and you have found out cheaply.

### Worked examples

\begin{example}
\emph{How many ways to climb 10 stairs with steps of 1 or 2?}
$$1,2,3,5,8,13,21,34,55,89.$$
So $a_{10} = 89$.
\end{example}

\begin{example}
\emph{How many binary strings of length 10 have no two consecutive 1's?}

Condition on the last character. If 0, the first 9 are any valid string: $c_9$. If 1, the previous must be 0 and the first 8 are any valid string: $c_8$. So $c_n = c_{n-1}+c_{n-2}$ with $c_1 = 2$, $c_2 = 3$.
$$2,3,5,8,13,21,34,55,89,144.$$
$c_{10} = 144$.
\end{example}

\begin{example}
\emph{How many ways to tile a $2\times n$ rectangle with $1\times 2$ dominoes?}

Condition on the right edge. A vertical domino leaves $2\times(n-1)$; two horizontal dominoes stacked leave $2\times(n-2)$. Those are the only possibilities, so $t_n = t_{n-1}+t_{n-2}$, with $t_1 = 1$, $t_2 = 2$.

$t_{10} = 89$. Same sequence as the stairs — because the problems are isomorphic, which is bijection's point.
\end{example}

\begin{example}
\emph{A frog starts at 0 and jumps $+1$ or $+2$ each move. How many ways to reach 6 without landing on 3?}

Two clean routes.

\emph{Route 1 (complementary):} total ways to reach 6 is $a_6 = 13$. Ways through 3: (ways to reach 3) $\times$ (ways from 3 to 6) $= a_3\cdot a_3 = 3\cdot 3 = 9$. So $13-9 = 4$.

\emph{Route 2 (direct recursion with a hole):} let $d_n$ count paths to $n$ avoiding 3. Then $d_0=1$, $d_1 = 1$, $d_2 = 2$, $d_3 = 0$ (forbidden), $d_4 = d_3+d_2 = 2$, $d_5 = d_4+d_3 = 2$, $d_6 = d_5+d_4 = 4$ \checkmark

Two methods, same answer. This is the check that makes recursion trustworthy.
\end{example}

### Isomorphs

1. Ways to climb 8 stairs with steps of 1 or 2?
2. Binary strings of length 8 with no two consecutive 1's?
3. Ways to tile a $2\times 6$ rectangle with dominoes?
4. Ways to climb 8 stairs with steps of 1, 2, or 3?
5. A frog jumps $+1$ or $+2$ from 0 to 8 without landing on 4. How many ways?
6. Subsets of $\{1,\dots,10\}$ with no two consecutive elements. (Compare your casework answer.)
7. How many binary strings of length 10 contain no two consecutive 1s?
8. In how many ways can a $2\times10$ strip be tiled by $1\times2$ dominoes?
9. How many binary strings of length 10 avoid the block $111$?
10. A $1\times n$ strip is tiled with squares of 2 colours and dominoes of 2 colours. How many tilings of length 6?
11. A staircase of 12 steps is climbed 1 or 2 steps at a time. How many ways?
12. A staircase of 10 steps is climbed 1, 2 or 3 steps at a time. How many ways?
13. How many subsets of $\{1,\dots,12\}$ contain no two consecutive integers?
14. How many subsets of 12 people seated \emph{around a circle} contain no two neighbours?
15. How many derangements of 7 objects are there?
16. A bug walks on the vertices of a square, each step to an adjacent vertex. How many 8-step walks start and end at the same vertex?
17. Define $a_1=1$, $a_2=3$, $a_n=a_{n-1}+a_{n-2}$. Find $a_{10}$.
18. How many ways can 10 be written as an ordered sum of 1s and 2s?
19. How many ways can 8 be written as an ordered sum of odd positive integers?
20. How many $n$-digit strings over $\{0,\dots,9\}$ have no two consecutive equal digits, for $n=5$?
21. How many ways can a product of 6 factors be parenthesised?
22. How many binary strings of length 9 have no three consecutive 0s?
23. A $2\times n$ strip is tiled by vertical dominoes, pairs of horizontal dominoes, or $2\times2$ squares. How many tilings for $n=7$?
24. Define $b_1=2$ and $b_{n+1}=2b_n+1$. Find $b_8$.
25. How many subsets of $\{1,\dots,9\}$ contain no two consecutive integers?
26. A frog starts at 0 and jumps $+1$ or $+2$ until reaching 10. How many paths visit 7?
27. How many binary strings of length $8$ have no two consecutive $1$s?
28. A frog climbs $10$ steps taking $1$ or $2$ at a time. How many ways?
29. How many ways to tile a $2\times10$ board with dominoes?
30. How many subsets of $\{1,\dots,10\}$ contain no two consecutive integers?
31. How many ternary strings of length $5$ have no two consecutive equal digits?

**Confusable with.** *Casework on a Pivot Variable*. Casework splits a problem into finitely many *unrelated* cases; recursion splits it into *smaller copies of itself*. If the subproblem looks like the original, recurse.

---

## Bijection and Symmetry

\begin{trigger}
A count that looks impossible. A problem with a hidden pairing. "Show that the number of X equals the number of Y." Any question whose answer is suspiciously exactly half.
\end{trigger}

### Theory

\begin{theorem}[Bijection Principle]
If a bijection $A\to B$ exists, $|A|=|B|$.
\end{theorem}

\begin{proof}
Given in the foundations chapter.
\end{proof}

The theorem is a triviality; the archetype is the *habit* of asking "what is this set secretly the same as?" Everything below is an instance.

\begin{theorem}[Involutions and parity]
If $f: A\to A$ satisfies $f\circ f = \mathrm{id}$, then $A$ is partitioned into fixed points and 2-element orbits. Hence
$$|A| \equiv \#\{\text{fixed points}\}\pmod 2.$$
\end{theorem}

\begin{proof}
The relation $x \sim f(x)$ has classes $\{x, f(x)\}$, which are singletons exactly when $f(x)=x$ and otherwise have size 2 (they cannot be larger since $f(f(x))=x$). These classes partition $A$, so $|A|$ = (number of fixed points) + 2(number of 2-orbits).
\end{proof}

This is how divisor counting proved $d(n)$ is odd iff $n$ is a square: the involution is $m\mapsto n/m$, whose only fixed point is $\sqrt{n}$.

\begin{theorem}[Even and odd subsets]
For $n\ge1$, a set with $n$ elements has equally many even-sized and odd-sized subsets, namely $2^{n-1}$ each.
\end{theorem}

\begin{proof}
Define $f(S) = S \mathbin{\Delta} \{1\}$, where $A \mathbin{\Delta} B$ denotes the \emph{symmetric difference} — the elements in exactly one of $A$ and $B$. Concretely $f$ toggles the membership of the element 1: it removes 1 from $S$ if it is there, and inserts it if it is not. Then $f$ is an involution, it maps even-sized subsets to odd-sized ones and vice versa (the size changes by exactly 1), and it has no fixed points. So it is a bijection between the two families, which are therefore equinumerous. Since they partition the $2^n$ subsets, each has $2^{n-1}$.
\end{proof}

Compare the algebraic proof: $\sum_k(-1)^k\binom{n}{k} = (1-1)^n = 0$. Same fact. The bijection *explains*; the algebra *verifies*. Show a student both, in that order.

\begin{proposition}[Symmetry arguments]
If a problem is invariant under a symmetry exchanging outcomes $A$ and $B$, then $\mathbb{P}(A)=\mathbb{P}(B)$.
\end{proposition}

\begin{proof}
The symmetry is a measure-preserving bijection carrying the event $A$ onto $B$.
\end{proof}

Used well, this is devastating: "Two players alternate; what is the probability the first wins?" often collapses to $\frac{1}{2}$ by symmetry with no computation at all.

### Worked examples

\begin{example}
\emph{Show the number of subsets of $\{1,\dots,10\}$ with an even number of elements equals the number with an odd number.}

Toggle element 1. Involution, no fixed points, flips parity. So the families biject: $2^9 = 512$ each.
\end{example}

\begin{example}
\emph{Two players alternately flip a fair coin; the first to get heads wins. Probability the first player wins?}

Not $\frac{1}{2}$ — the symmetry is broken because player 1 moves first. Condition on the first flip:
$$p = \frac{1}{2} + \frac{1}{2}\left(1-p\right) \implies p = \frac{2}{3}.$$
(With probability $\frac{1}{2}$ player 1 wins immediately; otherwise the roles swap and player 1 becomes the "second" player, winning with probability $1-p$.)

Included as a warning: \textbf{check that the symmetry is real before invoking it.} A plausible-looking symmetry that doesn't exist is worse than no idea at all.
\end{example}

\begin{example}
\emph{In how many ways can 8 rooks be placed on a chessboard so that no two attack each other?}

A placement is exactly a bijection from rows to columns — one rook per row, one per column. So the count is the number of permutations of 8 elements:
$$8! = 40320.$$
The bijection is the entire solution.
\end{example}

\begin{example}
\emph{$2n$ people are randomly paired. Probability that two specified people are paired together?}

By symmetry, person A is equally likely to be paired with each of the other $2n-1$ people. So the probability is $\frac{1}{2n-1}$.

For $2n=10$: $\frac{1}{9}$. Compare the brute-force route — counting perfect matchings, $(2n-1)!! = 945$ of them, and those pairing A with B, $(2n-3)!! = 105$ — giving $\frac{105}{945} = \frac{1}{9}$ \checkmark Symmetry did in one line what enumeration did in five.
\end{example}

### Isomorphs

1. Subsets of $\{1,\dots,8\}$ with an even number of elements — how many?
2. In how many ways can 6 non-attacking rooks be placed on a $6\times6$ board?
3. 8 people randomly paired. Probability two specified people are paired?
4. Two players alternate rolling a die; first to roll a 6 wins. Probability the first player wins?
5. Show that the number of binary strings of length $n$ with an even number of 1's is $2^{n-1}$.
6. How many subsets of $\{1,\dots,10\}$ have even size?
7. Show the number of subsets of $\{1,\dots,n\}$ of even size equals that of odd size, for $n\ge1$. What is the common value?
8. Two dice are rolled. Show $P(\text{first}>\text{second}) = P(\text{second}>\text{first})$ and find the common value.
9. How many lattice paths from $(0,0)$ to $(n,n)$ lie weakly below the diagonal? Express via the total.
10. In a random permutation of $1,\dots,n$, what is $P(1$ precedes $2)$?
11. How many binary strings of length 11 have more 1s than 0s?
12. How many 5-card hands have more red cards than black?
13. Evaluate $\sum_{k=0}^{n}\binom{n}{k}$ two ways for $n=9$, one by symmetry $\binom{n}{k}=\binom{n}{n-k}$.
14. How many ways can 8 people be split into two labelled teams of 4? And into two \emph{unlabelled} teams?
15. Show $\sum_{k=0}^{2n}(-1)^k\binom{2n}{k}=0$ for $n\ge1$ by a sign-reversing involution. Value at $n=4$?
16. A fair coin is flipped $2n$ times. Show $P(\#H > \#T) = P(\#T > \#H)$ and compute both for $n=5$.
17. In how many ways can 10 be written as an ordered sum of exactly 4 positive integers?
18. How many functions $f:\{1,\dots,5\}\to\{1,\dots,5\}$ satisfy $f(f(x))=x$? (Involutions.)
19. How many subsets of $\{1,\dots,12\}$ contain more elements from $\{1,\dots,6\}$ than from $\{7,\dots,12\}$?
20. How many 3-subsets $\{a,b,c\}$ of $\{1,\dots,9\}$ have $a+b+c=15$? Compare with the magic-square count.
21. In a random permutation of $1,\dots,6$, expected number of $i$ with $p_i>i$ --- use the symmetry $p\mapsto$ reverse.
22. How many paths from $(0,0)$ to $(6,6)$ cross the diagonal at least once? Use reflection.
23. How many 4-digit strings over $\{0,\dots,9\}$ read the same forwards and backwards?
24. Show that the number of partitions of $n$ into distinct parts equals the number into odd parts. Verify for $n=6$.
25. How many 6-subsets of $\{1,\dots,12\}$ contain 1 but not 2? And 2 but not 1? Why equal?
26. How many subsets of $\{1,\dots,n\}$ have even size, for $n=8$?
27. In how many ways can you write $10$ as an ordered sum of positive integers (compositions)?
28. How many subsets of a $10$-element set have size exactly $5$?
29. How many ways to choose $3$ numbers from $\{1,\dots,10\}$ with no two consecutive?
30. How many binary strings of length $6$ have an equal number of $0$s and $1$s?

**Confusable with.** Everything. Bijection is not really a separate archetype so much as the technique underneath *Overcounting and Division by Symmetry*, *Stars and Bars*, *Lattice Paths and the Word Bijection*, and *Counting Under Group Action (Burnside)*. It gets its own entry because the *habit* of looking for it must be trained explicitly.

---

## Counting Under Group Action (Burnside)

\begin{trigger}
"How many distinct colorings," where rotations (and maybe reflections) count as the same. Necklaces. Cube faces. A round table with identical objects.
\end{trigger}

### Theory

\begin{definition}
A finite group $G$ \emph{acts} on a finite set $X$ if each $g\in G$ gives a bijection $x\mapsto g\cdot x$ of $X$, with $e\cdot x = x$ and $(gh)\cdot x = g\cdot(h\cdot x)$.

The \emph{orbit} of $x$ is $\mathrm{Orb}(x) = \{g\cdot x : g\in G\}$; the \emph{stabilizer} is $\mathrm{Stab}(x) = \{g \in G : g\cdot x = x\}$. Write $\mathrm{Fix}(g) = \{x\in X: g\cdot x = x\}$.
\end{definition}

Orbits are exactly the classes of "the same up to symmetry." So **counting distinct colorings means counting orbits.**

\begin{lemma}[Orbit–Stabilizer]
$|\mathrm{Orb}(x)|\cdot|\mathrm{Stab}(x)| = |G|$.
\end{lemma}

\begin{proof}
$\mathrm{Stab}(x)$ is a subgroup. Define $\Phi$ from the left cosets of $\mathrm{Stab}(x)$ to $\mathrm{Orb}(x)$ by $\Phi(g\,\mathrm{Stab}(x)) = g\cdot x$.

\emph{Well-defined and injective:} $g\cdot x = h\cdot x \iff h^{-1}g\cdot x = x\iff h^{-1}g\in\mathrm{Stab}(x)\iff g\,\mathrm{Stab}(x) = h\,\mathrm{Stab}(x)$.

\emph{Surjective:} every element of the orbit is $g\cdot x$ for some $g$.

So the cosets biject with the orbit, giving $|\mathrm{Orb}(x)| = [G:\mathrm{Stab}(x)] = |G|/|\mathrm{Stab}(x)|$.
\end{proof}

\begin{theorem}[Burnside's Lemma]
The number of orbits is
$$\frac{1}{|G|}\sum_{g\in G}\left|\mathrm{Fix}(g)\right|.$$
\end{theorem}

\begin{proof}
Double count the set of pairs
$$P = \{(g,x)\in G\times X : g\cdot x = x\}.$$

\emph{Sum over $g$ first:} for each $g$, the $x$'s with $g\cdot x = x$ number $|\mathrm{Fix}(g)|$. So $|P| = \sum_{g\in G}|\mathrm{Fix}(g)|$.

\emph{Sum over $x$ first:} for each $x$, the $g$'s fixing it number $|\mathrm{Stab}(x)|$. So $|P| = \sum_{x\in X}|\mathrm{Stab}(x)|$.

Now apply orbit–stabilizer: $|\mathrm{Stab}(x)| = \frac{|G|}{|\mathrm{Orb}(x)|}$, so
$$|P| = \sum_{x\in X}\frac{|G|}{|\mathrm{Orb}(x)|} = |G|\sum_{\text{orbits } O}\;\sum_{x\in O}\frac{1}{|O|} = |G|\sum_{\text{orbits } O} 1 = |G|\cdot\#\text{orbits},$$
where the middle step groups the $x$'s by orbit and uses that each orbit $O$ contributes $|O|$ terms of $\frac{1}{|O|}$.

Equating the two counts and dividing by $|G|$ gives the lemma.
\end{proof}

**Why the naive division fails, precisely.** If every orbit had size $|G|$ we could just divide by $|G|$ — that is division by symmetry. But symmetric objects have small orbits (large stabilizers), so they are overcounted *less*, and the fibres are unequal. Burnside is the correct average: it weights by fixed points, which is exactly the correction.

The intuition worth giving a student: **Burnside averages the number of things each symmetry leaves alone.**

### Worked examples

\begin{example}
\emph{How many distinct necklaces of 6 beads, each red or blue, up to rotation?}

$G = \mathbb{Z}_6$ (rotations by $0,\dots,5$ positions), $|X| = 2^6 = 64$.

A rotation by $k$ has cycles of length $\frac{6}{\gcd(6,k)}$, and there are $\gcd(6,k)$ of them. A coloring is fixed iff it is constant on each cycle, so $|\mathrm{Fix}(r^k)| = 2^{\gcd(6,k)}$.

$$\begin{aligned}
k=0:\ 2^6 = 64, &\qquad k=1:\ 2^1 = 2, \qquad k=2:\ 2^2 = 4,\\
k=3:\ 2^3 = 8,  &\qquad k=4:\ 2^2 = 4, \qquad k=5:\ 2^1 = 2.
\end{aligned}$$

$$\frac{64+2+4+8+4+2}{6} = \frac{84}{6} = 14.$$

Naive division would give $\frac{64}{6}$, which is not an integer — a loud signal that the fibres are unequal.
\end{example}

\begin{example}
\emph{How many ways to color the faces of a cube with 3 colors, up to rotation?}

The rotation group has 24 elements. Classify them by cycle structure on the 6 faces:

- identity (1 element): fixes all $3^6 = 729$.
- face rotations by $\pm90^\circ$ (6 elements): 3 cycles on faces (2 fixed + one 4-cycle), so $3^3 = 27$ each.
- face rotations by $180^\circ$ (3 elements): 4 cycles (2 fixed + two 2-cycles), so $3^4 = 81$ each.
- vertex rotations by $\pm120^\circ$ (8 elements): 2 cycles of length 3, so $3^2 = 9$ each.
- edge rotations by $180^\circ$ (6 elements): 3 cycles of length 2, so $3^3 = 27$ each.

$$\frac{729 + 6(27)+3(81)+8(9)+6(27)}{24} = \frac{729+162+243+72+162}{24} = \frac{1368}{24} = 57.$$
\end{example}

\begin{example}
\emph{Necklaces of 6 beads, 2 colors, up to rotation \emph{and} reflection (bracelets).}

Now $G = D_6$, $|G| = 12$: the 6 rotations above plus 6 reflections.

Reflections through opposite vertices (3 of them, since 6 is even): each has 2 fixed beads and 2 swapped pairs, so 4 cycles: $2^4 = 16$ each.
Reflections through opposite edge midpoints (3 of them): 3 swapped pairs, so 3 cycles: $2^3 = 8$ each.

$$\frac{84 + 3(16)+3(8)}{12} = \frac{84+48+24}{12} = \frac{156}{12} = 13.$$

So 14 necklaces but only 13 bracelets — exactly one chiral pair merged. That is worth checking by hand as a sanity test, and it is a satisfying thing for a student to verify.
\end{example}

\begin{example}
\emph{A general formula for necklaces.} \emph{Show the number of $n$-bead necklaces with $c$ colors up to rotation is $\frac{1}{n}\sum_{d\mid n}\varphi(d)\,c^{n/d}$.}

Rotation by $k$ has $\gcd(n,k)$ cycles, so fixes $c^{\gcd(n,k)}$ colorings. Thus the count is $\frac{1}{n}\sum_{k=0}^{n-1}c^{\gcd(n,k)}$.

Here $\varphi(d)$ is Euler's totient — the number of integers in $\{1,\dots,d\}$ coprime to $d$ — formally defined in the Number Theory chapter, though the count is all that is needed here.

Group the $k$'s by $d = n/\gcd(n,k)$. The number of $k \in [0,n-1]$ with $\gcd(n,k) = n/d$ is $\varphi(d)$ (these are the $k$ of the form $\frac{n}{d} j$ with $\gcd(j,d)=1$). So the sum becomes $\frac{1}{n}\sum_{d\mid n}\varphi(d)c^{n/d}$.

Check at $n=6,c=2$: $\frac{1}{6}\left(\varphi(1)2^6+\varphi(2)2^3+\varphi(3)2^2+\varphi(6)2^1\right) = \frac{1}{6}(64+8+8+4) = 14$ \checkmark

Euler's totient, from the Chinese Remainder Theorem, appearing in a counting problem. The chapters are one subject.
\end{example}

### Isomorphs

1. Necklaces of 4 beads, 2 colors, up to rotation.
2. Necklaces of 5 beads, 3 colors, up to rotation.
3. Colorings of the faces of a cube with 2 colors, up to rotation.
4. Bracelets of 4 beads, 2 colors (rotation and reflection).
5. Necklaces of 8 beads, 2 colors, up to rotation. (Use the totient formula.)
6. How many necklaces of 6 beads use 2 colours, rotations only?
7. How many necklaces of 5 beads use 3 colours, rotations only?
8. How many bracelets of 6 beads use 2 colours (rotations and reflections)?
9. How many necklaces of 4 beads use 3 colours, rotations only?
10. How many bracelets of 5 beads use 2 colours?
11. How many necklaces of 8 beads use 2 colours, rotations only?
12. In how many ways can the faces of a cube be coloured with 2 colours, rotations the same?
13. In how many ways can the faces of a cube be coloured with 3 colours, rotations the same?
14. In how many ways can the 4 faces of a regular tetrahedron be coloured with 2 colours, rotations the same?
15. How many necklaces of 6 beads use exactly 3 black and 3 white, rotations only?
16. How many distinct ways can a $2\times2$ grid be coloured with 2 colours up to rotation?
17. How many necklaces of 7 beads use 2 colours, rotations only?
18. How many bracelets of 4 beads use 3 colours?
19. How many necklaces of 9 beads use 2 colours, rotations only?
20. How many necklaces of 3 beads use 4 colours, rotations only?
21. How many ways can the 6 faces of a cube be coloured so that all faces are different colours, using 6 colours, rotations the same?
22. How many bracelets of 3 beads use 3 colours?
23. How many necklaces of 4 beads use 2 colours, rotations only?
24. How many distinct ways can the edges of a square be coloured with 2 colours up to rotation?
25. How many necklaces of 12 beads use 2 colours, rotations only?
26. How many distinct ways to color the $4$ vertices of a square with $2$ colors (rotations identical)?
27. How many bracelets of $6$ beads in $2$ colors (rotations only)?
28. Color the faces of a cube with $2$ colors; count distinct under rotation.
29. How many distinct necklaces of $5$ beads in $3$ colors (rotations only)?
30. How many ways to $2$-color a $2\times2$ grid up to $90^\circ$ rotations?

**Confusable with.** *Overcounting and Division by Symmetry*. Divide by $|G|$ only when *no* non-identity symmetry fixes anything. The instant a symmetric coloring exists, plain division is wrong and Burnside is required. A non-integer answer from naive division is the tell.

---

## Pigeonhole

\begin{trigger}
"Show that there must exist," "prove that at least two," "what is the minimum number to guarantee." An existence claim with no construction requested.
\end{trigger}

### Theory

\begin{theorem}[Pigeonhole]
If $n$ objects are placed into $k$ boxes and $n>k$, some box contains at least 2 objects.
\end{theorem}

\begin{proof}
Contrapositive. If every box holds at most 1, then by the addition principle the total is at most $k$, contradicting $n>k$.
\end{proof}

\begin{theorem}[Generalized Pigeonhole]
If $n$ objects go into $k$ boxes, some box contains at least $\left\lceil \frac{n}{k}\right\rceil$ objects.
\end{theorem}

\begin{proof}
Suppose every box held at most $\left\lceil\frac{n}{k}\right\rceil - 1$. Then
$$n \le k\left(\left\lceil\frac{n}{k}\right\rceil - 1\right) < k\cdot \frac{n}{k} = n$$
using $\lceil x\rceil - 1 < x$. So $n<n$, a contradiction.
\end{proof}

\begin{corollary}
Some box contains at most $\left\lfloor \frac{n}{k}\right\rfloor$ objects.
\end{corollary}

\begin{proof}
Suppose every box held at least $\left\lfloor\frac{n}{k}\right\rfloor+1$. Set $r = n - k\left\lfloor\frac{n}{k}\right\rfloor$, so that $n = k\left\lfloor\frac{n}{k}\right\rfloor + r$. Then $0 \le r < k$ directly from the definition of the floor function, since $\left\lfloor\frac{n}{k}\right\rfloor \le \frac{n}{k} < \left\lfloor\frac{n}{k}\right\rfloor + 1$ gives $0 \le n - k\left\lfloor\frac{n}{k}\right\rfloor < k$. Summing over the boxes,
$$n \ \ge\ k\left(\left\lfloor\tfrac{n}{k}\right\rfloor+1\right) = k\left\lfloor\tfrac{n}{k}\right\rfloor + k = n - r + k,$$
so $r \ge k$ — contradicting $r<k$.
\end{proof}

**The whole difficulty is choosing the boxes.** The theorem is trivial; identifying the pigeonholes is the entire problem. Standard box-choices worth having in reserve:

- **Residues mod $n$** — for divisibility claims.
- **Pairs summing to a constant** — for "two of them sum to $S$".
- **Regions of a subdivided figure** — for "two points are close".
- **Possible values of some statistic** — for "two objects share a property".

Note the *shape* of the conclusion: pigeonhole proves existence and tells you nothing about *which*. If a problem asks "find the two", pigeonhole is the wrong tool.

### Worked examples

\begin{example}
\emph{Among any 13 people, two share a birth month.}

Boxes: 12 months. Objects: 13 people. $13>12$.
\end{example}

\begin{example}
\emph{Among any 5 integers, two have the same remainder mod 4.}

Boxes: the 4 residue classes. $5>4$. Consequently their difference is divisible by 4 — which is the form the contest actually asks about.
\end{example}

\begin{example}
\emph{How many socks must you draw from a drawer of 10 red, 10 blue, and 10 green to guarantee a matching pair?}

Boxes: 3 colors. Drawing 4 forces a repeat; drawing 3 might give one of each. Answer: 4.

Note the structure: an upper bound from pigeonhole, and a matching lower bound from an explicit bad example (one of each color). \textbf{"Guarantee" problems always need both halves} — the pigeonhole shows $n$ suffices, the example shows $n-1$ doesn't.
\end{example}

\begin{example}
\emph{Choose any 6 numbers from $\{1,2,\dots,10\}$. Show two of them sum to 11.}

Boxes: the pairs $\{1,10\},\{2,9\},\{3,8\},\{4,7\},\{5,6\}$ — five boxes partitioning the set. Six numbers into five boxes forces two in one box, and those two sum to 11. $\blacksquare$

Choosing \emph{these} boxes is the whole insight, and it comes from reading the target ("sum to 11") and building the boxes to make it automatic. That is the transferable move.
\end{example}

### Isomorphs

1. Among any 8 people, two were born on the same day of the week.
2. How many cards from a standard deck guarantee 3 of the same suit?
3. Choose any 5 numbers from $\{1,\dots,8\}$. Show two sum to 9.
4. Show that among any 6 people, either 3 mutually know each other or 3 mutually don't. (Hard — Ramsey $R(3,3)=6$.)
5. 5 points in a unit square. Show two are within $\frac{\sqrt{2}}{2}$ of each other.
6. Among any 10 integers, show some non-empty subset has a sum divisible by 10. (Hard — use prefix sums as the objects.)
7. How many people are needed to guarantee two share a birth month?
8. From $\{1,\dots,10\}$, how many must be chosen to guarantee two sum to 11?
9. How many socks must be drawn from a drawer of 3 colours to guarantee a matching pair?
10. From $\{1,\dots,100\}$, how many must be chosen to guarantee two are consecutive?
11. Any 5 points in a unit square: show two are within $\frac{\sqrt{2}}{2}$. What are the pigeonholes?
12. From $\{1,\dots,2n\}$, how many must be chosen to guarantee one divides another? (Give the threshold for $n=10$.)
13. How many integers must be chosen to guarantee two are congruent mod 7?
14. In any group of 13 people, at least how many share a birth month?
15. How many cards must be drawn from a deck to guarantee 3 of the same suit?
16. How many cards must be drawn to guarantee 4 of the same rank?
17. In any 6 people, show 3 are mutual friends or 3 mutual strangers. How many edges are forced at one vertex?
18. How many of $\{1,\dots,12\}$ must be chosen to guarantee two differ by exactly 3?
19. Any 7 distinct integers: show two have a difference divisible by 6. Why?
20. How many points must be placed in an equilateral triangle of side 2 to guarantee two within distance 1?
21. From $\{1,\dots,20\}$, how many must be chosen to guarantee two sum to 21?
22. How many people guarantee two share both a birth month and a birth day-of-week?
23. In a sequence of $n^2+1$ distinct reals, what length of monotone subsequence is guaranteed for $n=4$?
24. How many distinct integers from $\{1,\dots,200\}$ must be chosen to guarantee two are coprime?
25. How many must be chosen from $\{1,\dots,50\}$ to guarantee two differ by at most 2?
26. A $3\times7$ grid is 2-coloured. Show some rectangle has all four corners the same colour. How many column-patterns exist?
27. How many integers must be chosen from $\{1,2,\dots,50\}$ to guarantee that two of them differ by exactly $1$? (Consecutive pair.)
28. From $\{1,\dots,10\}$, how many must you pick to guarantee two summing to $11$?
29. What is the minimum number of socks (from $3$ colors) to guarantee a matching pair?
30. How many integers must be chosen from $\{1,\dots,9\}$ to guarantee two with the same remainder modulo $4$?
31. In any set of $5$ points in a unit square, two are within distance $\frac{\sqrt{2}}{2}$. This uses how many sub-squares (pigeonholes)?

**Confusable with.** Nothing, really. Pigeonhole is the only archetype in this chapter that proves *existence without construction*. If a problem says "show there must be" and asks for no number, it is almost certainly this.

---

## Answers to Isomorphs
**The Multiplication Principle and Constrained Slots.** (1) $26\cdot25\cdot24\cdot23\cdot22 = 7893600$. (2) $9\cdot9\cdot8 = 648$. (3) Units odd (5 ways); leading digit avoids 0 and the units digit (8); middle two: 8, 7. $5\cdot8\cdot8\cdot7 = 2240$. (4) $26^2\cdot10^4 = 6760000$. (5) Leading even and non-zero: $\{2,4,6,8\}$, 4 ways; then $9\cdot8\cdot7\cdot6$: $4\cdot 9\cdot8\cdot7\cdot6 = 12096$. (6) $6720$. Fill the \emph{last two} slots first: the pair $\overline{de}$ must be a two-digit multiple of 4 with distinct digits, and only then is the front free — going left to right cannot see the constraint. (7) $154$: divisibility by 25 forces $\overline{cd}\in\{25,50,75\}$ ($00$ repeats), then count the front for each. (8) $\binom{6}{4}^2 4! = 5400$: choose the 4 rows, the 4 columns, then a bijection between them. (9) $6\cdot3^3 = 162$: the first column has $3\cdot2 = 6$ colourings, and each later column has 3 given the one before — the grid is a product \emph{across columns}, not across cells. (10) $1410$: pivot on the peak $b$. (11) $1001$: inclusion--exclusion on the four forbidden values $f(i)=2i$ — note $2i \le 8$ for all $i$, so all four forbiddings bite. (12) $2192$. (13) $82$: the alternating sum of $\overline{abcba}$ is $2a-2b+c$, so $11 \mid 2a-2b+c$. (14) $336$: inclusion--exclusion, $6! - 2\cdot2\cdot5! + 2\cdot2\cdot4!$. (15) $90$. (16) $46800$: the digit sum must be divisible by 3, so choose \emph{which} 6 digits, then order them. (17) $1512$: choose the valley $c$, then two disjoint increasing sets. (18) $732$ — this is the chromatic polynomial of a cycle, $(k-1)^n+(-1)^n(k-1)$ at $k=4,n=6$; a cycle is \emph{not} a plain product, which is the point. (19) $360$. (20) $44$ — the derangement $D_5$. (21) $8400$: fill the two parity-constrained slots first. (22) $68$. (23) $30$. (24) $93$: no slot structure survives, so count directly — the lesson is knowing when the archetype does \emph{not} apply. (25) $\frac{9!}{(3!)^3} = 1680$: choosing which three cards go in each row is a partition of the nine into an ordered triple of 3-sets, and once a row's contents are fixed its internal order is forced by the increasing condition — so the ordering slots contribute a factor of 1, not $3!$. (26) $2296$ --- cases on last digit $0$ vs nonzero even. (27) $36$ --- place the two restricted in the $3$ middle seats. (28) $80$ --- $5\cdot4\cdot4$. (29) $468000$ --- $26\cdot25\cdot10\cdot9\cdot8$. (30) $210$ --- $7\cdot6\cdot5$.

**Complementary Counting.** (1) $10^5 - 9^5 = 100000-59049 = 40951$. (2) $1-\left(\frac{5}{6}\right)^4 = \frac{671}{1296}$. (3) $1 - \frac{1+8}{256} = \frac{247}{256}$. (4) $\binom{10}{3}-\binom{5}{3} = 120-10 = 110$. (5) Complement (none of the three adjacent): arrange the other 3 ($3!=6$), 4 gaps, choose 3 and order: $\binom{4}{3}\cdot3! = 24$; so $6\cdot 24 = 144$ non-adjacent, and $720-144 = 576$; probability $\frac{576}{720} = \frac{4}{5}$. (6) $25487$ --- 8! - D_8. (7) $3367$ --- complement: at most one from each of the 6 pairs, $3^6$. (8) $7056$ --- $6^5 - 6\cdot5\cdot4\cdot3\cdot2$. (9) $3005$ --- $5^5-5!$. (10) $4464$ --- $9000 - 9\cdot9\cdot8\cdot7$. (11) $886656$ --- $\binom{52}{5}-\binom{48}{5}$. (12) $633$ --- $3^6 - 3\cdot2^5$. (13) $175$ --- $\binom{10}{4}-\binom{7}{4}$. (14) $630$ --- $6!$ minus the 90 with none. (15) $107$ --- complement is a tribonacci count -- confusable with Recursion. (16) $1013$ --- $2^{10}-\binom{10}{0}-\binom{10}{1}$. (17) $169$ --- gap method for the complement. (18) $232$ --- $4^4-4!$. (19) $60$ --- parity casework beats complement here -- a deliberate trap. (20) $152$ --- $6^3-4^3$. (21) $15252$ --- $\binom{20}{5}-\binom{10}{5}$. (22) $18$ --- count distinct strings, then complement. (23) $45$ --- $3^4$ minus the 36 surjections. (24) $91$ --- $6^3-5^3$. (25) $91$ --- $\binom{9}{4}-\binom{7}{4}$. (26) $3168$ --- total $9000$ minus those with no $7$. (27) $30240$ --- $8!-2\cdot7!$. (28) $992$ --- total minus all-even subsets. (29) $886656$ --- total minus no-ace. (30) $210$ --- $216-6$.

**Casework on a Pivot Variable.** (1) $a+b+c=6$, $a\ge1$: $\binom{5+2}{2} = 21$; no digit exceeds 9, so $21$. (2) Divisible by 25 means last two digits $\in\{00,25,50,75\}$; distinct digits kills 00. $25$: leading $\in\{1,3,4,6,7,8,9\}$ (7), third digit 7 remaining: $7\cdot7 = 49$. $50$: leading 8 options (1–9 minus 5), third 7: $8\cdot 7 = 56$. $75$: like 25, $7\cdot 7 = 49$. Total $49+56+49 = 154$. (3) For each leading digit $a$ (1–9), count $b$ with $|a-b|\le2$, $b\in[0,9]$: $a=1:4$ ($b=0,1,2,3$); $a=2:5$; $a=3..7:5$ each; $a=8:4$; $a=9:3$. Sum $= 4+5+5+5+5+5+5+4+3 = 41$. (4) $F_{10} = 55$. (5) Pairs with prime sum ($2,3,5,7,11$): count $=15$. (6) $19$ --- pivot on the longest side. (7) $24$ --- pivot on $a$. (8) $64$ --- pivot on the multiset of digits. (9) $49$ --- pivot on exponents of 2 and 5. (10) $49$ --- pivot on the largest coin. (11) $63$ --- pivot on the number of digits. (12) $24$ --- bounded stars and bars, or pivot. (13) $135$ --- pivot on how many even dice. (14) $243$ --- pivot on which digit repeats. (15) $10$ --- pivot on the largest element. (16) $80$ --- pivot on $|a|$. (17) $27$ --- pivot on the exponent pattern. (18) $16$ --- pivot on the first die. (19) $18$ --- pivot on the outer digit. (20) $9$ --- SFFT, or pivot on $a$. (21) $54$ --- pivot on the minimum. (22) $10$ --- squares -- the pivot is the pairing. (23) $8$ --- pivot on the largest. (24) $11$ --- pivot: write $a=3a'$. (25) $244$ --- pivot on the number of digits. (26) $10$ --- sum over $a+b=2,\dots,5$. (27) $3$ --- triangle inequality casework. (28) $16$ --- casework on dimes. (29) $15$ --- divisors pair around $\sqrt{720}\approx26.8$. (30) $9$ --- $19,28,\dots,91$.

**Overcounting and Division by Symmetry.** (1) BOOKKEEPER: 10 letters, B1 O2 K2 E3 P1 R1: $\frac{10!}{2!2!3!} = 151200$. (2) ALABAMA: 7 letters, A4 L1 B1 M1: $\frac{7!}{4!} = 210$. (3) Non-N letters B,A,A,A: $\frac{4!}{3!} = 4$; gaps 5, choose 2: $\binom{5}{2} = 10$; $4\cdot10 = 40$. (4) $\binom{12}{4}\binom{8}{4}\binom{4}{4} = 495\cdot70\cdot1 = 34650$; the three groups are unlabelled, so divide by $3!$: $\frac{34650}{6} = 5775$. (5) $\binom{5}{2} = 10$; it counts lattice paths to $(3,2)$. (6) $34650$ --- $11!/(4!4!2!)$. (7) $83160$ --- $11!/(5!2!2!)$. (8) $12$ --- gap method after dividing. (9) $4$ --- gaps: place the B's, then choose A-gaps. (10) $5775$ --- divide by $3!$ for the unlabelled groups. (11) $27720$ --- sizes differ, so \emph{no} extra division. (12) $5040$ --- $8!/8$. (13) $2520$ --- $7!/2$ -- the reflection is a second division. (14) $57$ --- Burnside -- division by symmetry needs the group, not a single factor. (15) $30$ --- inclusion--exclusion after dividing. (16) $4$ --- Burnside on $C_6$. (17) $20$ --- $6!/(3!3!) = \binom{6}{3}$. (18) $48$ --- glue, then $5!/5$. (19) $3360$ --- $8!/(3!2!)$ -- three $O$'s, two $R$'s. (20) $945$ --- $10!/(2^5 5!)$. (21) $280$ --- $9!/((3!)^3 3!)$. (22) $12$ --- $4!/2!$. (23) $12$ --- $4!/2 = 12$. (24) $35$ --- $\binom{7}{3}$. (25) $30$ --- $5!/(2!2!)$. (26) $34650$ --- $\frac{11!}{4!\,4!\,2!}$. (27) $15$ --- $\frac{6!}{2^3 3!}$. (28) $6$ --- $\frac{4!}{4}$. (29) $24$ --- $(5-1)!$. (30) $1260$ --- $\frac{7!}{2!\,2!}$.

**Combinations and Selection.** (1) $\binom{10}{3} = 120$. (2) $\binom{8}{3}\binom{6}{2} = 56\cdot15 = 840$. (3) $4\binom{13}{5} = 5148$. (4) $\binom{10}{3} = 120$. (5) Two pairs: $\binom{13}{2}$ ranks, $\binom{4}{2}^2$ suits, then $44$ for the fifth card: $78\cdot36\cdot44 = 123552$. (6) $1098240$ --- rank of the pair, then 3 distinct other ranks. (7) $3744$ --- ordered choice of ranks: $13\cdot12$, not $\binom{13}{2}$. (8) $10240$ --- 10 starting ranks. (9) $685464$ --- inclusion--exclusion on missing suits. (10) $126$ --- gap substitution: $\binom{9}{4}$. (11) $4410$ --- pivot on the number of men. (12) $495$ --- $\binom{12}{4}$ -- convexity is automatic. (13) $495$ --- each set of 4 points gives exactly one crossing. (14) $123552$ --- $\binom{13}{2}$ for the pair ranks -- unordered, unlike the full house. (15) $42$ --- sort by residue class. (16) $56$ --- $\binom{8}{5}$. (17) $1260$ --- $\binom{10}{4}\cdot6$. (18) $56$ --- $\binom{8}{3}$. (19) $330$ --- $\binom{11}{4}$. (20) $1317888$ --- $\binom{13}{5} 4^5$. (21) $100$ --- $\binom{5}{2}^2$. (22) $56$ --- $\binom{8}{3}$. (23) $75$ --- casework on the red count. (24) $5005$ --- gap substitution $\binom{n-k+1}{k}$. (25) $10$ --- $\binom{5}{3}$. (26) $210$ --- $\binom{10}{4}$. (27) $90$ --- $\binom{4}{2}\binom{6}{2}$. (28) $54$ --- $\binom{12}{2}-12$. (29) $712842$ --- $\binom{13}{2}\binom{39}{3}$. (30) $56$ --- $\binom{8}{3}$.

**Stars and Bars.** (1) $\binom{14}{2} = 91$. (2) $\binom{14}{3} = 364$. (3) $\binom{7}{2} = 21$. (4) Subtract: $\sum = 10-3 = 7$ free: $\binom{9}{2} = 36$. (5) Total $\binom{12}{2} = 66$. Subtract those with some variable $\ge6$: if $x\ge6$, set $x' = x-6 \ge 0$, giving $x'+y+z = 4$ with $\binom{6}{2} = 15$ solutions; three variables give $3\cdot15 = 45$. No double violation is possible (it would need 12). So $66-45 = 21$. (6) $\binom{12}{2} = 66$. (7) $286$ --- $\binom{10+3}{3}$. (8) $36$ --- substitute $a'=a-1$. (9) $146$ --- inclusion--exclusion on the upper bounds. (10) $1771$ --- add a slack variable. (11) $364$ --- $\binom{14}{3}$. (12) $28$ --- shift each by 2. (13) $49$ --- pivot on $a$. (14) $66$ --- $\binom{10+2}{2}$. (15) $1001$ --- shift by 2 each. (16) $56$ --- shift. (17) $84$ --- $\binom{6+3}{3}$. (18) $27$ --- bounded stars and bars. (19) $91$ --- $\binom{14}{2}$. (20) $66$ --- divide through by 3. (21) $495$ --- $\binom{12}{4}$. (22) $36$ --- pivot on $a$ -- stars and bars does \emph{not} apply directly. (23) $120$ --- shift by 3. (24) $286$ --- gaps = stars and bars in disguise. (25) $36$ --- $\binom{9}{2}$. (26) $180$ --- IE on four upper bounds. (27) $715$ --- $a'=a-3\ge0$ gives $a'+b+c+d+e=9$, so $\binom{9+4}{4}$. (28) $55$ --- $\binom{11}{2}$. (29) $120$ --- give $2$ each first: $a+b+c+d=7$. (30) $165$ --- add a slack variable: $a+b+c+s=8$. (31) $84$ --- $i+j+k+\ell=6$: $\binom{6+3}{3}$.

**Inclusion–Exclusion.** (1) $\lfloor200/3\rfloor+\lfloor200/5\rfloor-\lfloor200/15\rfloor = 66+40-13 = 93$. (2) $|A_2\cup A_3\cup A_7| = (50+33+14)-(16+7+4)+2 = 97-27+2 = 72$; answer $100-72 = 28$. (3) $D_4/4! = 9/24 = 3/8$. (4) $3^4 - 3\cdot2^4+3\cdot1 = 81-48+3 = 36$. (5) $120 - D_5 = 120-44 = 76$. (6) $\binom{17}{2} - 3\binom{10}{2}+3\binom{3}{2} = 136-135+9 = 10$. (7) $734$ --- $|A\cup B\cup C|$. (8) $265$ --- $D_6$. (9) $150$ --- IE on missed values. (10) $266$ --- IE on the primes 2,3,5. (11) $90$ --- IE on the 5 adjacency events. (12) $146$ --- IE on the four upper bounds. (13) $30$ --- IE on the three 'pair is glued' events. (14) $139$ --- IE: subtract the all-odd-multiples-of-3. (15) $61$ --- IE with lcm's, not products. (16) $240$ --- IE on three glue events. (17) $1560$ --- IE. (18) $45$ --- choose the fixed point, derange the rest. (19) $92$ --- IE. (20) $126$ --- gaps -- but check it against IE. (21) $25$ --- bounded composition via IE. (22) $9$ --- $D_4=9$. (23) $133$ --- count then subtract. (24) $120$ --- trivial by IE, easy directly. (25) $4$ --- gaps. (26) $405$ --- digit-slot count, not IE -- a deliberate contrast. (27) $74$ --- inclusion-exclusion. (28) $9$ --- $4!(1-1+\frac{1}{2}-\frac{1}{6}+\frac{1}{24})$. (29) $36$ --- $3!\,S(4,3)$ or I-E: $3^4-3\cdot2^4+3$. (30) $31$ --- $|A\cup B|+$ neither. (31) $767$ --- $1000-|div\,6\cup div\,10|$.

**Blocks (Forced Adjacency).** (1) $5!\cdot2! = 240$. (2) $4!\cdot3! = 144$. (3) MATH: vowels A only? A is the only vowel — so all $4! = 24$. (Trick question: a single "block" of one letter imposes nothing.) (4) $9-3-2+2 = 6$ units: $6!\cdot3!\cdot2! = 720\cdot12 = 8640$. (5) NUMBER: vowels U, E. Glue: 5 units, $5!\cdot2! = 240$. (6) $240$ --- glue: $2\cdot5!$. (7) $480$ --- two glues. (8) $6$ --- one block, order fixed. (9) $12$ --- $B$ centre: 2 orders. (10) $4320$ --- glue $O,U,E$. (11) $907200$ --- glue the M's, then divide for A's and T's. (12) $48$ --- three blocks. (13) $1440$ --- glue, then $7!/7$. (14) $36$ --- glue then subtract. (15) $60$ --- glue the S's; two C's remain. (16) $24$ --- one glue, one order. (17) $14400$ --- block of 5 among 5 objects. (18) $5760$ --- two blocks, 2 orders. (19) $192$ --- glue, then exclude. (20) $12$ --- glue the A's; two N's remain. (21) $240$ --- block, $B$ fixed centre. (22) $720$ --- glue the A's -- they are identical, so no factor of 2. (23) $12$ --- $2\cdot3!$. (24) $1152$ --- two blocks. (25) $72$ --- IE on two glue events. (26) $144$ --- glue the block: $4!\cdot3!$. (27) $240$ --- vowels U,E as a block: $5!\cdot2!$. (28) $576$ --- math block + $3$ others $=4$ units. (29) $3840$ --- $5!$ block orders, $2^5$ internal. (30) $480$ --- two blocks: $5!\cdot2\cdot2$.

**The Gap Method (Forbidden Adjacency).** (1) $4!\cdot\binom{5}{3}\cdot3! = 24\cdot10\cdot6 = 1440$. (2) $\binom{12-4+1}{4} = \binom{9}{4} = 126$. (3) Non-I letters: M,S,S,S,S,P,P — $\frac{7!}{4!2!} = 105$; gaps 8, choose 4: $\binom{8}{4} = 70$; $105\cdot70 = 7350$. (4) Others: 4, arrange $4! = 24$; gaps 5, choose 3 and order: $\binom{5}{3}\cdot3! = 60$; $24\cdot60 = 1440$. (5) $\binom{20-5+1}{5} = \binom{16}{5} = 4368$. (6) $3600$ --- total minus glued. (7) $4368$ --- $\binom{n-k+1}{k}$. (8) $10$ --- 4 B's make 5 gaps; choose 3. (9) $240$ --- IE, not gaps -- three constraints interact. (10) $126$ --- subtract $2(k-1)$ then choose. (11) $7350$ --- arrange the non-S letters, then choose gaps. (12) $60$ --- gaps among the four non-A letters. (13) $0$ --- $\binom{10-6+1}{6}=\binom{5}{6}=0$: no two adjacent needs $n\ge2k-1$, and $10<11$. (14) $35$ --- $\binom{7}{4}$. (15) $6$ --- 3 B's, 4 gaps, choose 2. (16) $2400$ --- IE on two events. (17) $15$ --- 5 B's make 6 gaps; choose 4. (18) $20$ --- shift by $3(k-1)$. (19) $54$ --- IE. (20) $40$ --- gaps among $B,A,A,A$. (21) $56$ --- $\binom{8}{5}$. (22) $16$ --- circular gaps: $\frac{n}{n-k}\binom{n-k}{k}$. (23) $450$ --- gaps among the other 5. (24) $14$ --- IE. (25) $56$ --- $\binom{8}{3}$. (26) $72$ --- total minus glued. (27) $1440$ --- place men, then women in $5$ gaps. (28) $480$ --- $6!-2\cdot5!$. (29) $3600$ --- consonants first, vowels in gaps. (30) $72$ --- two patterns, $3!\,3!$ each.

**Circular Arrangements.** (1) $7! = 5040$. (2) $3!\cdot2! = 12$. (3) $\frac{6!}{2} = 360$. (4) Fix a man: $2!$ for the other men, $3!$ for the women: $2\cdot6 = 12$. (5) $120-48 = 72$. (6) $720$ --- $6!$. (7) $480$ --- total minus glued. (8) $144$ --- fix the men: $3!$, then $4!$. (9) $60$ --- $5!/2$. (10) $720$ --- glue then $6!/6$. (11) $30$ --- circular gap formula. (12) $768$ --- 5 blocks, rotations. (13) $360$ --- $6!/2$. (14) $80640$ --- glue, $9!/9$. (15) $12$ --- the pair flanks, in 2 orders. (16) $25$ --- $\frac{n}{n-k}\binom{n-k}{k}$. (17) $12$ --- $2!\cdot3!$. (18) $2$ --- Burnside on $C_4$. (19) $432$ --- 3 blocks around a circle. (20) $36$ --- IE around a circle. (21) $1488$ --- IE with glues, circular. (22) $967680$ --- glue, then $9!/9$. (23) $24$ --- $4!$. (24) $60$ --- $5!/2 = 60$. (25) $720$ --- fix $A$; $B$'s seat is forced; the other 6 are free. (26) $120$ --- $(6-1)!$. (27) $96$ --- $4$ blocks around circle: $3!\cdot2^4$. (28) $12$ --- $\frac{(5-1)!}{2}$. (29) $240$ --- glue them: $(6-1)!\cdot2$. (30) $12$ --- fix men $(3-1)!$, women fill $3!$.

**Lattice Paths and the Word Bijection.** (1) $\binom{8}{3} = 56$. (2) $\binom{6}{3}^2 = 400$. (3) Total $\binom{8}{4} = 70$; those through $(1,1)$ number $\binom{2}{1}\cdot\binom{6}{3} = 2\cdot20 = 40$; so $70-40 = 30$. (4) Total $\binom{9}{4} = 126$; through $(2,2)$: $\binom{4}{2}\binom{5}{2} = 6\cdot10 = 60$; through $(3,3)$: $\binom{6}{3}\binom{3}{1} = 20\cdot3 = 60$; through both: $\binom{4}{2}\binom{2}{1}\binom{3}{1} = 6\cdot2\cdot3 = 36$; $126-60-60+36 = 42$. (5) $\binom{7}{3} = 35$; it is the same as (1) — a path *is* a word. (6) $792$ --- $\binom{12}{5}$. (7) $350$ --- split at the waypoint. (8) $524$ --- total minus through. (9) $1430$ --- Catalan $C_8$. (10) $202$ --- IE; the two waypoints are incompatible. (11) $30$ --- $5!/(2!2!)$. (12) $25$ --- count words containing $RRR$. (13) $1680$ --- multinomial $9!/(3!)^3$. (14) $5$ --- Catalan $C_3=5$. (15) $84$ --- fix the first step. (16) $1683$ --- Delannoy $D(5,5)=1683$. (17) $16796$ --- Catalan $C_{10}$. (18) $1680$ --- $9!/(3!)^3$. (19) $441$ --- waypoints are mutually exclusive here. (20) $792$ --- $\binom{12}{5}$. (21) $1680$ --- multinomial. (22) $34650$ --- $11!/(4!4!2!)$. (23) $84$ --- $2C_5$. (24) $70$ --- fix both ends. (25) $60$ --- the two are mutually exclusive. (26) $151200$ --- $10!/(2!2!3!)$. (27) $35$ --- $\binom{7}{3}$. (28) $132$ --- total minus those through $(2,2)$. (29) $132$ --- Catalan number $C_6$. (30) $9$ --- $\binom{3}{1}\binom{3}{2}$. (31) $30$ --- $\frac{5!}{2!\,2!}$.

**Pascal's Identity and the Hockey Stick.** (1) $\binom{10}{4} = 210$. (2) $\binom{12}{6} = 924$. (3) Induct: $\binom{n}{0} = \binom{n}{n} = 1$ are integers, and Pascal expresses $\binom{n}{k}$ as a sum of two integers from row $n-1$. (4) $\sum_{i=1}^{20}\binom{i}{1} = \binom{21}{2} = 210$. (5) $\binom{11}{4} = 330$. (6) Count (group, chair) pairs with any group size: choose the chair ($n$), then any subset of the rest ($2^{n-1}$). (7) $330$ --- hockey stick. (8) $84$ --- hockey stick from $k=2$. (9) $286$ --- hockey stick. (10) $352716$ --- Pascal. (11) $45$ --- $k=\binom{k}{1}$. (12) $330$ --- shift then hockey stick. (13) $220$ --- $\sum_c\binom{c-1}{2}$. (14) $64$ --- row sum, not hockey stick. (15) $0$ --- alternating row sum. (16) $184756$ --- Vandermonde. (17) $220$ --- Vandermonde. (18) $1024$ --- $k\binom{n}{k}=n\binom{n-1}{k-1}$. (19) $70$ --- every path crosses $x+y=4$ exactly once. (20) $252$ --- hockey stick. (21) $1365$ --- Pascal. (22) $2187$ --- binomial theorem at $x=2$. (23) $4096$ --- $2^n$. (24) $12870$ --- Vandermonde. (25) $1$ --- hockey stick makes the ratio 1. (26) $176$ --- partial row sum -- \emph{not} hockey stick. (27) $126$ --- hockey stick $=\binom{9}{4}$. (28) $462$ --- Pascal. (29) $84$ --- hockey stick. (30) $165$ --- $\binom{11}{3}$. (31) $1048576$ --- row sum.

**The Binomial Theorem and Coefficient Extraction.** (1) $\binom{6}{4} 3^4 2^2 = 15\cdot81\cdot4 = 4860$. (2) $\binom{7}{2}(-2)^5 = 21\cdot(-32) = -672$. (3) General term $\binom{8}{j} x^j (2/x)^{8-j} = \binom{8}{j} 2^{8-j}x^{2j-8}$; $j=4$: $\binom{8}{4} 2^4 = 70\cdot16 = 1120$. (4) $\binom{8}{j} (x^3)^j(-1/x)^{8-j} = \binom{8}{j}(-1)^{8-j}x^{4j-8}$; $j=2$: $\binom{8}{2}(-1)^6 = 28$. (5) $3^n$. (6) $\frac{6!}{2!3!1!} = 60$. (7) $792$ --- $\binom{12}{5}$. (8) $22680$ --- $\binom{7}{4} 2^3 3^4$. (9) $126$ --- term is $\binom{9}{k} x^{3k-9}$; set $3k-9=6$ to get $k=5$. (10) $-8064$ --- need $k=5$. (11) $35$ --- $\binom{7}{3}$. (12) $1260$ --- multinomial. (13) $1$ --- set $x=1$. (14) $184756$ --- combine exponents. (15) $45$ --- trinomial. (16) $-42240$ --- sign matters. (17) $7920$ --- $24-3k=0\Rightarrow k=8$. (18) $256$ --- $\frac{f(1)-f(-1)}{2}$. (19) $792$ --- combine. (20) $20$ --- $\binom{n+3}{3}$. (21) $280$ --- $k=4$. (22) $16$ --- substitute $u=x^2$. (23) $84$ --- $3k-2(9-k)=12$. (24) $729$ --- set $x=y=1$. (25) $-39$ --- convolve the two expansions. (26) $-4320$ --- $k=3$. (27) $80$ --- $\binom{5}{3} 2^3$. (28) $160$ --- $\binom{6}{3} 2^3$. (29) $1$ --- set $x=1$. (30) $10$ --- $\binom{5}{2}$. (31) $210$ --- Vandermonde / $\binom{10}{4}$.

**Probability as Ratio (Uniform Sample Space).** (1) $\frac{4}{36} = \frac{1}{9}$. (2) $\frac{18}{36} = \frac{1}{2}$. (3) $\frac{\binom{13}{5}}{\binom{52}{5}} = \frac{1287}{2598960} = \frac{33}{66640}$. (4) $\frac{\binom{4}{1}\binom{5}{2}}{\binom{9}{3}} = \frac{4\cdot10}{84} = \frac{10}{21}$. (5) $\frac{6\cdot5\cdot4}{216} = \frac{120}{216} = \frac{5}{9}$. (6) $\frac{1}{6}$ --- $6/36$. (7) $\frac{1}{2}$ --- count then divide. (8) $\frac{11}{30}$ --- $D_5/5!$. (9) $\frac{5}{9}$ --- $6\cdot5\cdot4/6^3$. (10) $\frac{2162}{54145}$ --- $\binom{4}{2}\binom{48}{3}/\binom{52}{5}$. (11) $\frac{5}{16}$ --- $\binom{6}{3}/2^6$. (12) $\frac{1}{4}$ --- $1/4$. (13) $\frac{2}{15}$ --- $14/\binom{15}{2}$. (14) $\frac{3}{4}$ --- complement: both odd. (15) $\frac{7}{15}$ --- $\binom{8}{3}/\binom{10}{3}$. (16) $\frac{671}{1296}$ --- $(6^4-5^4)/6^4$. (17) $\frac{1}{2}$ --- symmetry. (18) $\frac{6}{49}$ --- $\binom{48}{5}/\binom{49}{6} = 6/49$. (19) $\frac{5}{12}$ --- symmetry: $(36-6)/2/36$. (20) $\frac{1}{27}$ --- $3/3^4$. (21) $\frac{32}{95}$ --- residue classes. (22) $\frac{1}{3}$ --- $2\cdot5!/6! = 1/3$. (23) $\frac{33}{66640}$ --- $\binom{13}{5}/\binom{52}{5}$. (24) $\frac{1}{8}$ --- $27/216 = 1/8$. (25) $\frac{3}{16}$ --- 6 of the 32 sequences. (26) $\frac{1}{6}$ --- $6$ favorable of $36$. (27) $\frac{11}{26}$ --- $12+13-3$. (28) $\frac{2}{5}$ --- $8$ primes under $20$. (29) $\frac{3}{8}$ --- $\binom{3}{2}/8$. (30) $\frac{5}{42}$ --- $\frac{\binom{5}{3}}{\binom{9}{3}}$.

**Conditional Probability.** (1) $\frac{13}{52}\cdot\frac{12}{51} = \frac{1}{17}$. (2) Sum 8 has 5 outcomes; those showing a 5: $(3,5),(5,3)$: $\frac{2}{5}$. (3) After one blue: 4 red, 2 blue: $\frac{2}{6} = \frac{1}{3}$. (4) $\frac{(0.02)(0.95)}{(0.02)(0.95)+(0.98)(0.05)} = \frac{0.019}{0.068} = \frac{19}{68}\approx 0.279$. (5) $\frac{12}{52}\cdot\frac{11}{51}\cdot\frac{10}{50} = \frac{11}{1105}$. (6) $\frac{1}{2}$ --- restrict the space. (7) $\frac{2}{11}$ --- 11 outcomes in the condition. (8) $\frac{1}{2}$ --- independence of the second die. (9) $\frac{1}{3}$ --- the classic: 3 equally likely cases. (10) $\frac{1}{2}$ --- contrast with the previous -- the condition differs. (11) $\frac{3}{20}$ --- restrict then count. (12) $\frac{1}{3}$ --- 12 face cards, 4 kings. (13) $\frac{1}{17}$ --- 51 cards remain. (14) $\frac{2}{7}$ --- 7 remain, 2 red. (15) $\frac{1}{2}$ --- list the outcomes with product 12. (16) $\frac{1}{4}$ --- 4 outcomes in the condition. (17) $\frac{1}{5}$ --- 5 outcomes sum to 8. (18) $\frac{11}{122}$ --- Bayes: the base rate dominates. (19) $\frac{5}{6}$ --- 6 outcomes in the condition. (20) $\frac{1}{2}$ --- 6 outcomes sum to 5. (21) $\frac{1}{4}$ --- 8 remain, 2 white. (22) $\frac{1}{5}$ --- 30 outcomes in the condition. (23) $\frac{2}{9}$ --- $\binom{8}{1}/\binom{9}{2}$. (24) $\frac{3}{8}$ --- condition on the first. (25) $\frac{2}{3}$ --- 27 outcomes in the condition. (26) $\frac{1}{2}$ --- $9$ both-even of $18$ even-sum outcomes. (27) $\frac{1}{3}$ --- $\{BB,BG,GB\}$. (28) $\frac{1}{17}$ --- $3$ aces left of $51$. (29) $8$ --- Bayes. (30) $\frac{2}{5}$ --- $8=\{2,6\},\{3,5\},\{4,4\},\{5,3\},\{6,2\}$; two contain a $5$.

**Independence and "At Least One".** (1) $1-\frac{1}{64} = \frac{63}{64}$. (2) $\binom{6}{4}/2^6 = \frac{15}{64}$. (3) $1-\frac{1}{8} = \frac{7}{8}$. (4) $\binom{5}{3}(0.8)^3(0.2)^2 = 10\cdot0.512\cdot0.04 = 0.2048$. (5) $\frac{\binom{10}{8}+\binom{10}{9}+\binom{10}{10}}{1024} = \frac{45+10+1}{1024} = \frac{56}{1024} = \frac{7}{128}$. (6) $\frac{63}{64}$ --- $1-2^{-6}$. (7) $\frac{671}{1296}$ --- $1-(5/6)^4$. (8) $\frac{65}{81}$ --- $1-(2/3)^4$. (9) $\frac{1}{2}$ --- IE, or $1-\frac{2}{3}\cdot\frac{3}{4}$. (10) $\frac{1}{8}$ --- $(1/2)^3$. (11) $\frac{49}{54}$ --- birthday-style complement. (12) $\frac{7}{8}$ --- $1-(1/2)^3$. (13) $\frac{11}{36}$ --- $1-(5/6)^2$. (14) $\frac{98}{125}$ --- with replacement means independence. (15) $\frac{9}{10}$ --- \emph{not} independent -- the contrast is the point. (16) $\frac{1}{2}$ --- binomial tail. (17) $\frac{4}{5}$ --- $0.6+0.5-0.3$. (18) $\frac{5}{324}$ --- $6!/6^6$. (19) $\frac{55}{64}$ --- complement counts Fibonacci-many strings. (20) $\frac{37}{64}$ --- $1-(3/4)^3$. (21) $\tfrac{1}{2},\ \tfrac{1}{6},\ \tfrac{1}{12}$ --- $P(A)P(B)=\frac{1}{2}\cdot\frac{1}{6}=\frac{1}{12}=P(A\cap B)$, so they \emph{are} independent --- surprisingly, since the sum depends on the first die. (22) $\frac{271}{1000}$ --- $1-0.9^3$. (23) $\frac{6305}{6561}$ --- $1-(2/3)^8$. (24) $\frac{1}{2}$ --- $1-(1-p)^2=3/4$. (25) $\frac{7}{18}$ --- IE, the events overlap. (26) $\frac{31}{32}$ --- $1-(1/2)^5$. (27) $\frac{671}{1296}$ --- $1-(5/6)^4$. (28) $\frac{29}{50}$ --- $0.3+0.4-0.12$. (29) $\frac{64}{125}$ --- $(4/5)^3$. (30) $\frac{3}{4}$ --- $1-(1/2)^2$.

**Expected Value and Linearity.** (1) $10$. (2) $12\cdot\frac{1}{6} = 2$. (3) $1$. (4) $6\left(1-\left(\frac{5}{6}\right)^4\right) = 6\cdot\frac{671}{1296} = \frac{671}{216}\approx3.107$. (5) $1$. (6) $10\left(\frac{9}{10}\right)^{10} = \frac{9^{10}}{10^9}\approx 3.487$. (7) $\frac{7}{2}$ --- $\frac{1+\cdots+6}{6}$. (8) $7$ --- linearity: $2\cdot\frac{7}{2}$. (9) $1$ --- linearity: $5\cdot\frac{1}{5}$ --- the indicators are \emph{not} independent, and linearity does not care. (10) $\frac{19}{4}$ --- 19 positions, each with probability $\frac{1}{4}$. (11) $1$ --- $n\cdot\frac{1}{n} = 1$, for every $n$. (12) $\frac{91}{36}$ --- one indicator per face value. (13) $\frac{5}{13}$ --- $4\cdot\frac{5}{52}$. (14) $\frac{33}{2}$ --- $3\cdot\frac{55}{10}$ --- linearity survives dependence. (15) $6$ --- geometric: $1/p$. (16) $3$ --- $np$. (17) $1$ --- independent of $n$. (18) $\frac{5}{2}$ --- sum the indicator probabilities. (19) $\frac{161}{36}$ --- $\sum m\,P(\max=m)$. (20) $5$ --- each element independently with probability $\frac{1}{2}$. (21) $\frac{55}{2}$ --- linearity. (22) $2$ --- $np$. (23) $3$ --- one run starts at flip 1; each of the 4 later flips starts one with probability $\frac{1}{2}$. (24) $\frac{53}{5}$ --- the 4 aces split the 48 others into 5 gaps of equal expected size. (25) $\frac{9}{5}$ --- add the indicators. (26) $\frac{21}{5}$ --- $E=\frac{1+2+3+4+5}{6}+\frac{1}{6}(6+E)$. (27) $7$ --- $2\cdot3.5$. (28) $7$ --- $2\cdot3.5$. (29) $1$ --- linearity: $5\cdot\frac{1}{5}$. (30) $2$ --- geometric mean $1/p$. (31) $\frac{11}{6}$ --- $2-P(\text{match})=2-\frac{1}{6}$.

**Geometric Probability.** (1) $1-\left(\frac{40}{60}\right)^2 = 1-\frac{4}{9} = \frac{5}{9}$. (2) The region closer to the centre than to every edge is bounded by four parabolic arcs. Genuinely hard and beyond AMC 10; the probability is $\frac{4\sqrt{2}-5}{3}\approx 0.219$. (3) $\frac{1}{2}$. (4) $\frac{1}{2}$. (5) $1-\left(\frac{2}{3}\right)^2 = \frac{5}{9}$. (6) $1 - \left(\frac{1}{2}\right)^2 = \frac{3}{4}$. (7) $\frac{1}{2}$ --- area of a triangle. (8) $\frac{5}{9}$ --- $1-(2/3)^2$. (9) $\frac{3}{4}$ --- $\int_0^1\max(x,1-x)\,dx$. (10) $\frac{1}{4}$ --- a quarter of the unit square. (11) $\frac{7}{16}$ --- $1-(3/4)^2$. (12) $\frac{1}{4}$ --- two corner triangles. (13) $\frac{2}{3}$ --- $\int_0^1(1-x^2)\,dx$. (14) $\frac{1}{4}$ --- triangle of area $\frac{1}{4}$. (15) $\frac{7}{8}$ --- $1-(1/2)^3$. (16) $\frac{1}{8}$ --- $(1/2)^3$. (17) $\frac{1}{8}$ --- corner triangle over the square. (18) $\frac{1}{2}$ --- $6/12$. (19) $\frac{1}{2}$ --- area $1$ over area $2$. (20) $\frac{9}{16}$ --- $(3/4)^2$. (21) $\frac{4}{9}$ --- $(2/3)^2$. (22) $\frac{1}{4}$ --- legs 1 and $\frac{1}{2}$. (23) $\frac{3}{4}$ --- complement of the triangle condition. (24) $\frac{5}{6}$ --- inner $1\times2$ rectangle has area 2 of 12. (25) $\frac{1}{9}$ --- $(2/6)^2$. (26) $\frac{1}{8}$ --- triangle of legs $\frac{1}{2}$. (27) $\frac{\pi}{4}$ --- four quarter-circles of radius $\frac{1}{2}$. (28) $\frac{1}{2}$ --- triangle area. (29) $\frac{3}{4}$ --- $\int$ / symmetry. (30) $\frac{11}{36}$ --- $1-(50/60)^2$. (31) $\frac{2}{3}$ --- $\int_0^1(1-x^2)dx$.

**Recursion and State Counting.** (1) $a_8 = 34$. (2) $c_8 = 55$. (3) $t_6 = 13$. (4) Tribonacci: $1,2,4,7,13,24,44,81$; $a_8 = 81$. (5) Total $a_8 = 34$; through 4: $a_4\cdot a_4 = 5\cdot5 = 25$; $34-25 = 9$. (6) $F_{12} = 144$ — matches the casework count. (7) $144$ --- $a_n=a_{n-1}+a_{n-2}$: Fibonacci. (8) $89$ --- $F_{11}=89$. (9) $504$ --- tribonacci. (10) $328$ --- $a_n=2a_{n-1}+2a_{n-2}$. (11) $233$ --- Fibonacci. (12) $274$ --- tribonacci. (13) $377$ --- Fibonacci again --- the same recursion. (14) $322$ --- Lucas numbers, not Fibonacci --- the circle changes the recursion. (15) $1854$ --- $D_n=(n-1)(D_{n-1}+D_{n-2})$. (16) $128$ --- state = current vertex. (17) $123$ --- Lucas-like. (18) $89$ --- compositions into 1s and 2s. (19) $34$ --- Fibonacci. (20) $65610$ --- $10\cdot9^{n-1}$ --- a product, not a recursion; the contrast is the point. (21) $42$ --- Catalan $C_5$. (22) $274$ --- tribonacci. (23) $64$ --- $a_n=a_{n-1}+2a_{n-2}$. (24) $383$ --- solve: $b_n+1=3\cdot2^{n-1}$. (25) $89$ --- Fibonacci. (26) $63$ --- split at the waypoint. (27) $55$ --- $F_{n+2}$, so $F_{10}=55$. (28) $89$ --- Fibonacci $F_{11}=89$. (29) $89$ --- Fibonacci recurrence. (30) $144$ --- $F_{12}=144$. (31) $48$ --- $3\cdot2^4$.

**Bijection and Symmetry.** (1) $2^7 = 128$. (2) $6! = 720$. (3) $\frac{1}{7}$. (4) $p = \frac{1}{6}+\frac{5}{6}(1-p) \Rightarrow p = \frac{6}{11}$. (5) Toggle the first bit: an involution with no fixed points that flips parity, so the two classes biject. (6) $512$ --- toggle element 1: an involution pairing even with odd. (7) $512$ --- same toggle; stated for $n=10$. (8) $5/12$ --- swap the dice. (9) $132$ --- reflection; stated for $n=6$: $C_6=132$. (10) $1/2$ --- swap 1 and 2. (11) $1024$ --- odd length: complementation is a bijection. (12) $1299480$ --- swap colours --- an exact bijection since 5 is odd. (13) $512$ --- each subset or its complement. (14) $35$ --- the unlabelled count is 35 --- swapping the teams is an involution. (15) $0$ --- toggle element 1. (16) $193/512$ --- complement each flip. (17) $84$ --- bars in gaps --- a bijection with subsets. (18) $26$ --- choose the 2-cycles. (19) $1586$ --- swap the halves; the ties are the middle term. (20) $8$ --- the 8 magic lines, plus more. (21) $5/2$ --- pair each permutation with its reverse complement. (22) $660$ --- total minus the two one-sided families. (23) $100$ --- a palindrome is determined by its first half. (24) $4$ --- Euler's bijection. (25) $252$ --- swap 1 and 2. (26) $128$ --- half of $2^8$. (27) $512$ --- $2^{n-1}$. (28) $252$ --- $\binom{10}{5}$. (29) $56$ --- bijection $\binom{n-k+1}{k}$. (30) $20$ --- $\binom{6}{3}$.

**Counting Under Group Action (Burnside).** (1) $\frac{1}{4}\left(2^4+2^1+2^2+2^1\right) = \frac{24}{4} = 6$. (2) $\frac{1}{5}\left(3^5+4\cdot3\right) = \frac{243+12}{5} = 51$. (3) $\frac{1}{24}\left(2^6+6\cdot2^3+3\cdot2^4+8\cdot2^2+6\cdot2^3\right) = \frac{64+48+48+32+48}{24} = \frac{240}{24} = 10$. (4) $D_4$, $|G|=8$: rotations give $16+2+4+2 = 24$; reflections: 2 through vertices ($2^3$ each $=8$), 2 through edges ($2^2$ each $= 4$): $16+8 = 24$. Total $\frac{24+24}{8} = 6$. (5) $\frac{1}{8}\sum_{d\mid8}\varphi(d)2^{8/d} = \frac{1}{8}(1\cdot256+1\cdot16+2\cdot4+4\cdot2) = \frac{288}{8} = 36$. (6) $14$ --- $\frac{1}{6}\sum_{d\mid6}\varphi(d)2^{6/d}$. (7) $51$ --- $\frac{1}{5}(3^5+4\cdot3)$. (8) $13$ --- dihedral group $D_6$. (9) $24$ --- $\frac{1}{4}(3^4+3+3^2+3)$. (10) $8$ --- $D_5$. (11) $36$ --- $\frac{1}{8}\sum\varphi(d)2^{8/d}$. (12) $10$ --- Burnside over the 24 rotations. (13) $57$ --- Burnside. (14) $5$ --- $\frac{1}{12}(2^4+8\cdot2^2+3\cdot2^2)$. (15) $4$ --- Burnside restricted to that composition. (16) $6$ --- $\frac{1}{4}(2^4+2+2^2+2)$. (17) $20$ --- $\frac{1}{7}(2^7+6\cdot2)$. (18) $21$ --- $D_4$. (19) $60$ --- $\frac{1}{9}\sum_{d\mid9}\varphi(d)2^{9/d}$. (20) $24$ --- $\frac{1}{3}(4^3+2\cdot4)$. (21) $30$ --- free action: $6!/24=30$. (22) $10$ --- $D_3$. (23) $6$ --- $\frac{1}{4}(16+2+4+2)=6$. (24) $6$ --- same as vertices by symmetry. (25) $352$ --- $\frac{1}{12}\sum_{d\mid12}\varphi(d)2^{12/d}$. (26) $6$ --- Burnside over $4$ rotations. (27) $14$ --- Burnside, cyclic group $C_6$. (28) $10$ --- Burnside over $24$ rotations. (29) $51$ --- Burnside $C_5$. (30) $6$ --- Burnside.

**Pigeonhole.** (1) 8 people, 7 days. (2) $2\cdot4+1 = 9$. (3) Boxes $\{1,8\},\{2,7\},\{3,6\},\{4,5\}$ — four boxes, five numbers. (4) Fix a person $P$; of the other 5, either 3 are known to $P$ or 3 are unknown (pigeonhole with $\lceil 5/2\rceil = 3$). Say 3 know $P$; if any two of them know each other, with $P$ they form a triangle; if not, those 3 are mutually unknown. (5) Cut the square into 4 sub-squares of side $\frac{1}{2}$; two of the 5 points share one, and its diagonal is $\frac{\sqrt{2}}{2}$. (6) Prefix sums $s_0=0,s_1,\dots,s_{10}$ are 11 numbers in 10 residue classes mod 10; two are congruent, and the elements between them sum to a multiple of 10. (7) $13$ --- 12 months. (8) $6$ --- 5 pairs summing to 11. (9) $4$ --- 3 pigeonholes. (10) $51$ --- 50 pairs $\{1,2\},\dots$. (11) $4$ --- four quarter-squares of side $\frac{1}{2}$. (12) $11$ --- chains by odd part. (13) $8$ --- 7 residue classes. (14) $2$ --- $\lceil13/12\rceil$. (15) $9$ --- $4\cdot2+1$. (16) $40$ --- $13\cdot3+1$. (17) $3$ --- $\lceil5/2\rceil$ --- the Ramsey $R(3,3)=6$ argument. (18) $7$ --- chains $1,4,7,10$ etc.. (19) $6$ --- 6 residue classes. (20) $5$ --- four sub-triangles of side 1. (21) $11$ --- 10 pairs. (22) $85$ --- $12\cdot7+1$. (23) $5$ --- Erd\H{o}s--Szekeres. (24) $101$ --- consecutive integers are coprime; 100 evens are not enough. (25) $18$ --- 17 blocks of 3. (26) $8$ --- $2^3$ column types. (27) $26$ --- $25$ pairs $\{1,2\},\{3,4\},\dots$; picking one per pair avoids it, so $25+1$. (28) $6$ --- $5$ pairs summing to $11$, plus $1$. (29) $4$ --- $3+1$. (30) $5$ --- $4$ residues, $+1$. (31) $4$ --- $2\times2$ grid of $4$ cells.