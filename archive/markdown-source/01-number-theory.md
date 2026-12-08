\newpage

# Number Theory

Fifteen archetypes, and a foundation beneath them.

This chapter is the one that most visibly separates the trained student from the untrained one, because American schools teach essentially none of it while the contest uses it constantly. It is also the chapter where *proof* is cheapest to teach. Number theory statements are concrete enough that a ten-year-old can verify them on examples, and structured enough that the proof is usually three lines. There is no better place to show a student what a proof is *for*.

A word on why this chapter opens with foundations. Most contest books state that the number of divisors of $n$ is $d(n) = \prod(a_i+1)$ and move on. That formula is *false* without unique factorization — if 12 could be written both as $2^2\cdot 3$ and as some other product of primes, counting exponent tuples would count nothing meaningful. Unique factorization is not obvious, it is not free, and it is not true in every number system that looks like the integers. It has to be earned, and earning it takes four results in a chain:

$$\text{Well-ordering} \Rightarrow \text{Division algorithm} \Rightarrow \text{Bézout} \Rightarrow \text{Euclid's lemma} \Rightarrow \text{Unique factorization}$$

That chain is the content of the foundations chapter. A student who has walked it once understands *why* $\gcd$ behaves the way it does, why the Euclidean algorithm terminates, and why $p \mid ab \Rightarrow p\mid a$ or $p \mid b$ is a theorem rather than a definition. Everything afterwards is easier, and — more to the point — everything afterwards is *believed* rather than memorized.

You can skip the foundations chapter and still do well on the contest. I would not skip it.

---

## Foundations

### Notation and vocabulary

Before any of the derivations below will make sense, a handful of symbols and words need pinning down. Nothing here is deep; it is the vocabulary the rest of the chapter assumes. A reader meeting number theory for the first time should read this section slowly and refer back to it whenever an unfamiliar symbol appears --- everything in the chapter is built from these pieces.

**Sets and sums.** $\mathbb{Z}$ is the set of all integers $\dots,-2,-1,0,1,2,\dots$, and $\mathbb{Z}_{>0}$ is the positive ones $1,2,3,\dots$. The symbol $\varnothing$ means the empty set (a set with no elements). A capital sigma $\sum$ means "add up": $\sum_{i=1}^{3} i = 1+2+3 = 6$. A capital pi $\prod$ means "multiply together": $\prod_{i=1}^{3} i = 1\cdot 2\cdot 3 = 6$.

**Divisibility words.** We write $a \mid b$, read "*$a$ divides $b$*", to mean $b = ak$ for some integer $k$ --- that is, $b$ is a whole-number multiple of $a$. So $3 \mid 12$ (since $12 = 3\cdot 4$) but $3 \nmid 7$ (the slash means "does not divide"). A **prime** is an integer greater than $1$ whose only positive divisors are $1$ and itself: $2,3,5,7,11,13,\dots$. An integer greater than $1$ that is not prime is **composite**: $6 = 2\cdot 3$, for instance. The **greatest common divisor** $\gcd(a,b)$ is the largest integer dividing both $a$ and $b$, and the **least common multiple** $\mathrm{lcm}(a,b)$ is the smallest positive integer that both divide; for example $\gcd(12,18)=6$ and $\mathrm{lcm}(12,18)=36$. Two integers are **coprime** (or *relatively prime*) when their gcd is $1$: $8$ and $15$ are coprime, $12$ and $18$ are not. Both gcd and lcm are treated carefully a few pages below; this is just the working meaning.

**Congruence and remainders.** Two different pieces of notation share the word "mod", and separating them at the outset saves a great deal of confusion. First, "mod" as an **operation**: $a \bmod n$ denotes the remainder left when $a$ is divided by $n$, which is the number $r$ produced by the division algorithm in the next section, so it always satisfies $0 \le r < n$. For instance $17 \bmod 5 = 2$, because $17 = 3\cdot 5 + 2$. This is a number. Second, "mod" as a **relation**: we write $a \equiv b \pmod n$, read "$a$ is congruent to $b$ modulo $n$", to mean that $n \mid (a-b)$ --- equivalently, that $a$ and $b$ leave the same remainder on division by $n$. This is a statement, true or false. For instance $17 \equiv 2 \pmod 5$, since $5 \mid 15$, and indeed both $17$ and $2$ leave remainder $2$. Note that the $\pmod n$ is a label on the whole congruence, not something applied to $b$ by itself. The everyday model is a clock face: working modulo $12$, the hour $15$ is congruent to $3$, which is why $15$:$00$ is three o'clock. Congruence is developed properly in the *Modular Arithmetic* archetype; the two lines here are just enough to read the sections that come before it.

**Functions and digit notation.** The **floor** $\lfloor x\rfloor$ is the greatest integer that is $\le x$ --- rounding *down*: $\lfloor 3.7\rfloor = 3$, $\lfloor 5\rfloor = 5$, and $\lfloor -1.2\rfloor = -2$. The **factorial** $n! = 1\cdot 2\cdot 3\cdots n$ multiplies the integers from $1$ to $n$, with the convention $0! = 1$; so $3! = 6$. The **binomial coefficient** $\binom{n}{k}$ is the number of ways to choose a $k$-element subset from an $n$-element set (the Counting chapter), for instance $\binom{5}{2}=10$. A bar over a row of digits, $\overline{d_k\cdots d_1 d_0}$, denotes the number those digits spell out --- $\overline{d_k\cdots d_0} = d_k 10^k + \cdots + d_1\cdot 10 + d_0$ --- so $\overline{407}$ is the number four hundred seven, *not* a product of $4,0,7$; letters like $\overline{3A7B}$ stand for a number with unknown digits $A,B$. (Later, in the fractions section, a bar over the digits *after* a decimal point instead means those digits repeat forever: $0.\overline{3} = 0.333\dots$.) Finally $S(n)$ denotes the **digit sum** of $n$ in base ten: $S(407) = 4+0+7 = 11$.

**Proof shorthand.** The arrows $\Rightarrow$, $\Leftarrow$, and $\iff$ mean "implies", "is implied by", and "if and only if". When a proof of an "if and only if" statement is split into its two directions, they are labelled $(\Rightarrow)$ and $(\Leftarrow)$. A filled square $\blacksquare$ (or the flush-right box) marks the end of a proof, and a check mark $\checkmark$ flags a quick numerical verification.

### The starting point

Everything below rests on one assumption about the integers, which we do not prove because it is essentially the definition of what $\mathbb{Z}$ is.

\begin{definition}[Well-Ordering Principle]
Every non-empty set of non-negative integers has a least element.
\end{definition}

\emph{Example.} The set $\{12, 5, 40, 5\}$ has least element $5$; well-ordering guarantees such a least element for \emph{every} non-empty set of non-negative integers.

This is the same assumption as the Principle of Mathematical Induction, stated and proved equivalent in the Counting chapter's foundations; this chapter simply finds the "least counterexample" phrasing more convenient. It sounds like nothing. It is the engine of the entire chapter. Note that it fails for the rationals — the set of positive rationals has no least element — which is exactly why number theory is about integers.

### The division algorithm

\begin{theorem}[Division Algorithm]
Let $a$ be an integer and $b$ a positive integer. Then there exist \emph{unique} integers $q$ and $r$ with
$$a = qb + r, \qquad 0 \le r < b.$$
\end{theorem}

\begin{proof}
\emph{Existence.} Consider the set
$$S = \{a - qb \;:\; q \in \mathbb{Z}, \; a - qb \ge 0\}.$$
First, $S \ne \varnothing$: take $q = -|a|$. Then $a - qb = a + |a|b \ge a + |a| \ge 0$, using $b \ge 1$. So $S$ contains a non-negative integer.

By well-ordering, $S$ has a least element; call it $r = a - qb$ for some particular $q$. By construction $r \ge 0$.

Suppose $r \ge b$. Then
$$r - b = a - qb - b = a - (q+1)b \ge 0,$$
so $r - b \in S$. But $r - b < r$, contradicting the minimality of $r$. Hence $r < b$.

\emph{Uniqueness.} Suppose $a = q_1b + r_1 = q_2b + r_2$ with $0 \le r_1, r_2 < b$. Subtracting,
$$b(q_1 - q_2) = r_2 - r_1.$$
The right side satisfies $|r_2 - r_1| < b$, since both lie in $[0,b)$. The left side is a multiple of $b$. The only multiple of $b$ with absolute value less than $b$ is $0$. So $r_2 = r_1$, and then $b(q_1-q_2) = 0$ with $b > 0$ gives $q_1 = q_2$.
\end{proof}

\emph{Example.} Dividing $17$ by $5$: $17 = 3\cdot 5 + 2$, with quotient $3$ and remainder $2\in[0,5)$.

That proof is the template for the whole subject: build a set, take its least element, show the minimality forces the property you want. Watch for it below — it recurs.

### Bézout's identity

\begin{definition}
For integers $a, b$ not both zero, $\gcd(a,b)$ is the largest integer dividing both.
\end{definition}

\emph{Example.} $\gcd(12,18)=6$, the largest integer dividing both.

\begin{theorem}[Bézout]
Let $a,b$ be integers, not both zero, and let $d = \gcd(a,b)$. Then there exist integers $x, y$ with
$$ax + by = d.$$
Moreover, $d$ is the \emph{smallest positive integer} expressible in the form $ax+by$.
\end{theorem}

\begin{proof}
Let $S = \{ax + by \;:\; x,y \in \mathbb{Z}\} \cap \mathbb{Z}_{>0}$, the set of positive integers of that form. $S$ is non-empty: one of $\pm a, \pm b$ is positive and has the required form. By well-ordering, $S$ has a least element
$$e = ax_0 + by_0.$$

\emph{Claim: $e \mid a$.} Apply the division algorithm: $a = qe + r$ with $0 \le r < e$. Then
$$r = a - qe = a - q(ax_0 + by_0) = a(1 - qx_0) + b(-qy_0),$$
which is again of the form $ax + by$. If $r > 0$, then $r \in S$ and $r < e$, contradicting minimality. So $r = 0$, i.e. $e \mid a$. The same argument gives $e \mid b$.

So $e$ is a common divisor of $a$ and $b$, whence $e \le d$.

Conversely, $d \mid a$ and $d \mid b$, so $d \mid (ax_0 + by_0) = e$. Since $e > 0$, this gives $d \le e$.

Therefore $d = e$, which proves both claims at once.
\end{proof}

\emph{Example.} For $a=12$, $b=18$: $\gcd=6$, and $6 = 12\cdot(-1) + 18\cdot 1$. No smaller positive value is attainable, since $12x+18y$ is always a multiple of $6$.

\begin{corollary}
Every common divisor of $a$ and $b$ divides $\gcd(a,b)$.
\end{corollary}

\begin{proof}
If $c \mid a$ and $c \mid b$ then $c \mid ax_0 + by_0 = d$.
\end{proof}

\emph{Example.} The common divisors of $12$ and $18$ are $1,2,3,6$, and every one of them divides $\gcd(12,18)=6$.

This corollary is stronger than the definition, and worth pausing on. We *defined* $\gcd$ as the largest common divisor — a statement about size. Bézout upgrades it to a statement about divisibility: the gcd is not merely the biggest common divisor, it is a *multiple of every* common divisor. Those are different claims, and the second is the useful one.

### Euclid's lemma

\begin{theorem}[Euclid's Lemma]
Let $p$ be prime. If $p \mid ab$, then $p \mid a$ or $p \mid b$.
\end{theorem}

\begin{proof}
Suppose $p \nmid a$. Since $p$ is prime, its only positive divisors are $1$ and $p$; as $p \nmid a$, the only common positive divisor of $p$ and $a$ is $1$, so $\gcd(p,a) = 1$.

By Bézout, there are integers $x,y$ with
$$px + ay = 1.$$
Multiply through by $b$:
$$pbx + aby = b.$$
Now $p \mid pbx$ trivially, and $p \mid ab$ by hypothesis so $p \mid aby$. Hence $p$ divides the sum, which is $b$.
\end{proof}

\emph{Example.} $5 \mid 6\cdot 35 = 210$, and indeed $5\mid 35$. (The primality matters: $6\mid 4\cdot 9$ but $6$ divides neither factor.)

This is the crux of the whole subject, and it is worth stressing to a student how easily it could fail. The statement is *not* true for composite moduli: $6 \mid 4 \cdot 9$ but $6 \nmid 4$ and $6 \nmid 9$. Primality is doing real work, and Bézout is where it enters.

### The fundamental theorem of arithmetic

\begin{theorem}[Unique Factorization]
Every integer $n > 1$ can be written as a product of primes, and this factorization is unique up to the order of the factors.
\end{theorem}

\begin{proof}
\emph{Existence.} Suppose not, and let $n$ be the least integer $> 1$ with no prime factorization (well-ordering again). $n$ is not prime, else it is its own factorization. So $n = ab$ with $1 < a, b < n$. By minimality, $a$ and $b$ each have prime factorizations; concatenating them factors $n$. Contradiction.

\emph{Uniqueness.} Suppose some integer $>1$ has two distinct factorizations, and let $n$ be the least such:
$$n = p_1p_2\cdots p_r = q_1q_2\cdots q_s.$$
Now $p_1 \mid n = q_1(q_2\cdots q_s)$. By Euclid's lemma applied repeatedly, $p_1 \mid q_j$ for some $j$. But $q_j$ is prime and $p_1 > 1$, so $p_1 = q_j$. Cancel that common factor from both sides:
$$n/p_1 = p_2\cdots p_r = q_1\cdots \widehat{q_j} \cdots q_s.$$
If $n/p_1 > 1$, it is smaller than $n$ and has two distinct factorizations, contradicting minimality. If $n/p_1 = 1$, both sides are empty products and the original factorizations were identical. Either way, contradiction.
\end{proof}

\emph{Example.} $60 = 2^2\cdot 3\cdot 5$, and no other multiset of primes multiplies to $60$.

Now, and only now, we may write
$$n = p_1^{a_1}p_2^{a_2}\cdots p_r^{a_r}$$
and speak of *the* exponents $a_i$ as well-defined functions of $n$. Every formula in divisor counting depends on that.

\begin{definition}[$p$-adic valuation]
For prime $p$ and non-zero integer $n$, write $v_p(n)$ for the exponent of $p$ in the factorization of $n$.
\end{definition}

\emph{Example.} $v_2(48)=4$ and $v_3(48)=1$, since $48 = 2^4\cdot 3$.

This notation pays for itself immediately, because it converts multiplicative statements into additive ones:
$$v_p(mn) = v_p(m) + v_p(n), \qquad m \mid n \iff v_p(m) \le v_p(n) \text{ for all } p.$$
That second equivalence is the single most useful reformulation of divisibility in the chapter. Divisibility is a statement about *every prime at once*, and once a student sees it that way, gcd and lcm stop being algorithms and become obvious.

---

## Prime Factorization, Divisor Count, Divisor Sum

\begin{trigger}
"How many divisors," "sum of the divisors," "how many factors." Any question about the multiplicative structure of a specific integer. Also: perfect squares, perfect cubes, and any problem where the answer depends on \emph{which} primes appear rather than how big $n$ is.
\end{trigger}

### Theory

\begin{definition}[The divisor functions]
For a positive integer $n$, let $d(n)$ be the number of positive divisors of $n$, and $\sigma(n)$ the sum of them. So $d(12) = 6$, counting $1,2,3,4,6,12$, and $\sigma(12) = 28$. Some books write $\tau(n)$ for $d(n)$; this book does not.
\end{definition}

\begin{theorem}[Divisor count]
If $n = p_1^{a_1}\cdots p_r^{a_r}$, then
$$d(n) = \prod_{i=1}^{r}(a_i+1).$$
\end{theorem}

\begin{proof}
By unique factorization, every positive divisor $m \mid n$ has the form $m = p_1^{b_1}\cdots p_r^{b_r}$ with $0 \le b_i \le a_i$. Indeed:

($\Rightarrow$) If $m \mid n$, then $v_p(m) \le v_p(n)$ for every prime $p$, so $m$ uses only the primes $p_i$, with exponents at most $a_i$.

($\Leftarrow$) Conversely any such $m$ divides $n$, since $n/m = \prod p_i^{a_i - b_i}$ is an integer.

So divisors correspond exactly to tuples $(b_1,\dots,b_r)$ with $0 \le b_i \le a_i$, and the correspondence is injective precisely because factorization is unique. Each $b_i$ has $a_i+1$ choices, independently. By the multiplication principle (the Counting chapter), the count is $\prod(a_i+1)$.
\end{proof}

\emph{Example.} $d(12)=d(2^2\cdot 3)=(2+1)(1+1)=6$, matching the divisors $1,2,3,4,6,12$.

Notice what the proof needed: uniqueness, to know the map is injective. Without it the "count" would overcount.

\begin{theorem}[Divisor sum]
With $n$ as above,
$$\sigma(n) = \prod_{i=1}^{r}\left(1 + p_i + p_i^2 + \cdots + p_i^{a_i}\right) = \prod_{i=1}^{r}\frac{p_i^{a_i+1}-1}{p_i-1}.$$
\end{theorem}

\begin{proof}
Expand the product $\prod_i (1 + p_i + \cdots + p_i^{a_i})$ by the distributive law. Each term of the expansion is obtained by choosing one summand $p_i^{b_i}$ from each factor and multiplying, giving $\prod p_i^{b_i}$ with $0 \le b_i \le a_i$. By the bijection established above, these terms are exactly the divisors of $n$, each appearing exactly once. So the product equals the sum of the divisors. The closed form is the geometric series sum from the Algebra chapter.
\end{proof}

\emph{Example.} $\sigma(12)=(1+2+4)(1+3)=7\cdot 4 = 28$.

\begin{corollary}[Parity of the divisor count]
$n$ is a perfect square $\iff$ $d(n)$ is odd.
\end{corollary}

\begin{proof}
$d(n) = \prod(a_i+1)$ is odd iff every $a_i+1$ is odd iff every $a_i$ is even iff $n$ is a square.
\end{proof}

\emph{Example.} $d(36)=9$ is odd and $36=6^2$; $d(12)=6$ is even and $12$ is not a square.

There is a second proof worth showing a student, because it is more memorable and generalizes. Look at the map $m \mapsto n/m$. If $m$ divides $n$, then $n/m$ is a positive integer that also divides $n$, so this map sends the divisor set to itself; and applying it twice returns $m$, so it is its own inverse. A map that is its own inverse is automatically a bijection --- it pairs the divisors of $n$ off against each other, two at a time, \emph{except} where a divisor is paired with itself. That happens exactly when $m = n/m$, i.e. $m^2 = n$, which has a solution iff $n$ is a perfect square, and then exactly one. So the divisors split into two-element pairs plus at most one leftover, and $d(n)$ is odd iff the leftover exists iff $n$ is a square. This is the Counting chapter's involution method doing number theory: to understand a set, pair its elements with a self-inverse map and account separately for the fixed points. The same pairing is about to prove the next result, and it returns once more in the worked examples.

\begin{corollary}[Divisor product]
The product of all positive divisors of $n$ is $n^{d(n)/2}$.
\end{corollary}

\begin{proof}
Let $P = \prod_{m \mid n} m$. The map $m \mapsto n/m$ is a bijection of the divisor set onto itself, established just above. So as $m$ runs over all divisors of $n$, the quantity $n/m$ runs over exactly the same divisors, each once --- which means
$$\prod_{m \mid n} \frac{n}{m} = \prod_{m \mid n} m = P,$$
the two products having identical factors listed in a different order. Now multiply $P$ by this equal copy of itself, and pair up the factor $m$ from the first product with the factor $n/m$ from the second:
$$P^2 = \prod_{m\mid n} m \cdot \prod_{m \mid n} \frac{n}{m} = \prod_{m \mid n} \left(m \cdot \frac{n}{m}\right) = \prod_{m \mid n} n = n^{d(n)},$$
because each paired factor collapses to $m \cdot \frac{n}{m} = n$, and there are $d(n)$ of them. Taking the positive square root gives $P = n^{d(n)/2}$.

One subtlety is worth a sentence, because a sharp student will ask. When $d(n)$ is odd the exponent $d(n)/2$ is a half-integer --- yet $P$ is a product of integers and so must itself be an integer. There is no contradiction: an odd $d(n)$ forces $n$ to be a perfect square (the parity corollary above), and then $n^{d(n)/2} = \big(\sqrt{n}\,\big)^{d(n)}$ with $\sqrt{n}$ an integer. The half-power is honest.
\end{proof}

\emph{Example.} The divisors of $12$ multiply to $12^{d(12)/2}=12^{3}=1728$; directly, $1\cdot 2\cdot 3\cdot 4\cdot 6\cdot 12 = 1728$.

\begin{definition}[Multiplicative function]
$f$ is \emph{multiplicative} if $f(mn) = f(m)f(n)$ whenever $\gcd(m,n)=1$.
\end{definition}

\emph{Example.} $d$ is multiplicative: $d(12)=d(4)\,d(3)=3\cdot 2 = 6$, since $\gcd(4,3)=1$.

Both $d$ and $\sigma$ are multiplicative — visible immediately from their product formulas, since coprime $m,n$ have disjoint prime supports. This is why the contest can ask about $d(2024)$ without you ever computing all 16 divisors: you factor, then multiply small numbers.

### Worked examples

\begin{example}
\emph{How many positive divisors does $360$ have, and what is their sum?}

$360 = 2^3\cdot 3^2 \cdot 5$.
$$d(360) = (3+1)(2+1)(1+1) = 4\cdot 3\cdot 2 = 24$$
$$\sigma(360) = (1+2+4+8)(1+3+9)(1+5) = 15\cdot 13\cdot 6 = 1170$$
\end{example}

\begin{example}
\emph{What is the smallest positive integer with exactly 15 divisors?}

We need $\prod(a_i+1) = 15$. The factorizations of 15 into integers $\ge 2$ are $15$ and $3\times 5$.

- One prime: exponent 14, smallest is $2^{14} = 16384$.
- Two primes: exponents $\{2,4\}$. To minimize, put the \emph{larger} exponent on the \emph{smaller} prime: $2^4\cdot 3^2 = 144$. (The alternative $2^2\cdot 3^4 = 324$ is larger.)

Answer: $144$.

The principle generalizes and is worth stating: to minimize an integer with a prescribed exponent multiset, assign exponents in decreasing order to primes in increasing order. Reason: swapping a larger exponent onto a smaller prime always decreases the product.
\end{example}

\begin{example}
\emph{How many positive divisors of $2^4\cdot 3^5\cdot 5^2$ are perfect squares?}

A divisor $2^{b_1}3^{b_2}5^{b_3}$ is a square iff every $b_i$ is even. Even choices: $b_1 \in \{0,2,4\}$ (3 options), $b_2 \in \{0,2,4\}$ (3 options — note $b_2 \le 5$ so 4 is the largest even value), $b_3 \in \{0,2\}$ (2 options).
$$3\cdot 3\cdot 2 = 18$$

General formula, worth deriving once: the number of square divisors is $\prod \left(\lfloor a_i/2\rfloor + 1\right)$.
\end{example}

\begin{example}
\emph{Find the sum of the reciprocals of the divisors of 360.}

$$\sum_{m \mid n} \frac{1}{m} = \sum_{m\mid n}\frac{1}{n/m} = \frac{1}{n} \sum_{m \mid n} m = \frac{\sigma(n)}{n}$$
using the pairing $m \leftrightarrow n/m$ once more. So the answer is $\frac{1170}{360} = \frac{13}{4}$.

Three problems in this archetype have now been solved by the same involution. That is not a coincidence; it is the archetype.
\end{example}

### Isomorphs

1. How many positive divisors does 2024 have? What is their sum?
2. What is the smallest positive integer with exactly 12 divisors?
3. How many divisors of $6^6$ are perfect cubes?
4. Find the product of all positive divisors of 36.
5. For how many $n \le 100$ is $d(n)$ odd?
6. If $d(n) = 6$ and $n$ is odd, what are the possible forms of $n$?
7. Find the smallest positive integer with exactly 20 divisors.
8. How many positive divisors does $10!$ have?
9. Find $\sigma(360)$.
10. How many divisors of $6^8$ are perfect squares?
11. How many divisors of $2^5 3^4 5^2$ are perfect cubes?
12. Find the product of the divisors of 60.
13. For how many $n\le100$ is $d(n)=4$?
14. Find the smallest $n$ with $\sigma(n)=42$.
15. How many divisors of $2024$ exceed $\sqrt{2024}$?
16. Find the sum of the odd divisors of 720.
17. How many ordered pairs $(a,b)$ have $ab=720$?
18. How many unordered pairs $\{a,b\}$ with $a\ne b$ have $ab=720$?
19. Find the smallest $n$ such that $n$ has exactly 6 divisors and $n$ is odd.
20. How many divisors does $12^{10}$ have?
21. Find the number of divisors of $n=2^a3^b$ that are divisible by 6, for $a=b=5$.
22. For how many $n\le 50$ is $d(n)$ odd?
23. Find $\sigma(2^{10})$.
24. How many positive integers $n\le200$ have exactly 3 divisors?
25. Find the largest divisor of $2024$ that is coprime to 22.
26. How many divisors of $30^4$ are \emph{not} divisors of $20^3$?
27. Find the smallest positive integer with exactly $15$ divisors.
28. How many divisors of $2^4\cdot3^3\cdot5^2$ are perfect squares?
29. Find the sum of the divisors of $360$ that are divisible by $6$.
30. Find the smallest $n$ with exactly $12$ divisors that is divisible by $12$.
31. How many positive integers less than $100$ have an odd number of divisors?

**Confusable with.** *Legendre's Formula*. Counting divisors of $n$ reads exponents off a factorization you already possess; Legendre's formula *produces* the exponent for a number ($n!$) you could never factor by hand.

---

## GCD, LCM, and the Euclidean Algorithm

\begin{trigger}
"Greatest common divisor," "least common multiple," "relatively prime," "in lowest terms." Also: gears meshing, lights blinking, runners lapping. Also: an expression like $\gcd(n^2+3, n+1)$ where a \emph{variable} appears.
\end{trigger}

### Theory

\begin{theorem}[Valuation description]
For positive integers $a,b$ and every prime $p$:
$$v_p(\gcd(a,b)) = \min(v_p(a), v_p(b)), \qquad v_p(\mathrm{lcm}(a,b)) = \max(v_p(a), v_p(b)).$$
\end{theorem}

\begin{proof}
$m \mid a$ and $m \mid b$ iff $v_p(m) \le v_p(a)$ and $v_p(m) \le v_p(b)$ for all $p$, i.e. iff $v_p(m) \le \min(v_p(a),v_p(b))$ for all $p$. The largest such $m$ takes equality everywhere. The lcm argument is dual.
\end{proof}

\emph{Example.} $\gcd(12,18)$: at $p=2$, $\min(2,1)=1$; at $p=3$, $\min(1,2)=1$; so $\gcd=2\cdot 3=6$, and the maxima give $\mathrm{lcm}=2^2 3^2 = 36$.

\begin{corollary}
$\gcd(a,b)\cdot \mathrm{lcm}(a,b) = ab.$
\end{corollary}

\begin{proof}
For each prime $p$, compare valuations of both sides:
$$v_p(\text{LHS}) = \min(v_p(a),v_p(b)) + \max(v_p(a),v_p(b)) = v_p(a)+v_p(b) = v_p(ab),$$
using the identity $\min(x,y)+\max(x,y) = x+y$. Two positive integers with equal valuations at every prime are equal, by unique factorization.
\end{proof}

\emph{Example.} $\gcd(12,18)\cdot\mathrm{lcm}(12,18)=6\cdot 36 = 216 = 12\cdot 18$.

That last sentence is the workhorse. **To prove two positive integers are equal, show their valuations agree at every prime.** It reduces multiplicative identities to statements about $\min$, $\max$, and $+$ on integers, which are trivial.

\begin{theorem}[Euclidean algorithm]
For $b > 0$, $\gcd(a,b) = \gcd(b,\, a \bmod b)$.
\end{theorem}

\begin{proof}
Write $a = qb + r$. If $c \mid b$ and $c \mid r$, then $c \mid qb + r = a$. Conversely if $c\mid a$ and $c \mid b$, then $c \mid a - qb = r$. So the pairs $(a,b)$ and $(b,r)$ have \emph{exactly the same set of common divisors}, hence the same greatest one.
\end{proof}

\emph{Example.} $\gcd(48,18)=\gcd(18,12)=\gcd(12,6)=\gcd(6,0)=6$.

\begin{corollary}[Termination]
The algorithm terminates.
\end{corollary}

\begin{proof}
The second argument strictly decreases and stays non-negative: $0 \le r < b$. A strictly decreasing sequence of non-negative integers is finite, by well-ordering.
\end{proof}

\emph{Example.} The remainders in computing $\gcd(48,18)$ are $48,18,12,6,0$ --- strictly decreasing, so the process must stop.

\begin{proposition}[The subtraction principle]
$\gcd(a,b) = \gcd(a, b-a)$, and more generally $\gcd(a,b) \mid (ma+nb)$ for all integers $m,n$.
\end{proposition}

\begin{proof}
Identical to the above: $c$ divides both $a,b$ iff it divides both $a, b-a$. The general statement is immediate since $d \mid a$ and $d\mid b$ give $d \mid ma+nb$.
\end{proof}

\emph{Example.} $\gcd(15,6)=\gcd(9,6)=\gcd(3,6)=3$, subtracting the smaller argument from the larger each time.

This proposition is the tactical heart of the archetype. **When two expressions in a variable appear inside a gcd, subtract multiples of one from the other to eliminate the variable.**

### Worked examples

\begin{example}
\emph{Compute $\gcd(1071, 462)$.}

$1071 = 2\cdot 462 + 147$
$462 = 3\cdot 147 + 21$
$147 = 7\cdot 21 + 0$

So $\gcd = 21$. Then $\mathrm{lcm} = \frac{1071\cdot 462}{21} = 1071 \cdot 22 = 23562$.
\end{example}

\begin{example}
\emph{Find $\gcd(n^2+3,\; n+1)$ as a function of $n$.}

Reduce the first argument modulo the second. Since $n \equiv -1 \pmod{n+1}$,
$$n^2 + 3 \equiv (-1)^2 + 3 = 4 \pmod{n+1}.$$
Equivalently, $n^2+3 - (n-1)(n+1) = 4$. So
$$\gcd(n^2+3, n+1) = \gcd(4, n+1),$$
which is $4$, $2$, or $1$ according as $n+1$ is divisible by 4, by 2 only, or is odd. The variable is gone and the problem is finite.
\end{example}

\begin{example}
\emph{Find all pairs $a<b$ with $\gcd(a,b)=6$ and $\mathrm{lcm}(a,b)=36$.}

Write $a = 6x$, $b = 6y$ with $\gcd(x,y)=1$ (dividing out the gcd always leaves coprime cofactors — check the valuations). Then
$$\mathrm{lcm}(a,b) = \frac{ab}{\gcd} = \frac{36xy}{6} = 6xy = 36 \implies xy = 6.$$
Coprime pairs with $xy = 6$ and $x<y$: $(1,6)$ and $(2,3)$. So $(a,b) \in \{(6,36),\,(12,18)\}$.
\end{example}

\begin{example}
\emph{Prove $\gcd(2^m - 1,\, 2^n-1) = 2^{\gcd(m,n)}-1$.}

Suppose $m = qn + r$. Then
$$2^m - 1 = 2^{qn+r} - 1 = 2^r\left(2^{qn}-1\right) + \left(2^r - 1\right).$$
Now $2^n - 1 \mid 2^{qn}-1$ (since $x-1 \mid x^q - 1$ with $x = 2^n$). So modulo $2^n-1$,
$$2^m - 1 \equiv 2^r - 1.$$
Hence $\gcd(2^m-1, 2^n-1) = \gcd(2^n-1, 2^r-1)$. The exponents are running the Euclidean algorithm on $(m,n)$. It terminates at $\gcd(m,n)$, giving $2^{\gcd(m,n)}-1$.

This is a beautiful example of \emph{transporting} an algorithm: the Euclidean algorithm on exponents drives a gcd computation on huge numbers. For instance $\gcd(2^{100}-1, 2^{60}-1) = 2^{20}-1 = 1048575$.
\end{example}

### Isomorphs

1. Compute $\gcd(1234, 4321)$ by the Euclidean algorithm.
2. Find integers $x,y$ with $1071x + 462y = 21$. (Run the algorithm backwards.)
3. Find $\gcd(n^2+n+1,\; n+2)$ as a function of $n$.
4. If $\gcd(a,b) = 12$ and $ab = 3456$, find $\mathrm{lcm}(a,b)$.
5. Two lights blink every 12 and 18 seconds, together at $t=0$. When next together?
6. Prove that $\gcd(a, a+2) \in \{1,2\}$, and determine when each occurs.
7. Find $\gcd(2024, 1798)$.
8. Find $\operatorname{lcm}(84,132)$.
9. How many ordered pairs $(a,b)$ of positive integers satisfy $\gcd(a,b)=6$ and $\operatorname{lcm}(a,b)=210$?
10. Find $\gcd(n^2+3n+2,\ n+1)$ for every $n$.
11. How many pairs $(a,b)$ with $1\le a,b\le30$ have $\gcd(a,b)=5$?
12. Find $\gcd(2^{12}-1,\ 2^{18}-1)$.
13. Find integers $x,y$ with $17x+5y=1$.
14. Find the smallest positive integer expressible as $91x+65y$ with $x,y\in\mathbb{Z}$.
15. Find $\gcd(F_{12},F_{18})$, where $F_1=F_2=1$ and $F_n=F_{n-1}+F_{n-2}$ (the Fibonacci numbers).
16. How many $n\le100$ satisfy $\gcd(n,100)=1$?
17. Find $\operatorname{lcm}(1,2,\dots,10)$.
18. If $\gcd(a,b)=12$ and $ab=2160$, find $\operatorname{lcm}(a,b)$.
19. Find $\gcd(3^{100}-1,\ 3^{60}-1)$.
20. How many pairs $(a,b)$ with $a,b\le20$ are coprime?
21. Find the number of pairs $(a,b)$ of positive integers with $\operatorname{lcm}(a,b)=72$.
22. Find $\gcd(n,n+2)$, distinguishing the cases $n$ even and $n$ odd.
23. Find the smallest $n>1$ with $\gcd(n,2024)=1$.
24. If $a+b=91$ and $\gcd(a,b)=7$, how many ordered pairs $(a,b)$ of positive integers?
25. Find $\operatorname{lcm}(a,b)$ if $a=2^3 3^5 7$ and $b=2^5 3^2 5$.
26. How many divisors are common to 480 and 720?
27. Find $\gcd(2^{60}-1,\,2^{48}-1)$.
28. If $\gcd(a,b)=6$ and $\mathrm{lcm}(a,b)=210$, how many ordered pairs $(a,b)$?
29. Find $\gcd(n^2+1,\;n+1)$ for even $n$.
30. Find $\gcd(F_{15},F_{20})$ where $F$ is Fibonacci ($F_1=F_2=1$).
31. The lcm of $1,2,\dots,10$ is $2520$. Find the lcm of $1,2,\dots,12$.

**Confusable with.** *Linear Diophantine Equations*. If the problem asks for integers $x,y$ with $ax+by=c$, the gcd is the *gatekeeper* (Bézout tells you when solutions exist) but not the answer. That's linear Diophantine equations.

---

## Modular Arithmetic

\begin{trigger}
"Remainder when divided by," "the last two digits," "$\equiv$." Also, silently: any repeating cycle, a clock, days of the week.
\end{trigger}

### Theory

\begin{definition}[Congruence]
$a \equiv b \pmod m$ means $m \mid (a-b)$.
\end{definition}

\emph{Example.} $17\equiv 5\pmod 6$, since $6\mid(17-5)=12$.

Equivalently, and this is the form worth carrying in your head, $a \equiv b \pmod m$ exactly when $a$ and $b$ leave the same remainder on division by $m$. The two descriptions agree for a short reason: write $a = q_1 m + r_1$ and $b = q_2 m + r_2$ with $0 \le r_1, r_2 < m$, so that $a - b = (q_1 - q_2)m + (r_1 - r_2)$. Then $m \mid (a-b)$ if and only if $m \mid (r_1 - r_2)$, and since $|r_1 - r_2| < m$ the only multiple of $m$ available is $0$ --- so the condition is exactly $r_1 = r_2$.

\begin{proposition}[Congruence is an equivalence relation]
For fixed $m$, $\equiv$ is reflexive, symmetric, and transitive.
\end{proposition}

\begin{proof}
$m \mid 0 = a - a$. If $m \mid a-b$ then $m \mid b-a$. If $m \mid a-b$ and $m\mid b-c$ then $m \mid (a-b)+(b-c) = a-c$.
\end{proof}

\emph{Example.} Mod $6$: $5\equiv 5$; $5\equiv 11$ forces $11\equiv 5$; and $5\equiv 11$ with $11\equiv 17$ gives $5\equiv 17$.

So $\mathbb{Z}$ splits into $m$ residue classes, and by the division algorithm each class has exactly one representative in $\{0,1,\dots,m-1\}$.

\begin{theorem}[Congruences respect $+,-,\times$]
If $a\equiv b$ and $c \equiv d \pmod m$, then $a+c\equiv b+d$, $a - c \equiv b-d$, and $ac \equiv bd \pmod m$.
\end{theorem}

\begin{proof}
Write $a = b+km$, $c = d+\ell m$. Then $a+c = (b+d) + (k+\ell)m$, giving the first. For the product,
$$ac = (b+km)(d+\ell m) = bd + m(b\ell + dk + k\ell m),$$
so $m \mid ac - bd$.
\end{proof}

\emph{Example.} Mod $5$, from $7\equiv 2$ and $8\equiv 3$: sum $7+8=15\equiv 0=2+3$; product $7\cdot 8 = 56\equiv 1 \equiv 2\cdot 3$.

\begin{corollary}
If $a \equiv b \pmod m$ then $a^k \equiv b^k \pmod m$ for every $k \ge 1$, and $P(a) \equiv P(b) \pmod m$ for every polynomial $P$ with integer coefficients.
\end{corollary}

\begin{proof}
Induct using the product rule; the polynomial statement follows by combining with the sum rule.
\end{proof}

\emph{Example.} $7\equiv 2\pmod 5$, so $7^3 = 343 \equiv 2^3 = 8\equiv 3\pmod 5$.

That corollary is quietly enormous. It says you may replace any integer by its remainder *anywhere inside a polynomial expression*. It is the license behind "reduce early and reduce often."

\begin{theorem}[Cancellation]
If $ka \equiv kb \pmod m$, then
$$a \equiv b \pmod{\tfrac{m}{\gcd(k,m)}}.$$
In particular, if $\gcd(k,m)=1$ then $a \equiv b \pmod m$.
\end{theorem}

\begin{proof}
Let $g = \gcd(k,m)$, and write $k = gk'$, $m = gm'$ with $\gcd(k',m')=1$. From $m \mid k(a-b)$ we get $gm' \mid gk'(a-b)$, so $m' \mid k'(a-b)$. Since $\gcd(k',m')=1$, Bézout gives $k'x + m'y = 1$; multiplying by $(a-b)$ shows $m' \mid (a-b)$ — because $m'$ divides $k'(a-b)$ and $m'(a-b)$, hence their combination $(a-b)$.
\end{proof}

This theorem is the one students most need. Division is *not* generally legal mod $m$. The counterexample to keep in mind: $6 \equiv 2 \pmod 4$, but cancelling 2 gives $3\equiv 1\pmod 4$, which is false. The theorem explains exactly what went wrong — $\gcd(2,4)=2$, so the modulus must shrink to 2, and indeed $3\equiv 1 \pmod 2$.

\begin{definition}[Inverse]
An \emph{inverse} of $a$ modulo $m$ is an integer $x$ with $ax\equiv 1 \pmod m$. When it exists it is unique modulo $m$, and is written $a^{-1}$.
\end{definition}

\emph{Example.} $3^{-1}\equiv 2\pmod 5$, since $3\cdot 2 = 6\equiv 1$.

\begin{proposition}[When the inverse exists]
$a$ has an inverse modulo $m$ if and only if $\gcd(a,m)=1$, and then the inverse is unique modulo $m$.
\end{proposition}

\begin{proof}
If $\gcd(a,m)=1$, Bézout gives integers $x,y$ with $ax+my=1$, so $ax\equiv1\pmod m$ and $x$ is an inverse. Conversely if $ax\equiv1\pmod m$ then $ax - 1 = mk$ for some $k$, so $ax - mk = 1$, and any common divisor of $a$ and $m$ divides 1 — hence $\gcd(a,m)=1$.

For uniqueness, suppose $ax\equiv ay\equiv1$. Multiplying $ax \equiv 1$ by $y$ gives $axy \equiv y$, and multiplying $ay\equiv1$ by $x$ gives $axy\equiv x$; so $x\equiv y \pmod m$.
\end{proof}

\emph{Example.} $\gcd(3,10)=1$, so $3$ is invertible mod $10$: $3^{-1}\equiv 7$, as $3\cdot 7 = 21\equiv 1$.

**Without the coprimality condition the notation $a^{-1}$ is meaningless, not merely unhelpful.** There is no $x$ with $2x\equiv1\pmod4$, because $2x$ is always even and $1$ is not: writing $2^{-1}$ mod 4 names an object that does not exist.

### Strategy

Three habits, in order of value:

1. **Reduce early.** Never compute $7^{100}$ and then take a remainder.
2. **Use negative representatives.** Mod 7, write $6 \equiv -1$; then $6^{100}\equiv 1$ instantly. Mod 13, write $12 \equiv -1$ and $11 \equiv -2$. Halving the size of your numbers halves your error rate.
3. **Factor the modulus.** To work mod 36, work mod 4 and mod 9 separately and reassemble (the Chinese Remainder Theorem). Small moduli are easy; large ones are not.

### Worked examples

\begin{example}
\emph{Find the remainder when $7^{100}$ is divided by 5.}

$7\equiv 2\pmod 5$. Powers of 2 mod 5: $2,4,3,1$, then repeat — period 4. Since $100 \equiv 0 \pmod 4$, we are at the end of a cycle: $7^{100}\equiv 2^{100}\equiv 1 \pmod 5$.
\end{example}

\begin{example}
\emph{Find the remainder when $2^{100}$ is divided by 7, twice — once by cycling, once by a trick.}

\emph{Cycling:} $2,4,1,2,4,1,\dots$ — period 3. $100 \equiv 1 \pmod 3$, so $2^{100}\equiv 2$.

\emph{Trick:} $2^3 = 8 \equiv 1 \pmod 7$, so $2^{100} = 2^{99}\cdot 2 = (2^3)^{33}\cdot 2 \equiv 1^{33}\cdot 2 = 2$.

The second is the same computation with the structure made explicit: \emph{find a small power that is $\equiv 1$, then reduce the exponent modulo that.} This is Fermat and Euler in embryo.
\end{example}

\begin{example}
\emph{Show that $n^2 \equiv 0$ or $1 \pmod 4$ for every integer $n$.}

Every $n$ is $\equiv 0,1,2,3 \pmod 4$. Square each: $0,1,4\equiv 0,9\equiv 1$. So the squares are $\{0,1\}$.

Only four cases needed to be checked — not infinitely many — because congruence respects squaring. That reduction from infinite to finite is the entire power of the method.
\end{example}

\begin{example}
\emph{Solve $7x \equiv 3\pmod{10}$.}

$\gcd(7,10)=1$, so 7 is invertible. $7\cdot 3 = 21 \equiv 1$, so $7^{-1}\equiv 3$. Multiply both sides by 3:
$$x \equiv 9 \pmod{10}.$$
Check: $7\cdot 9 = 63 \equiv 3$ \checkmark
\end{example}

### Isomorphs

1. Remainder when $3^{2026}$ is divided by 7.
2. What day of the week is 1000 days after a Tuesday?
3. Find the last two digits of $7^{2026}$.
4. Solve $6x \equiv 4 \pmod{10}$. (Careful: $\gcd(6,10) = 2$. How many solutions mod 10?)
5. Show $n^3 \equiv 0, 1,$ or $-1 \pmod 9$ for all $n$.
6. Find the inverse of 17 mod 43.
7. Find the remainder when $2^{100}$ is divided by 7.
8. Find the last two digits of $7^{2024}$.
9. Find the remainder when $1!+2!+\cdots+100!$ is divided by 15.
10. Solve $5x\equiv3\pmod{11}$.
11. Find the remainder when $3^{2024}$ is divided by 100.
12. What is $2024^{2024}\bmod 9$?
13. Find all $x$ with $x^2\equiv1\pmod{24}$, $0\le x<24$.
14. Find the remainder when $10^{100}$ is divided by 7.
15. Find the last digit of $7^{7^7}$.
16. Solve $6x\equiv4\pmod{10}$.
17. Find $2^{-1}\bmod 17$.
18. What is the remainder when $12345^{6789}$ is divided by 11?
19. Find the remainder when $5^{30}$ is divided by 13.
20. Show $n^5\equiv n\pmod{30}$ for all $n$. Verify for $n=7$.
21. Find the remainder when $2^{2024}+3^{2024}$ is divided by 5.
22. Find all residues $r$ with $r^3\equiv r\pmod 9$, $0\le r<9$.
23. Find the remainder of $\underbrace{11\cdots1}_{2024}$ modulo 9.
24. Solve the system $x\equiv2\pmod5$, $x\equiv3\pmod5$. How many solutions?
25. Find the remainder when $9^{100}$ is divided by 8.
26. Find the smallest positive $n$ with $n\equiv1\pmod3$, $n\equiv2\pmod4$, $n\equiv3\pmod5$.
27. Find the remainder when $7^{100}$ is divided by $13$.
28. Find the last two digits of $3^{1000}$.
29. Find the remainder when $2^{2026}$ is divided by $100$.
30. Compute $50!\bmod 53$.
31. Find the remainder when $1!+2!+\cdots+100!$ is divided by $12$.

**Confusable with.** *Cyclicity of Powers*. Last-digit problems are mod-10 problems and nothing more; they feel different only because they are phrased in the language of digits.

---

## Cyclicity of Powers

\begin{trigger}
"Units digit of," "last digit of $n^k$" for large $k$.
\end{trigger}

### Theory

This is modular arithmetic with $m=10$, but it earns its own entry because it appears constantly and because the structure can be tabulated once and reused forever.

\begin{proposition}
The units digit of $n^k$ depends only on the units digit of $n$ and on $k$.
\end{proposition}

\begin{proof}
The units digit of $x$ is $x \bmod 10$, and $n \equiv n' \pmod{10} \Rightarrow n^k \equiv (n')^k \pmod{10}$.
\end{proof}

\emph{Example.} $13^4$ and $3^4=81$ share the units digit $1$, because $13\equiv 3\pmod{10}$.

\begin{theorem}[The cycles]
For each digit $d$, the sequence $d^1, d^2, d^3,\dots \pmod{10}$ is eventually periodic with period dividing 4:
\begin{center}
\begin{tabular}{cll}
$d$ & cycle & length \\ \hline
$0,1,5,6$ & $d$ & 1 \\
$4$ & $4,6$ & 2 \\
$9$ & $9,1$ & 2 \\
$2$ & $2,4,8,6$ & 4 \\
$3$ & $3,9,7,1$ & 4 \\
$7$ & $7,9,3,1$ & 4 \\
$8$ & $8,4,2,6$ & 4 \\
\end{tabular}
\end{center}
\end{theorem}

\begin{proof}
Direct computation for each $d$. But the \emph{reason} every length divides 4 is Euler's theorem, which is stated and proved later in this chapter — this remark is a forward reference, and the computation above does not depend on it. Euler's theorem says that for $\gcd(d,10)=1$ we have $d^{\varphi(10)} \equiv 1 \pmod{10}$, where $\varphi(n)$ counts the integers in $\{1,\dots,n\}$ coprime to $n$. Since $\varphi(10) = 4$ — the integers $1,3,7,9$ — this reads $d^4\equiv1$, and the order divides 4. The digits $0,2,4,5,6,8$ are not coprime to 10, so Euler does not apply — yet they still cycle with period dividing 4 after the first step, which one checks by hand.
\end{proof}

**The procedure, and its trap.** To find the units digit of $d^k$: reduce $k$ modulo the cycle length $L$, then read entry number $(k \bmod L)$ of the cycle — using entry $L$ when $k \equiv 0$. That last clause is an off-by-one, because the cycle is indexed from exponent 1, not 0. It is the single most common error in this archetype, and it deserves to be stated as a rule and drilled.

**A word the isomorphs will use: order.** The length of the repeating cycle of $a$ modulo $m$ has a name --- the **order** of $a$ mod $m$, written $\mathrm{ord}_m(a)$: it is the least exponent $k>0$ with $a^k \equiv 1 \pmod m$. For example $\mathrm{ord}_7(2) = 3$, since the powers of $2$ mod $7$ run $2, 4, 1, 2, 4, 1, \dots$ and first return to $1$ at the third step. (This is the same notion as the cycle length here; it is developed in full, with the theorem that it always divides $\varphi(m)$, in *Fermat, Euler, and Order* later in the chapter.)

### Worked examples

\begin{example}
\emph{Units digit of $7^{2026}$.}

Cycle of 7 has length 4: $(7,9,3,1)$. $2026 = 4\cdot 506 + 2$, so $2026 \equiv 2$, and the second entry is $9$.
\end{example}

\begin{example}
\emph{Units digit of $2^{2026}\cdot 3^{2026}$ — two ways.}

\emph{Slow:} $2^{2026}$: cycle $(2,4,8,6)$, $2026\equiv 2$, gives 4. $3^{2026}$: cycle $(3,9,7,1)$, gives 9. Product $4\cdot 9 = 36$, units digit 6.

\emph{Fast:} $2^{2026}3^{2026} = 6^{2026}$, and 6 is idempotent mod 10 ($6^k \equiv 6$ always, since $6\cdot 6 = 36 \equiv 6$). Units digit 6.

Look for the algebraic simplification before doing the arithmetic. That instinct is worth more than the table.
\end{example}

\begin{example}
\emph{Units digit of $1! + 2! + \cdots + 100!$.}

For $n \ge 5$, $n!$ contains both a 2 and a 5, so $10 \mid n!$ and the term contributes nothing mod 10. Only $1!+2!+3!+4! = 1+2+6+24 = 33$ matters. Units digit $3$.

The archetype here is "almost every term dies" — identify the finite set of survivors and ignore the rest. It recurs throughout the chapter.
\end{example}

\begin{example}
\emph{Find the units digit of $3^{3^{3}}$.}

Work from the top. $3^3 = 27$, so we want the units digit of $3^{27}$. Cycle length 4; $27 \equiv 3 \pmod 4$; third entry of $(3,9,7,1)$ is $7$.

For towers, always reduce the \emph{exponent} modulo the cycle length of the base — not modulo 10. Confusing the two levels is the standard error.
\end{example}

### Isomorphs

1. Units digit of $3^{2026}+7^{2026}$.
2. Units digit of $4^{2026}$.
3. Units digit of $2^{100} + 3^{100} + 7^{100}$.
4. Units digit of $7^{7^{7}}$.
5. Last digit of $1^1 + 2^2 + 3^3 + \cdots + 10^{10}$.
6. Find the units digit of $3^{2024}$.
7. Find the units digit of $7^{100}$.
8. Find the units digit of $2^{2024}+3^{2024}+7^{2024}$.
9. Find the last two digits of $3^{100}$.
10. Find the order of 2 modulo 13.
11. Find the units digit of $2024^{2024}$.
12. For which $n$ does $2^n$ end in 8?
13. Find the last digit of $9^{9^9}$.
14. Find the order of 3 modulo 7.
15. Find the units digit of $13^{13}$.
16. Find the last two digits of $7^{2024}$.
17. Find the units digit of $1^1+2^2+3^3+\cdots+10^{10}$.
18. Find the smallest $n>0$ with $2^n\equiv1\pmod{17}$.
19. Find the units digit of $6^{600}$.
20. Find the last digit of $4^{4^4}$.
21. Find the units digit of $8^{2024}$.
22. Find the order of 10 modulo 7 (the period of $1/7$).
23. Find the last two digits of $11^{100}$.
24. Find the units digit of $2^{1}+2^{2}+\cdots+2^{100}$.
25. Find the order of 5 modulo 12.
26. Find the units digit of $7^{7^7}$.
27. Find the units digit of $2^{2026}+3^{2026}$.
28. Find the last digit of $13^{13^{13}}$.
29. Find the units digit of $\displaystyle\sum_{k=1}^{2026}k!$.
30. Find the last two digits of $7^{2026}$.

**Confusable with.** *Fermat, Euler, and Order*. Fermat gives cycle lengths dividing $p-1$ for *prime* moduli; the units-digit cycles are the $m=10$ case of *Euler*, worked out in advance. If the modulus is prime and large, use Fermat and Euler rather than hunting a cycle by hand.

---

## Divisibility Rules and Digit Sums

\begin{trigger}
Digits unknown, divisibility constrained: "the number $\overline{3A7B}$ is divisible by 36." Also any problem where the digit sum appears.
\end{trigger}

### Theory

The point of this section is that there is **no list to memorize**. There is one derivation, applied to different moduli.

\begin{theorem}[The master rule]
Let $N = \sum_{i=0}^{k} d_i 10^i$ in base 10, and let $m$ be a modulus. Then
$$N \equiv \sum_{i=0}^{k} d_i \left(10^i \bmod m\right) \pmod m.$$
\end{theorem}

\begin{proof}
Immediate from the corollary in modular arithmetic: congruences respect sums and products, so replace each $10^i$ by its residue.
\end{proof}

\emph{Example.} Mod $7$ the weights $10^0,10^1,10^2$ are $1,3,2$, so $521\equiv 1\cdot 1 + 2\cdot 3 + 5\cdot 2 = 17\equiv 3\pmod 7$; indeed $521 = 74\cdot 7 + 3$.

Everything follows by computing $10^i \bmod m$ for the modulus at hand.

\begin{corollary}[Rules for 3 and 9]
$N \equiv \sum d_i \pmod 9$, and likewise mod 3.
\end{corollary}

\begin{proof}
$10 \equiv 1 \pmod 9$, so $10^i \equiv 1^i = 1$ for all $i$. Hence $N \equiv \sum d_i \cdot 1 = \sum d_i$. Since $3 \mid 9$, congruence mod 9 implies congruence mod 3.
\end{proof}

\emph{Example.} $1234$ has digit sum $10$, so $1234\equiv 10\equiv 1\pmod 9$; check $1234 = 137\cdot 9 + 1$.

\begin{corollary}[Rule for 11]
$N \equiv \sum (-1)^i d_i \pmod{11}$ — the alternating digit sum from the units place.
\end{corollary}

\begin{proof}
$10 \equiv -1\pmod{11}$, so $10^i \equiv (-1)^i$.
\end{proof}

\emph{Example.} For $1234$ the alternating sum is $4-3+2-1 = 2$, so $1234\equiv 2\pmod{11}$; check $1234 = 112\cdot 11 + 2$.

\begin{corollary}[Rules for $2^k$ and $5^k$]
$N$ is divisible by $2^k$ (resp. $5^k$) iff its last $k$ digits, read as a number, are.
\end{corollary}

\begin{proof}
$10^k = 2^k5^k$, so $2^k \mid 10^i$ for every $i \ge k$. Hence $N \equiv \sum_{i<k} d_i 10^i \pmod{2^k}$, which is exactly the number formed by the last $k$ digits. Same for $5^k$.
\end{proof}

\emph{Example.} $8\mid 123456$ iff $8\mid 456$, and $456 = 57\cdot 8$, so yes.

\begin{corollary}[Rule for 7 — and why nobody uses it]
$10^i \bmod 7$ cycles $1,3,2,6,4,5$ with period 6. So $N \equiv d_0 + 3d_1 + 2d_2 + 6d_3+4d_4+5d_5 + d_6 + \cdots \pmod 7$.
\end{corollary}

\begin{proof}
$10\equiv3\pmod7$, so $10^i \equiv 3^i$. The powers of 3 mod 7 are $3^0=1$, $3^1=3$, $3^2=2$, $3^3=6$, $3^4=4$, $3^5=5$, and $3^6=1$ — so 3 has order 6 mod 7 and the weights repeat with period 6. Reducing each term of $N = \sum_i d_i10^i$ modulo 7 gives the stated sum.
\end{proof}

\emph{Example.} $203\equiv 3 + 0\cdot 3 + 2\cdot 2 = 7\equiv 0\pmod 7$, and indeed $203 = 29\cdot 7$.

The rule exists; it is just not worth it. When a contest problem needs divisibility by 7, direct division is faster. Knowing *why* the rule is ugly (10 has order 6 mod 7, so the weights never settle down) is more valuable than the rule.

\begin{theorem}[Composite moduli]
If $m = m_1m_2$ with $\gcd(m_1,m_2)=1$, then $m \mid N \iff m_1 \mid N$ and $m_2 \mid N$.
\end{theorem}

\begin{proof}
($\Rightarrow$) Clear. ($\Leftarrow$) $m_1 \mid N$ and $m_2 \mid N$. Write $N = m_1 t$. Then $m_2 \mid m_1 t$, and $\gcd(m_1,m_2)=1$, so by Bézout ($m_1x+m_2y=1$, multiply by $t$) we get $m_2 \mid t$. So $t = m_2 s$ and $N = m_1m_2 s$.
\end{proof}

This is why "divisible by 36" becomes "divisible by 4 and by 9" — and why it would be *wrong* to split 36 as $6\times 6$, since $\gcd(6,6)=6\ne 1$. ($36 \nmid 6$, yet $6 \mid 6$ twice over.) Coprimality is load-bearing.

### Worked examples

\begin{example}
\emph{The 4-digit number $\overline{3A7B}$ is divisible by 36. Find all $(A,B)$.}

$36 = 4\cdot 9$, coprime, so test both.

\emph{Div by 4:} last two digits $\overline{7B} = 70+B \equiv 2 + B \pmod 4$. Need $B \equiv 2 \pmod 4$, so $B \in \{2,6\}$.

\emph{Div by 9:} $3+A+7+B \equiv 0 \pmod 9$, i.e. $A+B \equiv -10 \equiv 8 \pmod 9$.

- $B=2 \Rightarrow A \equiv 6$, so $A = 6$.
- $B=6 \Rightarrow A \equiv 2$, so $A = 2$.

$(A,B) \in \{(6,2), (2,6)\}$, i.e. $3672$ and $3276$. Check: $3672/36 = 102$ \checkmark, $3276/36 = 91$ \checkmark
\end{example}

\begin{example}
\emph{Prove that a number and its digit reversal leave the same remainder mod 9, but differ by a multiple of 9 only when\dots{} always. Explain.}

Both have the same digit sum, and $N \equiv S(N) \pmod 9$. So reversal preserves the residue mod 9, hence the difference is always divisible by 9.

Mod 11 the story differs: reversing a $k$-digit number reverses the alternating signs, so $N' \equiv \pm N \pmod{11}$ with the sign depending on the parity of $k$. For even $k$, $N' \equiv -N$, so $11 \mid N+N'$.
\end{example}

\begin{example}
\emph{If the digit sum of $n$ is 2026, can $n$ be a perfect square?}

$n \equiv S(n) = 2026 \pmod 9$, and $2026 = 9\cdot 225 + 1$, so $n \equiv 1 \pmod 9$. Squares mod 9 are $\{0,1,4,7\}$, and $1$ is among them. \textbf{So this test gives no obstruction} — $n$ could be a square as far as mod 9 knows.

That is a complete and correct answer to the question asked. Students trained to expect every modular check to produce a contradiction will keep hunting. Don't. (Compare quadratic residues.)
\end{example}

\begin{example}
\emph{What is the largest 4-digit number divisible by 11 with all distinct digits?}

Search downward from 9876. We need the alternating sum $d_3 - d_2 + d_1 - d_0 \equiv 0 \pmod{11}$. Trying $9876$: $9-8+7-6 = 2$. No. $9867$: $9-8+6-7=0$ \checkmark, and digits are distinct. Answer $9867$.
\end{example}

### Isomorphs

1. The number $\overline{5A6B}$ is divisible by 44. Find all $(A,B)$.
2. For which digits $d$ is $\overline{1d2d3}$ divisible by 9?
3. A 6-digit number $\overline{abcabc}$ — show it is always divisible by 7, 11, and 13.
4. Find the smallest positive multiple of 9 all of whose digits are 1 or 0.
5. Show that $\overline{ab} - \overline{ba}$ is always divisible by 9.
6. Derive the divisibility rule for 101.
7. Find the digit $d$ making $\overline{34d5}$ divisible by 9.
8. How many 4-digit numbers with all four digits equal are divisible by 3?
9. Find the smallest positive multiple of 9 all of whose digits are 1 or 2.
10. For how many digits $d$ is $\overline{51d2}$ divisible by 4?
11. Find the remainder when $\underbrace{7\cdots7}_{100}$ is divided by 9.
12. How many 3-digit numbers are divisible by 11?
13. Find all digits $d$ with $\overline{2d34}$ divisible by 11.
14. Find the digit sum of $10^{100}-1$.
15. Find the smallest multiple of 7 all of whose digits are 3.
16. How many 4-digit palindromes are divisible by 11?
17. For how many $n\le200$ is the digit sum of $n$ equal to 9?
18. Find the remainder when $123456789$ is divided by 9.
19. Find the largest 4-digit number divisible by both 8 and 9.
20. How many 3-digit numbers have digit sum divisible by 5?
21. Find all digits $d$ with $\overline{1d851}$ divisible by 7.
22. Find the smallest positive multiple of 45 whose digits are all 0 or 1.
23. Show $\overline{abc}-\overline{cba}=99(a-c)$, and verify for $a=5$, $b=2$, $c=1$.
24. How many 2-digit numbers are divisible by the sum of their digits?
25. Find the smallest positive multiple of 11 all of whose digits are 4.
26. A number has digit sum 2024. Find its remainder modulo 9.
27. Find the digit $d$ so that $\overline{5d472}$ is divisible by $9$.
28. For how many digits $d$ is $\overline{34d5}$ divisible by $3$?
29. Find the remainder when the $2026$-digit repunit $\underbrace{11\cdots1}_{2026}$ is divided by $9$.
30. Find the smallest positive multiple of $9$ whose digits are all $0$s and $1$s.
31. What is the largest integer that always divides a six-digit number of the form $\overline{abcabc}$?

**Confusable with.** *Base Representation*. Base-representation problems ask about the *representation*; divisibility-rule problems ask about the *value*. Read which is the unknown.

---

## The Chinese Remainder Theorem

\begin{trigger}
Two or more simultaneous congruences with different moduli. "Leaves remainder 2 when divided by 3 and remainder 3 when divided by 5." Also the 1500-year-old "eggs in a basket."
\end{trigger}

### Theory

\begin{theorem}[CRT, two moduli]
Let $\gcd(m,n)=1$. Then for any $a,b$ the system
$$x\equiv a \pmod m, \qquad x \equiv b\pmod n$$
has a solution, and the solution is unique modulo $mn$.
\end{theorem}

\begin{proof}
\emph{Existence (constructive).} By Bézout there are $u,v$ with $mu + nv = 1$. Set
$$x_0 = a\,nv + b\,mu.$$
Then modulo $m$: $mu \equiv 0$ and $nv = 1 - mu \equiv 1$, so $x_0 \equiv a\cdot 1 + b\cdot 0 = a$. Symmetrically $x_0 \equiv b \pmod n$.

\emph{Uniqueness.} If $x_1, x_2$ both solve the system, then $m \mid x_1-x_2$ and $n\mid x_1-x_2$. Since $\gcd(m,n)=1$, the argument from divisibility rules gives $mn \mid x_1 - x_2$.
\end{proof}

\emph{Example.} $x\equiv 2\pmod 3$ and $x\equiv 3\pmod 5$ combine to $x\equiv 8\pmod{15}$: $8 = 2\cdot 3 + 2$ and $8 = 1\cdot 5 + 3$.

Two pieces of shorthand for the corollary. Write $\mathbb{Z}/n$ for the set of $n$ residue classes modulo $n$ --- concretely, the possible remainders $0,1,\dots,n-1$. And call a residue a **unit** mod $n$ if it is coprime to $n$ (equivalently, if it has an inverse); the units mod $12$, for instance, are $1,5,7,11$.

\begin{corollary}[Counting form]
The map $x \mapsto (x\bmod m,\; x \bmod n)$ is a bijection
$$\mathbb{Z}/mn \;\longrightarrow\; \mathbb{Z}/m \times \mathbb{Z}/n.$$
\end{corollary}

\begin{proof}
Uniqueness says the map is injective; both sides have $mn$ elements; and an injective map between finite sets of equal size must be onto as well, hence a bijection. That last step is the Counting chapter's pigeonhole principle doing work inside a number theory proof.
\end{proof}

\emph{Example.} Under $\mathbb{Z}/15\to\mathbb{Z}/3\times\mathbb{Z}/5$, $8\mapsto(2,3)$ and $11\mapsto(2,1)$ --- distinct images, as a bijection demands.

\begin{definition}[Euler's totient]
For a positive integer $n$, $\varphi(n)$ is the number of integers in $\{1,2,\dots,n\}$ that are coprime to $n$. So $\varphi(1)=1$, $\varphi(p) = p-1$ for prime $p$, and $\varphi(12) = 4$ — the integers $1,5,7,11$.
\end{definition}

\begin{corollary}[$\varphi$ is multiplicative]
If $\gcd(m,n)=1$ then $\varphi(mn) = \varphi(m)\varphi(n)$.
\end{corollary}

\begin{proof}
Under the bijection above, $\gcd(x,mn)=1$ iff $\gcd(x,m)=1$ and $\gcd(x,n)=1$, i.e. iff both coordinates are units. So the units on the left correspond exactly to pairs of units on the right, and counting gives the identity.
\end{proof}

\emph{Example.} $\varphi(15)=\varphi(3)\,\varphi(5)=2\cdot 4 = 8$, since $\gcd(3,5)=1$.

\begin{corollary}[Formula for $\varphi$]
$$\varphi(n) = n \prod_{p \mid n}\left(1 - \frac{1}{p}\right).$$
\end{corollary}

\begin{proof}
By multiplicativity it suffices to compute $\varphi(p^a)$. Among $1,\dots,p^a$, the integers \emph{not} coprime to $p^a$ are exactly the multiples of $p$, of which there are $p^{a-1}$. So
$$\varphi(p^a) = p^a - p^{a-1} = p^a\left(1-\tfrac{1}{p}\right).$$
Multiply over the prime powers in $n$.
\end{proof}

\emph{Example.} $\varphi(12)=12\left(1-\tfrac{1}{2}\right)\left(1-\tfrac{1}{3}\right)=12\cdot\tfrac{1}{2}\cdot\tfrac{2}{3} = 4$.

Note how much the Chinese Remainder Theorem delivered: the counting form gave multiplicativity of $\varphi$, which gives the formula, which powers Fermat and Euler and terminating decimals. CRT is not a niche trick; it is structural.

### Method

**Do not use the constructive formula on the contest.** Use substitution:

1. Take the **largest** modulus and write $x = b + nk$.
2. Substitute into the next congruence and solve for $k$.
3. Repeat.

This is faster, needs no memorized formula, and generalizes to any number of congruences by iteration.

### Worked examples

\begin{example}
\emph{Find the smallest positive $x$ with $x\equiv 2\pmod 3$, $x\equiv 3\pmod 5$, $x\equiv 2\pmod 7$.}

Start with the two largest. $x = 3+5k$. Then
$$3+5k \equiv 2 \pmod 7 \implies 5k \equiv -1 \equiv 6 \pmod 7.$$
Since $5\cdot 3 = 15\equiv 1$, we have $5^{-1}\equiv 3$, so $k \equiv 3\cdot 6 = 18 \equiv 4\pmod 7$.

So $k = 4+7j$ and $x = 3+5(4+7j) = 23+35j$.

Now the last congruence: $23+35j \equiv 2 \pmod 3$. Since $23\equiv 2$ and $35\equiv 2$: $2+2j \equiv 2 \Rightarrow 2j\equiv 0 \Rightarrow j \equiv 0\pmod 3$.

So $j=0$ gives $x=23$, and the general solution is $x \equiv 23 \pmod{105}$.

Check: $23 = 3\cdot 7+2$ \checkmark, $23 = 4\cdot 5+3$ \checkmark, $23 = 3\cdot 7+2$ \checkmark
\end{example}

\begin{example}
\emph{Eggs in a basket: one egg left over when counted by 2, 3, 4, 5, or 6; none left over by 7. Fewest eggs?}

"One left over by 2,3,4,5,6" means $x \equiv 1$ modulo each, hence modulo their lcm:
$$x \equiv 1 \pmod{60}.$$
(Why the lcm? Because $x-1$ is divisible by each, hence by their lcm — that's the valuation argument from gcd and lcm.)

Also $x \equiv 0\pmod 7$. Write $x = 1+60t$ and require $7 \mid 1+60t$. Since $60\equiv 4\pmod 7$:
$$1+4t\equiv 0 \implies 4t \equiv -1\equiv 6 \implies t \equiv 4^{-1}\cdot 6 \equiv 2\cdot 6 = 12 \equiv 5\pmod 7,$$
using $4\cdot 2 = 8\equiv 1$, so $4^{-1}\equiv 2$.

$t=5$ gives $x = 301$. Check: $301 = 7\cdot 43$ \checkmark, and $301 - 1 = 300 = 5\cdot 60$ \checkmark
\end{example}

\begin{example}
\emph{When the moduli are not coprime.} \emph{Solve $x\equiv 3\pmod 4$ and $x\equiv 1 \pmod 6$.}

CRT does not apply — $\gcd(4,6)=2$. But we can still reason. From the first, $x$ is odd. From the second, $x$ is odd. Consistent so far.

$x = 3+4k$; substitute: $3+4k\equiv 1\pmod 6 \Rightarrow 4k \equiv -2 \equiv 4 \pmod 6 \Rightarrow 2k \equiv 2\pmod 3 \Rightarrow k \equiv 1 \pmod 3$.

So $k = 1+3j$, $x = 7+12j$, i.e. $x \equiv 7\pmod{12}$ — unique modulo $\mathrm{lcm}(4,6)=12$, not modulo 24.

\emph{The general rule:} a system with non-coprime moduli is solvable iff the congruences agree modulo every common factor, and then the solution is unique modulo the lcm. Try $x\equiv 1\pmod 4$, $x\equiv 2\pmod 6$: the first says $x$ is odd, the second says $x$ is even. No solution.
\end{example}

### Isomorphs

1. Smallest positive $x$ with $x\equiv 1\pmod 4$, $x\equiv 2\pmod 5$, $x\equiv 3\pmod 7$.
2. Find all $x$ with $0\le x<60$ satisfying $x\equiv 3\pmod 4$ and $x\equiv 3\pmod{15}$.
3. Solve $x \equiv 2 \pmod 6$ and $x \equiv 5 \pmod 9$, or show no solution exists.
4. Compute $\varphi(360)$ two ways: by the formula, and by CRT on $\varphi(8)\varphi(9)\varphi(5)$.
5. A number leaves remainder 1 mod 3, 2 mod 4, 3 mod 5. Find it mod 60.
6. Find the smallest positive $n$ with $n\equiv2\pmod3$, $n\equiv3\pmod5$, $n\equiv2\pmod7$.
7. Find the smallest positive $n$ with $n\equiv1\pmod4$, $n\equiv2\pmod5$, $n\equiv3\pmod7$.
8. How many $n$ with $1\le n\le1000$ satisfy $n\equiv3\pmod7$ and $n\equiv4\pmod{11}$?
9. Find the smallest $n>1$ leaving remainder 1 on division by each of 2, 3, 4, 5, 6.
10. Solve $x\equiv1\pmod6$ and $x\equiv4\pmod{15}$; smallest positive solution.
11. Explain why $x\equiv1\pmod6$, $x\equiv2\pmod{15}$ has no solution.
12. Find the smallest $n$ with $n\equiv0\pmod8$, $n\equiv1\pmod9$, $n\equiv2\pmod{11}$.
13. Eggs: removing 2, 3, 4, 5 or 6 at a time leaves 1, 2, 3, 4, 5; removing 7 at a time leaves none. Smallest count?
14. Does $n\equiv5\pmod{12}$, $n\equiv7\pmod{18}$ have a solution? Justify.
15. How many $n\le500$ satisfy $n\equiv2\pmod3$, $n\equiv1\pmod4$, $n\equiv0\pmod5$?
16. Find $n$ with $0\le n<105$ satisfying $n\equiv1\pmod3$, $n\equiv2\pmod5$, $n\equiv3\pmod7$.
17. Find the last two digits of a number $\equiv3\pmod4$ and $\equiv2\pmod{25}$.
18. How many $x$ with $0\le x<35$ satisfy $x^2\equiv1\pmod{35}$?
19. How many solutions has $x^2\equiv1\pmod{105}$ with $0\le x<105$?
20. Find the smallest positive $n$ with $n\equiv3\pmod4$, $n\equiv4\pmod9$, $n\equiv5\pmod{25}$.
21. Solve $2x\equiv3\pmod5$ and $3x\equiv2\pmod7$; smallest positive $x$.
22. How many $n\le1000$ satisfy $n\equiv1$ modulo each of 2, 3 and 5?
23. Find the smallest $n\ge2$ that is 1 more than a multiple of 7 and 2 more than a multiple of 11.
24. Find all $x$ with $0\le x<60$ satisfying $x\equiv0\pmod4$ and $x\equiv0\pmod{15}$.
25. Find the smallest positive $n$ with $n\equiv6\pmod7$, $n\equiv5\pmod6$, $n\equiv4\pmod5$, $n\equiv3\pmod4$, $n\equiv2\pmod3$.
26. Find the smallest positive $x$ with $x\equiv2\pmod3$, $x\equiv3\pmod5$, $x\equiv2\pmod7$.
27. How many integers in $[1,1000]$ satisfy $x\equiv1\pmod4$ and $x\equiv2\pmod9$?
28. Find the smallest perfect square $>1$ that is $\equiv1$ modulo both $5$ and $7$.
29. Solve $x\equiv3\pmod{10}$ and $x\equiv7\pmod{15}$: smallest positive $x$, or state impossible.
30. Find the number of solutions mod $105$ to $x^2\equiv1\pmod{105}$.

**Confusable with.** *Modular Arithmetic*. One congruence is modular arithmetic. Two moduli change the structure and the method.

---

## Fermat, Euler, and Order

\begin{trigger}
A large exponent with a prime modulus: $a^{1000}\bmod 13$. Or a large exponent with any modulus coprime to the base.
\end{trigger}

### Theory

\begin{theorem}[Fermat's Little Theorem]
Let $p$ be prime and $p \nmid a$. Then $a^{p-1}\equiv 1 \pmod p$.
\end{theorem}

\begin{proof}[Proof 1: rearrangement]
Consider the $p-1$ numbers
$$a, 2a, 3a, \dots, (p-1)a \pmod p.$$
None is $\equiv 0$: if $p \mid ka$ with $1\le k\le p-1$, then Euclid's lemma forces $p\mid k$ or $p \mid a$, both false.

They are pairwise distinct mod $p$: if $ia \equiv ja$, then since $\gcd(a,p)=1$ we may cancel (modular arithmetic), giving $i\equiv j \pmod p$, and as $1\le i,j\le p-1$ this forces $i=j$.

So these $p-1$ residues are distinct, non-zero, and there are exactly $p-1$ non-zero residues available. Hence $\{a,2a,\dots,(p-1)a\}$ is a permutation of $\{1,2,\dots,p-1\}$ mod $p$.

Multiply everything:
$$a\cdot 2a\cdots (p-1)a \equiv 1\cdot 2\cdots(p-1) \pmod p$$
$$a^{p-1}(p-1)! \equiv (p-1)! \pmod p.$$
Since $p \nmid (p-1)!$ (all factors are $<p$, use Euclid's lemma), we may cancel $(p-1)!$:
$$a^{p-1}\equiv 1 \pmod p. \qedhere$$
\end{proof}

\begin{proof}[Proof 2: induction, for the equivalent form $a^p \equiv a$]
First, a lemma: $p \mid \binom{p}{k}$ for $0<k<p$. Indeed $\binom{p}{k} = \frac{p!}{k!(p-k)!}$, so $k!(p-k)!\binom{p}{k} = p!$, which is divisible by $p$. But $p \nmid k!(p-k)!$ since every factor is less than $p$ (Euclid's lemma again). So $p \mid \binom{p}{k}$.

Now induct on $a \ge 0$. Base: $0^p = 0$. Step: by the binomial theorem (the Counting chapter),
$$(a+1)^p = \sum_{k=0}^p \binom{p}{k} a^k \equiv a^p + 1 \pmod p,$$
since every middle term vanishes. By the inductive hypothesis $a^p \equiv a$, so $(a+1)^p \equiv a+1$. Negative $a$ follow by symmetry.
\end{proof}

\emph{Example.} With $p=7$, $a=2$: $2^{6}=64 = 63+1\equiv 1\pmod 7$.

Two proofs are given because they generalize differently. Proof 1 extends verbatim to Euler's theorem; Proof 2 is the seed of the "Freshman's Dream" in characteristic $p$. A student who sees both learns that a theorem is not its proof.

\begin{theorem}[Euler]
If $\gcd(a,m)=1$ then $a^{\varphi(m)}\equiv 1 \pmod m$.
\end{theorem}

\begin{proof}
Let $r_1,\dots,r_{\varphi(m)}$ be the residues in $[1,m]$ coprime to $m$. As in Proof 1, the map $r \mapsto ar$ permutes this set: each $ar_i$ is still coprime to $m$ (product of units), and $ar_i \equiv ar_j \Rightarrow r_i \equiv r_j$ by cancellation. Multiplying,
$$a^{\varphi(m)}\prod r_i \equiv \prod r_i \pmod m,$$
and $\prod r_i$ is coprime to $m$, so it cancels.
\end{proof}

\emph{Example.} With $m=10$, $a=3$: $\varphi(10)=4$ and $3^4 = 81\equiv 1\pmod{10}$.

Fermat is the case $m=p$, where $\varphi(p) = p-1$.

\begin{definition}[Order]
For $\gcd(a,m)=1$, $\mathrm{ord}_m(a)$ is the least $k>0$ with $a^k\equiv 1\pmod m$.
\end{definition}

\emph{Example.} $\mathrm{ord}_7(2)=3$, since $2^1=2$, $2^2=4$, $2^3=8\equiv 1$.

It exists: by Euler, the set of such $k$ is non-empty, so well-ordering supplies a least element.

\begin{theorem}[The order divides everything that kills $a$]
$a^n \equiv 1 \pmod m \iff \mathrm{ord}_m(a) \mid n$.
\end{theorem}

\begin{proof}
Let $d = \mathrm{ord}_m(a)$.

($\Leftarrow$) If $n = dq$ then $a^n = (a^d)^q \equiv 1$.

($\Rightarrow$) Divide: $n = qd + r$ with $0\le r<d$. Then
$$1 \equiv a^n = (a^d)^q a^r \equiv a^r \pmod m.$$
If $r>0$ this contradicts the minimality of $d$. So $r=0$ and $d \mid n$.
\end{proof}

\emph{Example.} $\mathrm{ord}_7(2)=3$, so $2^n\equiv 1\pmod 7$ exactly when $3\mid n$: $2^6\equiv 1$ but $2^4 = 16\equiv 2\ne 1$.

\begin{corollary}
$\mathrm{ord}_p(a) \mid p-1$, and more generally $\mathrm{ord}_m(a)\mid \varphi(m)$.
\end{corollary}

\begin{proof}
Fermat/Euler says $a^{p-1}\equiv 1$ (resp. $a^{\varphi(m)}\equiv 1$); apply the theorem.
\end{proof}

**This corollary is the practical payload.** To find an order you test only the *divisors* of $p-1$, not all of $1,\dots,p-1$. For $p=13$ you test $1,2,3,4,6,12$ — six candidates instead of twelve, and in practice you find it in two.

### Worked examples

\begin{example}
\emph{Find $3^{2026}\bmod 13$.}

Fermat gives $3^{12}\equiv 1$, so the order divides 12. Test the small divisors:
$$3^1 = 3, \qquad 3^2 = 9, \qquad 3^3 = 27 \equiv 1 \pmod{13}.$$
The order is 3, not 12 — and $3\mid 12$, as the corollary promised.

So reduce the exponent mod 3: $2026 = 3\cdot 675+1$, so $2026\equiv 1$.
$$3^{2026}\equiv 3^1 = 3 \pmod{13}$$

Had we only used Fermat, we would have reduced $2026 \bmod 12 = 10$ and computed $3^{10}$ — correct but slower. \textbf{Always look for the true order first.}
\end{example}

\begin{example}
\emph{Find the last two digits of $3^{2026}$.}

Last two digits means mod 100. $\gcd(3,100)=1$, and
$$\varphi(100) = 100\left(1-\tfrac{1}{2}\right)\left(1-\tfrac{1}{5}\right) = 40.$$
So $3^{40}\equiv 1 \pmod{100}$ and the order divides 40. Testing divisors: $3^{20} \equiv 1 \pmod{100}$ (one can check $3^{10} = 59049 \equiv 49$, and $49^2 = 2401\equiv 1$). So the order is 20.

$2026 = 20\cdot 101 + 6$, so $3^{2026}\equiv 3^6 = 729 \equiv 29\pmod{100}$.

Answer: $29$.
\end{example}

\begin{example}
\emph{Show that $a^{561}\equiv a \pmod{561}$ for all $a$, even though 561 is composite.}

$561 = 3\cdot 11\cdot 17$. For each prime factor $p$, note $(p-1) \mid 560$:
$$2 \mid 560,\qquad 10\mid 560,\qquad 16\mid 560.$$
(Indeed $560 = 2^4\cdot 5\cdot 7$.) So for $p \nmid a$, Fermat gives $a^{560} = (a^{p-1})^{560/(p-1)}\equiv 1 \pmod p$, hence $a^{561}\equiv a$. If $p \mid a$ both sides are $\equiv 0$. So $a^{561}\equiv a$ modulo 3, 11, and 17, hence modulo their product (divisibility rules's composite lemma).

This is the smallest \textbf{Carmichael number} — a composite that passes Fermat's test for every base. It is why Fermat's little theorem gives a \emph{primality test that can lie}, and it is a lovely thing to show a student who has just met the theorem: the converse is false, and here is the counterexample.
\end{example}

### Isomorphs

1. Find $2^{2026}\bmod 11$.
2. What is the order of 2 mod 7? mod 11? mod 13? Confirm each divides $p-1$.
3. Find $7^{2026}\bmod 100$.
4. Prove that if $\mathrm{ord}_p(a) = d$ then $a^i \equiv a^j \pmod p$ iff $i \equiv j \pmod d$.
5. Find the remainder when $2^{100}$ is divided by 125. ($\varphi(125) = 100$.)
6. Show $n^{13}\equiv n\pmod{2730}$ for all $n$. ($2730 = 2\cdot3\cdot5\cdot7\cdot13$.)
7. Find $2^{100}\bmod 101$.
8. Find $3^{1000}\bmod 7$.
9. Find $7^{2024}\bmod 100$.
10. Find the order of 2 modulo 31.
11. Find $5^{123}\bmod 11$.
12. Find $\varphi(360)$.
13. Find $a^{12}\bmod 13$ for any $a$ coprime to 13.
14. Find $2^{2024}\bmod 125$.
15. Find the order of 10 modulo 13 (the period of $1/13$).
16. Find $3^{2024}\bmod 1000$.
17. Show $n^{13}\equiv n\pmod{2730}$ for all $n$. Which primes divide 2730?
18. Find $\varphi(p^k)$ for $p=3$, $k=4$.
19. For which $n$ is $\varphi(n)=n-1$?
20. Find the smallest $n>1$ with $2^n\equiv1\pmod{23}$.
21. Find $6^{100}\bmod 7$.
22. Find $\varphi(\varphi(100))$.
23. Find $2^{-1}\bmod 101$ using Fermat.
24. Find the order of 3 modulo 100.
25. If $\operatorname{ord}_p(a)=d$, what is $\operatorname{ord}_p(a^2)$ when $d$ is odd? Test $a=2$, $p=7$.
26. Find $11^{2024}\bmod 13$.
27. Find $\mathrm{ord}_{41}(10)$, the period of $1/41$.
28. Compute $3^{2026}\bmod 7$.
29. Find the smallest $n>0$ with $2^n\equiv1\pmod{25}$.
30. Compute $7^{-1}\bmod 30$.
31. Find $17^{100}\bmod 50$.

**Confusable with.** *Cyclicity of Powers*. Units digits are $m=10$, composite, so Fermat does not apply — Euler does, with $\varphi(10)=4$. That is *exactly why* every units-digit cycle length divides 4. The two archetypes are one theorem at different resolutions.

---

## Base Representation

\begin{trigger}
"In base 7," subscripts like $101_2$, "a palindrome in base 3." Any problem where digits and positional weights are both in play.
\end{trigger}

### Theory

\begin{theorem}[Existence and uniqueness of base-$b$ representation]
Let $b \ge 2$. Every positive integer $n$ has exactly one representation
$$n = \sum_{i=0}^{k} d_i b^i, \qquad 0 \le d_i < b, \quad d_k \ne 0.$$
\end{theorem}

\begin{proof}
\emph{Existence,} by strong induction on $n$. For $1 \le n < b$, take $k=0$, $d_0 = n$. For $n \ge b$, apply the division algorithm: $n = qb + r$ with $0\le r<b$ and $1 \le q < n$ (since $b\ge 2$). By induction $q$ has a representation $\sum_{i} c_i b^i$; then $n = \sum_i c_i b^{i+1} + r$ is one for $n$.

\emph{Uniqueness.} Suppose $\sum d_ib^i = \sum e_ib^i$ with all digits in $[0,b)$. Reducing mod $b$ kills every term with $i \ge 1$, giving $d_0 \equiv e_0 \pmod b$; since both lie in $[0,b)$, $d_0 = e_0$. Subtract and divide by $b$, then repeat. (Formally: induct on $n$.)
\end{proof}

\emph{Example.} $19 = 10011_2 = 16 + 2 + 1$, its unique base-$2$ form.

Note that this *is* the division algorithm applied repeatedly — which is why "divide by $b$ and record remainders" is the conversion procedure.

\begin{proposition}[Digit count]
$n$ has exactly $\lfloor \log_b n\rfloor + 1$ digits in base $b$; equivalently, an $m$-digit base-$b$ number lies in $[b^{m-1}, b^m - 1]$.
\end{proposition}

\begin{proof}
$n$ has $m$ digits iff $b^{m-1}\le n < b^m$ iff $m-1 \le \log_b n < m$ iff $m - 1 = \lfloor \log_b n\rfloor$.
\end{proof}

\emph{Example.} $1000$ has $\lfloor\log_{10}1000\rfloor + 1 = 4$ digits, and indeed $1000\in[10^3, 10^4)$.

\begin{proposition}[Base-$b$ divisibility rules]
In base $b$: $N \equiv \sum d_i \pmod{b-1}$, and $N \equiv \sum(-1)^i d_i \pmod{b+1}$.
\end{proposition}

\begin{proof}
$b \equiv 1 \pmod{b-1}$ and $b\equiv -1\pmod{b+1}$; apply the master rule of divisibility rules.
\end{proof}

**This is the conceptual payload of the archetype.** Base 10 is not special. The "digit sum rule for 9" is the "digit sum rule for $b-1$" at $b=10$; the "alternating sum rule for 11" is the rule for $b+1$. In base 7, digit sums test divisibility by 6 and alternating sums test 8. A student who sees this stops experiencing divisibility rules as a list of tricks.

### Worked examples

\begin{example}
\emph{Write 2026 in base 7.}

$7^4 = 2401 > 2026 \ge 343 = 7^3$, so there are 4 digits.

$2026 = 5\cdot 343 + 311$ (since $5\cdot 343 = 1715$)
$311 = 6\cdot 49 + 17$ (since $6\cdot 49 = 294$)
$17 = 2\cdot 7 + 3$
$3 = 3\cdot 1$

So $2026 = 5623_7$. Check: $1715+294+14+3 = 2026$ \checkmark
\end{example}

\begin{example}
\emph{Find the base $b$ with $34_b = 43_{b-2}$.}

Translate both sides to base 10:
$$3b + 4 = 4(b-2) + 3 = 4b - 5 \implies b = 9.$$
Check: $34_9 = 31$ and $43_7 = 31$ \checkmark

Validity check, which students skip: digits must be less than their base. On the left, digits 3,4 need $b>4$ \checkmark; on the right, digits 4,3 need $b-2>4$, i.e. $b>6$ \checkmark
\end{example}

\begin{example}
\emph{How many positive integers less than 1000 are palindromes in base 2?}

A binary palindrome of length $L$ is determined by its first $\lceil L/2\rceil$ bits, and the leading bit must be 1. So there are $2^{\lceil L/2\rceil - 1}$ of them.

$$L: \quad 1,\;1,\;2,\;2,\;4,\;4,\;8,\;8,\;16 \quad\text{for } L = 1,\dots,9$$

Lengths 1–9 cover $[1, 511]$ and give $1+1+2+2+4+4+8+8+16 = 46$.

Length 10 spans $[512, 1023]$, which overlaps our range. There are $2^4 = 16$ of them; the largest is $1111111111_2 = 1023 > 999$. Are any others too big? A 10-bit palindrome is $\ge 1000$ only if it is $1111111111$ — the next largest is $1111011111_2 = 991 < 1000$. So exactly one is excluded.

Total: $46 + 16 - 1 = 61$.

The length-10 tail is the trap. "Less than 1000" is not "at most 9 bits."
\end{example}

\begin{example}
\emph{Show that a number is divisible by 6 iff its base-7 digit sum is.}

$7 \equiv 1 \pmod 6$, so $7^i \equiv 1$ and $N \equiv \sum d_i \pmod 6$. Exactly the base-10 rule for 9, transplanted.
\end{example}

### Isomorphs

1. How many 3-digit base-10 numbers are also 3-digit numbers in base 8?
2. Convert $1011011_2$ to base 10, and to base 8. (For the second, group bits in threes — why does that work?)
3. In what base does $121$ represent a perfect square? (Trick: in *every* base $b>2$. Why?)
4. How many digits does $2^{100}$ have in base 10?
5. Find the base-3 representation of 100.
6. State and prove the divisibility rule for 8 in base 3.
7. Convert $2024$ to base 7.
8. Convert $101101_2$ to base 10.
9. How many digits does $2^{100}$ have in base 2?
10. In how many integer bases $b$ does the decimal number 100 have exactly three digits?
11. For which base $b$ does $\overline{34}_b = 25_{10}$?
12. Find the sum of the digits of $2024$ in base 2.
13. In base $b$, $\overline{121}_b$ is a perfect square for every $b>2$. Why?
14. How many 3-digit base-5 numbers are there?
15. Convert $\overline{2024}_5$ to base 10.
16. Find the smallest $n$ whose base-2 representation has exactly five 1s.
17. In which base does $\overline{144}$ equal $100_{10}$?
18. Find the number of 1s in the base-2 representation of $2^{10}-1$.
19. Express $\frac{1}{3}$ in base 3.
20. How many digits does $10!$ have in base 12?
21. Find the base-8 representation of $511$.
22. For how many bases $b$ with $2\le b\le10$ is $\overline{100}_b$ a perfect square?
23. Find the last digit of $2024$ in base 9.
24. How many base-4 digits does $1000$ have?
25. Convert $\overline{1010}_2 + \overline{1100}_2$ to base 10.
26. Find the smallest base $b$ in which $2024$ has exactly 4 digits.
27. How many digits does $2^{100}$ have in base $10$? Use $\log_{10}2\approx0.30103$.
28. Find the base-$7$ representation of $2026$.
29. In base $b$, $\overline{144}_b$ equals $100$ (base ten). Find $b$.
30. Find the sum of the base-$2$ digits of $2^{10}-1$.
31. What is the largest $n\le1000$ whose base-$3$ form uses only $1$s and $2$s?

**Confusable with.** *Divisibility Rules and Digit Sums*. If the base is 10 and the question is about divisibility, it's divisibility rules. If the base is anything else, or the question is about the representation itself, it's *Base Representation*.

---

## Linear Diophantine Equations

\begin{trigger}
$ax+by=c$ with $x,y$ required to be integers. Coins, stamps, tickets at two prices.
\end{trigger}

### Theory

\begin{theorem}[Solvability]
$ax+by=c$ has an integer solution $\iff \gcd(a,b) \mid c$.
\end{theorem}

\begin{proof}
($\Rightarrow$) $d = \gcd(a,b)$ divides both $a$ and $b$, hence it divides any combination $ax+by$; and $ax+by = c$, so $d \mid c$.

($\Leftarrow$) By Bézout, $ax_0+by_0 = d$ for some $x_0,y_0$. If $c = dt$, multiply through by $t$: $a(x_0t) + b(y_0t) = c$.
\end{proof}

\emph{Example.} $6x+15y=21$ is solvable because $\gcd(6,15)=3$ divides $21$; but $6x+15y=20$ has no integer solution, since $3\nmid 20$.

\begin{theorem}[Structure of the solution set]
If $(x_0,y_0)$ is one solution and $g = \gcd(a,b)$, then all solutions are
$$x = x_0 + \frac{b}{g} t, \qquad y = y_0 - \frac{a}{g} t, \qquad t \in \mathbb{Z}.$$
\end{theorem}

\begin{proof}
These are solutions: $a\left(x_0+\frac{b}{g} t\right) + b\left(y_0 - \frac{a}{g} t\right) = ax_0+by_0 + \frac{abt}{g} - \frac{abt}{g} = c$.

Conversely, suppose $(x,y)$ is any solution. Subtracting,
$$a(x-x_0) + b(y-y_0) = 0 \implies a(x-x_0) = -b(y-y_0).$$
Divide by $g$: with $a' = a/g$, $b'=b/g$ (which are coprime — check valuations),
$$a'(x-x_0) = -b'(y-y_0).$$
So $b' \mid a'(x-x_0)$, and since $\gcd(a',b')=1$, Bézout gives $b' \mid (x-x_0)$. Write $x - x_0 = b't$. Substituting back, $a'b't = -b'(y-y_0)$, so $y - y_0 = -a't$.
\end{proof}

\emph{Example.} $2x+5y=7$ has the solution $(1,1)$, and all solutions are $(1+5t,\,1-2t)$: e.g. $t=1$ gives $(6,-1)$, and $12-5=7$.

The structural picture worth giving a student: the solutions are the lattice points on a line, evenly spaced with horizontal step $b/g$. Everything about the archetype follows from that picture — including why positivity constraints produce a *contiguous range* of $t$, and hence why the answer is usually a count.

\begin{theorem}[Chicken McNugget / Frobenius]
Let $a,b$ be coprime positive integers. The largest integer \emph{not} representable as $ax+by$ with $x,y\ge 0$ is $ab-a-b$. Moreover exactly $\frac{(a-1)(b-1)}{2}$ non-negative integers are non-representable.
\end{theorem}

\begin{proof}[Proof of the first claim]
\emph{$ab-a-b$ is not representable.} Suppose $ab-a-b = ax+by$ with $x,y\ge0$. Then
$$ab = a(x+1) + b(y+1).$$
So $a \mid b(y+1)$; as $\gcd(a,b)=1$, $a \mid y+1$, and since $y+1 \ge 1$ we get $y+1\ge a$. Symmetrically $x+1\ge b$. But then
$$a(x+1)+b(y+1) \ge ab+ab = 2ab > ab,$$
a contradiction.

\emph{Everything larger is representable.} Let $n > ab-a-b$. Since $\gcd(a,b)=1$, choose $x_0$ with $ax_0 \equiv n \pmod b$ and $0 \le x_0 \le b-1$ (possible: $a$ is invertible mod $b$). Set $y_0 = \frac{n - ax_0}{b}$, an integer. Then
$$by_0 = n - ax_0 > (ab-a-b) - a(b-1) = -b,$$
so $y_0 > -1$, i.e. $y_0 \ge 0$. And $x_0 \ge 0$ by construction. So $n = ax_0+by_0$ is representable.
\end{proof}

\emph{Example.} For coins $3$ and $5$: the largest unreachable total is $3\cdot 5-3-5=7$, and exactly $\tfrac{(3-1)(5-1)}{2}=4$ totals are unreachable, namely $1,2,4,7$.

### Method

1. Reduce mod the smaller coefficient to pin down one variable's residue class.
2. Parametrize.
3. Impose positivity — this bounds $t$ to a range.
4. **Count the range.** That count is usually what was actually asked.

### Worked examples

\begin{example}
\emph{How many pairs of positive integers $(x,y)$ satisfy $3x+7y = 100$?}

Reduce mod 3: $7y \equiv 100 \pmod 3 \Rightarrow y \equiv 1 \pmod 3$.

So $y \in \{1,4,7,10,13,\dots\}$. Positivity of $x$ needs $7y<100$, i.e. $y \le 14$.

Valid: $y \in \{1,4,7,10,13\}$ — five values, each giving a unique $x$. Answer: $5$.
\end{example}

\begin{example}
\emph{Solve $6x+15y=21$ completely.}

$\gcd(6,15)=3$ and $3 \mid 21$ \checkmark. Divide through: $2x+5y=7$.

By inspection $(x_0,y_0) = (1,1)$. With $g' = \gcd(2,5)=1$:
$$x = 1+5t, \qquad y = 1-2t.$$
Check $t=1$: $(6,-1)$, and $12 - 5 = 7$ \checkmark
\end{example}

\begin{example}
\emph{What is the largest integer not expressible as $4a+7b$ with $a,b\ge 0$?}

$\gcd(4,7)=1$, so Frobenius applies: $4\cdot 7 - 4 - 7 = 17$.

Verify by hand — always verify a formula the first few times you use it. Representable: $18 = 4+14$, $19 = 12+7$, $20 = 20+0$, $21 = 0+21$, and every larger $n$ by adding 4's to one of these four. Not representable: 17 (check $17-0=17$, $17-7 = 10$, $17-14 = 3$ — none divisible by 4). \checkmark

Count of non-representable numbers: $\frac{3\cdot 6}{2} = 9$. They are $1,2,3,5,6,9,10,13,17$. Count: 9 \checkmark
\end{example}

### Isomorphs

1. How many pairs of positive integers satisfy $5x+9y = 200$?
2. How many non-negative integer solutions does $3x+5y=100$ have?
3. Find all integer solutions to $14x + 21y = 35$.
4. Largest integer not expressible as $5a+8b$ with $a,b\ge 0$.
5. A store sells items at \$7 and \$11. What is the largest total that cannot be paid exactly?
6. Show $ax+by=c$ with $a,b>0$ coprime has infinitely many solutions in $\mathbb{Z}$ but finitely many with $x,y\ge 0$.
7. How many positive integer solutions does $3x+5y=100$ have?
8. How many non-negative solutions does $7x+11y=100$ have?
9. Find all integer solutions of $6x+9y=21$.
10. Does $6x+9y=20$ have integer solutions? Why?
11. How many ways can 100 be paid with 3-cent and 7-cent coins (non-negative counts)?
12. Find the largest integer \emph{not} expressible as $5a+7b$ with $a,b\ge0$.
13. Find the largest integer not expressible as $4a+9b$, $a,b\ge0$.
14. How many positive solutions does $2x+3y=100$ have?
15. Find the smallest positive $x$ with $17x\equiv1\pmod{101}$.
16. How many non-negative solutions does $x+2y+3z=10$ have?
17. Find all $(x,y)$ with $x,y\ge0$ and $4x+6y=22$.
18. How many ways to make $\$1$ from 5c, 10c and 25c coins?
19. Find the number of positive solutions to $5x+3y=90$.
20. Find integers $x,y$ with $23x+17y=1$.
21. How many non-negative solutions does $3x+4y+5z=20$ have?
22. Find the largest integer not expressible as $6a+10b+15c$ with $a,b,c\ge0$.
23. How many positive integer solutions does $x+y+z=12$ have with $x<y<z$?
24. Solve $11x+13y=1$ in integers; give one solution.
25. How many non-negative solutions does $5x+7y=53$ have?
26. For how many $n$ with $1\le n\le50$ is $n$ expressible as $6a+9b$ with $a,b\ge0$?
27. Find the number of non-negative integer solutions to $5x+7y=100$.
28. What is the largest integer NOT expressible as $7a+11b$ with $a,b\ge0$?
29. Find the smallest positive integer expressible as $6a+10b+15c$ in more than one way.
30. How many positive integers cannot be written as $4a+9b$ with $a,b\ge0$?
31. How many non-negative solutions does $3x+4y=5$ have?

**Confusable with.** *Stars and Bars*. Stars and bars counts solutions to $x_1+\cdots+x_k = n$ with **all coefficients 1**. The moment coefficients differ, stars and bars is wrong and you are in *Linear Diophantine Equations*.

---

## Simon's Favorite Factoring Trick

\begin{trigger}
Two unknowns, one equation, integer constraint, and an $xy$ term. Signature shape: $xy+ax+by=c$.
\end{trigger}

### Theory

\begin{theorem}[SFFT]
$$xy + ax + by = c \iff (x+b)(y+a) = c+ab.$$
\end{theorem}

\begin{proof}
Expand the right side: $(x+b)(y+a) = xy + ax + by + ab$. Subtract $ab$.
\end{proof}

\emph{Example.} $xy+2x+3y=c \iff (x+3)(y+2)=c+6$; at $c=30$ this is $(x+3)(y+2)=36$.

The theorem is trivial. The *archetype* is knowing when to reach for it, and understanding what it buys: it converts a Diophantine equation with infinitely many candidate values into a **finite divisor enumeration**, which is divisor counting.

\begin{proposition}[The reciprocal form]
$$\frac{1}{x} + \frac{1}{y} = \frac{1}{n} \iff (x-n)(y-n) = n^2,$$
for $x,y \ne 0$.
\end{proposition}

\begin{proof}
Multiply by $xyn$: $ny + nx = xy$, so $xy - nx - ny = 0$. Add $n^2$: $(x-n)(y-n) = n^2$.
\end{proof}

\emph{Example.} $\tfrac{1}{x}+\tfrac{1}{y}=\tfrac{1}{6} \iff (x-6)(y-6)=36$.

\begin{corollary}
The number of ordered pairs of \emph{positive} integers with $\frac{1}{x}+\frac{1}{y} = \frac{1}{n}$ is $d(n^2)$.
\end{corollary}

\begin{proof}
First, positivity forces $x>n$: if $x \le n$ then $\frac{1}{x} \ge \frac{1}{n}$, so $\frac{1}{y} \le 0$, impossible. Similarly $y>n$. So $x-n$ and $y-n$ are both positive, and the equation says they are a factorization of $n^2$ into two positive factors. Each positive divisor $e$ of $n^2$ gives exactly one pair $(x,y) = (n+e,\; n+n^2/e)$, and distinct $e$ give distinct pairs. So the count is $d(n^2)$.
\end{proof}

\emph{Example.} $\tfrac{1}{x}+\tfrac{1}{y}=\tfrac{1}{6}$ has $d(36)=9$ positive solutions, since $36=6^2=2^2 3^2$ and $(2\cdot2+1)(2\cdot2+1)=9$.

That corollary is worth memorizing as an object. If $n = \prod p_i^{a_i}$ then $d(n^2) = \prod(2a_i+1)$ — always odd, which is a nice sanity check.

### Worked examples

\begin{example}
\emph{Find the number of ordered pairs of positive integers with $\frac{1}{x}+\frac{1}{y}=\frac{1}{6}$.}

By the corollary, the answer is $d(36) = d(2^2 3^2) = 3\cdot 3 = 9$.

Explicitly, $(x-6)(y-6)=36$, and the 9 divisor pairs give
$$(7,42),(8,24),(9,18),(10,15),(12,12),(15,10),(18,9),(24,8),(42,7).$$
\end{example}

\begin{example}
\emph{Find all positive integer solutions to $xy+3x+2y=30$.}

Add $6$ to complete the rectangle: $(x+2)(y+3) = 36$.

Constraints: $x \ge 1 \Rightarrow x+2\ge 3$; $y\ge 1 \Rightarrow y+3\ge 4$.

Divisor pairs $(u,v)$ of 36 with $u\ge3, v\ge4$:
$$(3,12)\to(1,9),\quad (4,9)\to(2,6),\quad (6,6)\to(4,3),\quad (9,4)\to(7,1).$$
$(12,3)$ fails since $v=3<4$. So four solutions: $(1,9),(2,6),(4,3),(7,1)$.

Check $(4,3)$: $12+12+6 = 30$ \checkmark
\end{example}

\begin{example}
\emph{Find the number of ordered pairs $(a,b)$ of positive integers with $ab-5a+2b=100$.}

Group: $ab-5a+2b = a(b-5) + 2b$. Add and subtract to complete: $a(b-5)+2(b-5) = 100 - 10$, so
$$(a+2)(b-5) = 90.$$
Constraints: $a\ge 1 \Rightarrow a+2\ge 3$. The product is positive and $a+2>0$, so $b-5\ge 1$.

So we need divisors $u = a+2$ of 90 with $u \ge 3$. Divisors of 90: $1,2,3,5,6,9,10,15,18,30,45,90$ — twelve total, of which $1,2$ are excluded. Answer: $10$.
\end{example}

\begin{example}
\emph{A subtler one: find all positive integers $n$ for which $\frac{n+7}{n-2}$ is an integer.}

Not obviously SFFT, but the same idea — force a divisor statement. Write
$$\frac{n+7}{n-2} = \frac{(n-2)+9}{n-2} = 1 + \frac{9}{n-2}.$$
So $n-2$ must divide 9, hence $n-2 \in \{\pm1,\pm3,\pm9\}$. Negative divisors are legitimate — the quotient must be an integer, not a positive one: $n=1$ gives $\frac{1+7}{1-2} = -8$ \checkmark Restricting to $n \ge 1$ leaves $n-2 \in \{-1,1,3,9\}$, so $n \in \{1,3,5,11\}$.

The move — "rewrite so the variable appears once, then read off a divisibility condition" — is the same instinct SFFT trains.
\end{example}

### Isomorphs

1. Number of ordered pairs of positive integers with $\frac{1}{x}+\frac{1}{y}=\frac{1}{12}$.
2. Find all positive integer solutions to $xy - 2x - 3y = 0$.
3. Number of ordered pairs $(a,b)$ of positive integers with $ab+2a+b = 100$.
4. Find all positive integers $n$ such that $n+5 \mid n^2+3$.
5. Find all pairs with $\frac{1}{x}+\frac{1}{y} = \frac{1}{p}$ for $p$ prime. How many are there?
6. Solve $x^2 = y^2 + 60$ in positive integers. (Difference of squares — clever factoring is the same instinct.)
7. How many positive integer pairs $(x,y)$ satisfy $xy+x+y=71$?
8. Solve $xy-3x+2y=10$ in positive integers; how many solutions?
9. How many pairs of positive integers satisfy $\frac{1}{x}+\frac{1}{y}=\frac{1}{12}$?
10. How many positive pairs satisfy $xy=x+y+3$?
11. Find the number of positive integer solutions to $\frac{1}{x}+\frac{1}{y}=\frac{1}{20}$.
12. How many pairs $(a,b)$ of positive integers satisfy $ab+2a+3b=100$?
13. How many ordered pairs $(x,y)$ of integers satisfy $x^2+y^2=xy+x+y$? Hint: complete a square.
14. How many positive pairs satisfy $2xy+x+y=41$?
15. How many positive integer pairs satisfy $xy-5x-5y=0$?
16. How many positive pairs $(m,n)$ satisfy $\frac{1}{m}+\frac{1}{n}=\frac{1}{2}$?
17. Find all positive $(x,y)$ with $xy=2x+3y$; how many?
18. How many positive pairs satisfy $3xy+x+y=50$? (Careful: the trick needs a multiplier.)
19. How many ordered pairs of positive integers $(x,y)$ satisfy $x^2-y^2=45$?
20. How many positive integer pairs satisfy $x^2-y^2=2024$?
21. How many positive pairs satisfy $xy+2x+2y=44$?
22. How many positive pairs $(a,b)$ satisfy $\frac{1}{a}+\frac{2}{b}=\frac{1}{3}$?
23. Find the number of positive $(x,y)$ with $x^2+xy=30$.
24. How many pairs of positive integers satisfy $xy-x-y=11$?
25. How many positive integer pairs $(x,y)$ satisfy $x^2-y^2=100$?
26. How many positive pairs satisfy $4xy+2x+2y=100$?
27. Find the number of positive integer solutions to $\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{12}$.
28. How many ordered pairs $(x,y)$ of positive integers satisfy $xy=2x+3y$?
29. Find the number of integer solutions to $xy+x+y=54$.
30. How many pairs of positive integers $(m,n)$ satisfy $n^2-m^2=60$?
31. Find the number of positive integer pairs with $\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{20}$.

**Confusable with.** *Clever Factoring*. SFFT is clever factoring *with an integrality constraint attached*. If the answer is a count of integer solutions, it's *Simon's Favorite Factoring Trick*; if it's an algebraic simplification, it's clever factoring.

---

## Legendre's Formula

\begin{trigger}
"How many trailing zeros in $100!$." "Largest $k$ with $3^k \mid 50!$." Factorials and prime powers together.
\end{trigger}

### Theory

\begin{theorem}[Legendre]
For prime $p$ and positive integer $n$,
$$v_p(n!) = \sum_{i=1}^{\infty}\left\lfloor \frac{n}{p^i}\right\rfloor,$$
a finite sum, since the terms vanish once $p^i>n$.
\end{theorem}

\begin{proof}
By additivity of valuation,
$$v_p(n!) = \sum_{m=1}^{n} v_p(m).$$
Now count this sum in a different order — we count the pairs $(m, i)$ with $p^i \mid m$, $i \ge 1$. For fixed $m$, the number of such $i$ is exactly $v_p(m)$; so the total number of pairs is $\sum_m v_p(m) = v_p(n!)$.

Fix $i$ instead. The number of $m \in [1,n]$ with $p^i \mid m$ is $\lfloor n/p^i\rfloor$. Summing over $i$:
$$\#\{(m,i)\} = \sum_{i\ge1}\left\lfloor \frac{n}{p^i}\right\rfloor.$$
The two counts are of the same set, hence equal.
\end{proof}

\emph{Example.} $v_2(10!)=\lfloor 10/2\rfloor+\lfloor 10/4\rfloor+\lfloor 10/8\rfloor=5+2+1=8$, so $2^8\,\|\,10!$.

That is a **double-counting** proof — bijection's territory. Counting one set two ways is the most reliable proof technique in elementary number theory, and this is a clean specimen.

\begin{theorem}[Kummer]
For a prime $p$, the exponent $v_p\!\left(\binom{m+n}{n}\right)$ equals the number of carries that occur when $m$ and $n$ are added in base $p$.
\end{theorem}

\begin{proof}
By Legendre's formula applied three times,
$$v_p\!\left(\binom{m+n}{n}\right) = v_p\big((m+n)!\big) - v_p(m!) - v_p(n!) = \sum_{i\ge1}\left(\left\lfloor\frac{m+n}{p^i}\right\rfloor - \left\lfloor\frac{m}{p^i}\right\rfloor - \left\lfloor\frac{n}{p^i}\right\rfloor\right).$$
Fix $i$ and split each number at position $i$: write $m = p^i\left\lfloor\frac{m}{p^i}\right\rfloor + m_i$ with $m_i = m \bmod p^i$, and likewise for $n$. Adding,
$$m+n = p^i\left(\left\lfloor\frac{m}{p^i}\right\rfloor + \left\lfloor\frac{n}{p^i}\right\rfloor\right) + (m_i+n_i),$$
and dividing by $p^i$ and taking floors,
$$\left\lfloor\frac{m+n}{p^i}\right\rfloor = \left\lfloor\frac{m}{p^i}\right\rfloor + \left\lfloor\frac{n}{p^i}\right\rfloor + \left\lfloor\frac{m_i+n_i}{p^i}\right\rfloor.$$
Since $0 \le m_i, n_i < p^i$, the last term is $0$ or $1$, and it is $1$ exactly when $m_i + n_i \ge p^i$ — which is precisely the condition that adding the lowest $i$ digits of $m$ and $n$ produces a carry out of position $i-1$.

So the $i$-th summand is the indicator of a carry into position $i$, and summing over $i \ge 1$ counts the carries.
\end{proof}

\emph{Example.} $v_2\!\binom{6}{3}=2$: adding $3+3$ in base $2$ is $011+011=110$, which carries twice, and $\binom{6}{3}=20=2^2\cdot 5$.

**Kummer is Legendre's formula read as arithmetic.** It is the reason a binomial coefficient's prime powers can be read off a base-$p$ addition without factoring anything, and it is the standard route to results like "$\binom{2n}{n}$ is even for every $n\ge1$" — adding $n+n$ in base 2 must carry somewhere, unless $n=0$.

\begin{corollary}[Trailing zeros]
The number of trailing zeros of $n!$ in base 10 is $v_5(n!)$.
\end{corollary}

\begin{proof}
Trailing zeros $= v_{10}(n!) = \min(v_2(n!), v_5(n!))$. And $v_2(n!) \ge v_5(n!)$, since term-by-term $\lfloor n/2^i\rfloor \ge \lfloor n/5^i\rfloor$. So the min is $v_5$.
\end{proof}

\emph{Example.} $100!$ ends in $v_5(100!)=\lfloor 100/5\rfloor+\lfloor 100/25\rfloor=20+4=24$ zeros.

**The "why" matters.** A student who memorizes "count the fives" will get base 12 wrong. In base 12 $= 2^2\cdot 3$, the count is $\min\left(\lfloor v_2/2\rfloor,\; v_3\right)$, and the binding constraint is *not* obvious in advance.

\begin{theorem}[Legendre, second form]
$$v_p(n!) = \frac{n - s_p(n)}{p-1},$$
where $s_p(n)$ is the sum of the base-$p$ digits of $n$.
\end{theorem}

\begin{proof}
Write $n = \sum_{j=0}^{k} d_j p^j$ in base $p$. Then
$$\left\lfloor \frac{n}{p^i}\right\rfloor = \sum_{j \ge i} d_j p^{j-i}.$$
Summing over $i \ge 1$ and exchanging the order of summation:
$$v_p(n!) = \sum_{i\ge1}\sum_{j\ge i} d_jp^{j-i} = \sum_{j\ge1} d_j \sum_{i=1}^{j} p^{j-i} = \sum_{j\ge1} d_j\left(p^{j-1}+\cdots+1\right) = \sum_{j\ge1}d_j\cdot\frac{p^j-1}{p-1}.$$
Hence
$$v_p(n!) = \frac{1}{p-1}\sum_{j\ge0} d_j(p^j - 1) = \frac{1}{p-1}\left(\sum_j d_jp^j - \sum_j d_j\right) = \frac{n - s_p(n)}{p-1},$$
where the $j=0$ term contributes 0 to the first sum and so may be included freely.
\end{proof}

\emph{Example.} $v_2(10!)=\dfrac{10-s_2(10)}{2-1}=10-2=8$, since $10=1010_2$ has digit sum $s_2(10)=2$.

This form is a genuine labour-saver and connects Legendre's formula to base representation. For example $v_2(100!)$: $100 = 1100100_2$, so $s_2(100) = 3$ and $v_2(100!) = \frac{100-3}{1} = 97$ — one subtraction instead of six divisions.

### Worked examples

\begin{example}
\emph{How many trailing zeros does $100!$ have?}
$$v_5(100!) = \left\lfloor\frac{100}{5}\right\rfloor + \left\lfloor\frac{100}{25}\right\rfloor + \left\lfloor \frac{100}{125}\right\rfloor = 20+4+0 = 24.$$
\end{example}

\begin{example}
\emph{Trailing zeros of $2026!$.}
$$405 + 81 + 16 + 3 + 0 = 505.$$
(From $\lfloor 2026/5\rfloor = 405$, $\lfloor 2026/25\rfloor = 81$, $\lfloor 2026/125\rfloor = 16$, $\lfloor 2026/625\rfloor = 3$, $\lfloor 2026/3125\rfloor = 0$.)
\end{example}

\begin{example}
\emph{How many trailing zeros does $100!$ have in base 12?}

$12 = 2^2\cdot 3$. We need $\max\{k : 12^k \mid 100!\}$, i.e.
$$k = \min\left(\left\lfloor \frac{v_2(100!)}{2}\right\rfloor,\; v_3(100!)\right).$$

$v_2(100!) = 50+25+12+6+3+1 = 97$, so $\lfloor 97/2\rfloor = 48$.
$v_3(100!) = 33+11+3+1 = 48$.

$k = \min(48,48) = 48$.

A near-perfect tie — which is exactly why the problem is worth asking. A student who "counts the fives" by reflex has no idea what to do here.
\end{example}

\begin{example}
\emph{Find the largest $k$ with $2^k \mid \binom{100}{50}$.}

$$v_2\left(\binom{100}{50}\right) = v_2(100!) - 2v_2(50!) = 97 - 2\cdot 47 = 3.$$
(Here $v_2(50!) = 25+12+6+3+1 = 47$.)

Using the digit form as a cross-check: by Kummer's theorem, $v_2\binom{100}{50}$ equals the number of carries when adding $50+50$ in base 2. $50 = 110010_2$; adding it to itself carries in positions 1, 4, 5 — three carries \checkmark
\end{example}

### Isomorphs

1. Trailing zeros of $500!$.
2. Largest $k$ with $3^k \mid 100!$.
3. Largest $k$ with $6^k \mid 50!$.
4. Trailing zeros of $50!$ in base 6.
5. Use the digit form to compute $v_2(1000!)$.
6. Largest $k$ with $5^k \mid \binom{200}{100}$.
7. Find the exponent of 2 in $100!$.
8. How many trailing zeros does $100!$ have?
9. How many trailing zeros does $2024!$ have?
10. Find the exponent of 3 in $50!$.
11. Find the exponent of 7 in $1000!$.
12. What is the largest $k$ with $12^k\mid 100!$?
13. How many trailing zeros does $\binom{100}{50}$ have?
14. Find the exponent of 5 in $\binom{200}{100}$.
15. Find the largest power of 6 dividing $30!$.
16. How many trailing zeros does $50!\cdot50!$ have?
17. Find the exponent of 2 in $\binom{64}{32}$.
18. Find the smallest $n$ with $n!$ ending in exactly 6 zeros.
19. Find the number of $n\le100$ for which $n!$ ends in exactly 24 zeros.
20. Show no $n!$ ends in exactly 5 zeros. Which counts are skipped below 30?
21. Find the largest $k$ with $10^k\mid 1000!$.
22. Find the exponent of 11 in $500!$.
23. Find the largest $k$ with $2^k\mid\binom{100}{50}$.
24. Find the exponent of 3 in $\binom{27}{9}$.
25. How many trailing zeros does $125!$ have in base 5? (That is, the exponent of 5.)
26. Find the largest $k$ with $15^k\mid100!$.
27. How many trailing zeros does $250!$ have?
28. Find the exponent of $7$ in $200!$.
29. How many trailing zeros does $2026!$ have?
30. Find $v_2\!\left(\dbinom{100}{50}\right)$.
31. What is the highest power of $7$ dividing $1000!$?

**Confusable with.** *Prime Factorization, Divisor Count, Divisor Sum*. Divisor counting reads exponents off a factorization you already have; Legendre *produces* the exponent for a number you could never factor by hand.

---

## Quadratic Residues and Modular Obstructions

\begin{trigger}
"Prove no solutions exist." A Diophantine equation containing squares. "Is $n$ a perfect square" for enormous $n$.
\end{trigger}

### Theory

\begin{definition}[Quadratic residue]
Fix a modulus $m$ and an integer $a$ with $\gcd(a,m)=1$. We call $a$ a \textbf{quadratic residue} mod $m$ if $a \equiv x^2 \pmod m$ for some integer $x$ --- that is, if $a$ is a perfect square in the world of remainders mod $m$. Otherwise $a$ is a \textbf{non-residue}. So the quadratic residues are exactly the values the squares $0^2, 1^2, 2^2, \dots$ take mod $m$.
\end{definition}

\emph{Example.} Mod $7$ the squares are $0,1,4,2,2,4,1$, i.e. the set $\{0,1,2,4\}$, so $2$ is a quadratic residue (indeed $3^2 = 9 \equiv 2$) while $3$ is a non-residue --- no square is $\equiv 3\pmod 7$.

For a prime modulus $p$ there is a compact symbol for this, used in the worked examples and isomorphs below (and defined again, with the machinery for computing it, in the closing *Beyond the AMC* section). The **Legendre symbol** is
$$\left(\frac{a}{p}\right) = \begin{cases} +1 & a \text{ is a quadratic residue mod } p,\\ -1 & a \text{ is a non-residue mod } p,\\ \phantom{+}0 & p \mid a.\end{cases}$$
So $\left(\tfrac{2}{7}\right) = +1$ and $\left(\tfrac{3}{7}\right) = -1$. Reading $\left(\frac{a}{p}\right)$ aloud, it is just the yes-or-no question "is $a$ a square mod $p$?" packaged as a $\pm1$.

\begin{theorem}[Square residues for small moduli]
For every integer $n$:
$$n^2 \bmod 4 \in \{0,1\}, \qquad n^2 \bmod 3\in\{0,1\}, \qquad n^2 \bmod 8 \in \{0,1,4\}, \qquad n^2\bmod 9 \in \{0,1,4,7\}.$$
\end{theorem}

\begin{proof}
Congruence respects squaring, so it suffices to square each residue class — a finite check.

Mod 4: $0^2=0$, $1^2=1$, $2^2=4\equiv0$, $3^2=9\equiv 1$. So $\{0,1\}$.

Mod 8: $0,1,4,9\equiv1,16\equiv0,25\equiv1,36\equiv4,49\equiv1$, giving $\{0,1,4\}$.

Mod 3 and mod 9 similarly.
\end{proof}

\begin{corollary}[Odd squares]
If $n$ is odd then $n^2\equiv 1\pmod 8$.
\end{corollary}

\begin{proof}
$n = 2m+1 \Rightarrow n^2 = 4m(m+1)+1$. Among consecutive $m, m+1$ one is even (consecutive integers), so $8 \mid 4m(m+1)$.
\end{proof}

\emph{Example.} $7^2=49\equiv 1\pmod 8$ and $9^2=81\equiv 1\pmod 8$ --- every odd square is $\equiv 1$.

\begin{theorem}[Squares and exponent parity]
A positive integer $n$ is a perfect square $\iff v_p(n)$ is even for every prime $p$.
\end{theorem}

\begin{proof}
($\Leftarrow$) If all $v_p(n) = 2b_p$, then $n = \left(\prod p^{b_p}\right)^2$.
($\Rightarrow$) If $n = m^2$ then $v_p(n) = 2v_p(m)$.
\end{proof}

\emph{Example.} $36=2^2 3^2$ has all-even exponents and is the square $6^2$; $12=2^2\cdot 3$ has an odd exponent on $3$ and is not a square.

### The method — and its honest limits

To prove $E$ has no integer solutions, find a modulus $m$ such that $E$ has no solutions mod $m$. Since a solution over $\mathbb{Z}$ reduces to a solution mod $m$, the absence of one downstairs kills the equation upstairs.

**But the converse fails, and this is the part worth teaching.** Solvability mod every $m$ does *not* imply solvability over $\mathbb{Z}$. So a modular argument that finds no contradiction has not failed — it has *reported evidence*. Students trained exclusively on successful examples develop the belief that a contradiction always exists and they simply haven't found the right modulus. That belief costs them entire problems, because they keep hunting instead of switching methods.

Say it plainly to a student: **a failed modular check is information, not error.**

### Worked examples

\begin{example}[A real obstruction]
\emph{Show $x^2+y^2 = 2027$ has no integer solutions.}

Squares mod 4 are $\{0,1\}$, so $x^2+y^2 \bmod 4 \in \{0,1,2\}$. But $2027 = 4\cdot 506 + 3 \equiv 3\pmod 4$. No solutions. $\blacksquare$
\end{example}

\begin{example}[A check that correctly finds nothing]
\emph{Does $x^2+y^2 = 2026$ have solutions with $x,y$ both odd?}

If both are odd, then by the corollary $x^2\equiv y^2\equiv 1 \pmod 8$, so $x^2+y^2\equiv 2\pmod 8$. And $2026 = 8\cdot 253+2 \equiv 2\pmod 8$. \textbf{Consistent.} The check passes.

Mod 4 likewise: $1+1 = 2$ and $2026\equiv 2$. Consistent.

The checks refuse to produce a contradiction — correctly, because solutions exist: $2026 = 45^2+1^2 = 2025+1$, and both 45 and 1 are odd.

If you had assumed the statement was false and gone hunting for the right modulus, you would still be hunting. The tool told you the truth; you have to be willing to hear it.
\end{example}

\begin{example}
\emph{Show $x^2 - 3y^2 = 2$ has no integer solutions.}

Work mod 3: the equation becomes $x^2 \equiv 2 \pmod 3$. But squares mod 3 are $\{0,1\}$. Contradiction. $\blacksquare$

Why mod 3? Because it annihilates the $3y^2$ term. \textbf{Choose the modulus that deletes a term} — that is the heuristic, not trial and error.
\end{example}

\begin{example}
\emph{Find the smallest positive $k$ with $180k$ a perfect square.}

$180 = 2^2\cdot 3^2\cdot 5$. The exponents are $2,2,1$; only the 5 is odd. To make all even, multiply by $5$. So $k=5$, and $180\cdot 5 = 900 = 30^2$ \checkmark

General principle: $k$ is the product of the primes appearing to odd exponent — the \emph{squarefree part} of $n$.
\end{example}

\begin{example}
\emph{Show that $n^2+(n+1)^2$ can be a perfect square, and find one.}

$3^2+4^2 = 25 = 5^2$. Done — one example settles an existence claim.

(The full solution set is generated by the Pell-like recursion $3,20,119,\dots$, giving $3^2+4^2=5^2$, $20^2+21^2=29^2$, $119^2+120^2 = 169^2$. Well beyond AMC 10, but worth knowing the question has infinitely many answers.)
\end{example}

### Isomorphs

1. Show $x^2+y^2 = 3z^2$ has no solutions in positive integers. (Mod 4, plus a descent.)
2. Smallest positive $k$ with $500k$ a perfect square.
3. Smallest positive $k$ with $72k$ a perfect cube.
4. Show that $n^2+2$ is never divisible by 4.
5. Show no perfect square ends in the digits 2, 3, 7, or 8.
6. Prove that $2^n + 1$ is never a perfect square for $n \ge 1$... or find a counterexample. (Careful — check $n=3$.)
7. Is 2 a quadratic residue mod 7?
8. How many quadratic residues are there mod 13 (nonzero)?
9. Show $x^2+y^2=3$ has no integer solutions. Which modulus obstructs it?
10. Show $x^2\equiv3\pmod4$ is impossible. List the squares mod 4.
11. Find all quadratic residues mod 11.
12. Is $x^2+y^2=2024$ solvable in integers?
13. Show $x^3+y^3=z^3+3$ has no solutions. Which modulus?
14. Compute $\left(\frac{5}{13}\right)$.
15. Compute $\left(\frac{7}{11}\right)$ using reciprocity.
16. For which primes $p$ is $-1$ a quadratic residue? Test $p=13$ and $p=19$.
17. Show $3x^2+2=y^2$ has no integer solutions. Which modulus works?
18. How many solutions has $x^2\equiv4\pmod{15}$ with $0\le x<15$?
19. Is 10 a quadratic residue mod 13?
20. Find all $x$ with $x^2\equiv2\pmod7$.
21. Show that $n^2+1$ is never divisible by 7. Why?
22. Compute $\left(\frac{2}{p}\right)$ for $p=17$ and $p=19$.
23. For how many $a$ with $1\le a\le 22$ is $a$ a QR mod 23?
24. Show $x^2+y^2+z^2=7$ has no solutions in integers? Test mod 8.
25. Is 5 a quadratic residue mod 19?
26. Show $2^n+1$ is never divisible by 7 for $n\ge1$. Which cycle?
27. Is $x^2+y^2=2023$ solvable in integers? (yes/no, with reason)
28. How many nonzero quadratic residues are there mod $13$?
29. Find the set of values $x^2\bmod 8$ can take.
30. Compute the Legendre symbol $\left(\dfrac{7}{11}\right)$.
31. Can $7\mid n^2+1$ for some integer $n$? (yes/no)

**Confusable with.** *Modular Arithmetic*. Plain modular arithmetic *computes*; *Quadratic Residues and Modular Obstructions* uses modular arithmetic to *prove a negative*. Different intent, different trigger.

---

## Fractions, Terminating Decimals, Lowest Terms

\begin{trigger}
"In lowest terms," "terminating decimal," "repeating decimal," "the fraction $\frac{n}{2026}$."
\end{trigger}

### Theory

\begin{theorem}[Termination criterion]
Let $\frac{a}{b}$ be in lowest terms with $b>0$. Its decimal expansion terminates $\iff$ $b = 2^s5^t$ for some $s,t\ge0$.
\end{theorem}

\begin{proof}
($\Leftarrow$) If $b = 2^s5^t$, let $k = \max(s,t)$. Then $b \mid 10^k$, so $\frac{a}{b} = \frac{a\cdot(10^k/b)}{10^k}$, which is a terminating decimal with at most $k$ places.

($\Rightarrow$) If the expansion terminates with $k$ places, then $\frac{a}{b} = \frac{c}{10^k}$ for some integer $c$, so $a\cdot 10^k = bc$, giving $b \mid a\cdot 10^k$. Since $\gcd(a,b)=1$, Bézout gives $b \mid 10^k = 2^k5^k$. So $b$'s only primes are 2 and 5.
\end{proof}

\emph{Example.} $\tfrac{1}{8}=0.125$ terminates because $8=2^3$; $\tfrac{1}{6}=0.1\overline{6}$ does not, because $6=2\cdot 3$ carries a factor of $3$.

\begin{theorem}[Period of a repeating decimal]
Let $\frac{a}{b}$ be in lowest terms, and write $b = 2^s5^t b'$ with $\gcd(b',10)=1$. If $b'>1$, the decimal expansion is eventually periodic with period exactly
$$\mathrm{ord}_{b'}(10).$$
\end{theorem}

\begin{proof}[Proof sketch]
Multiplying by $10^{\max(s,t)}$ shifts the decimal point and leaves a fraction with denominator $b'$; this changes only the pre-period. So assume $b = b'$, $\gcd(b,10)=1$.

The expansion of $\frac{a}{b}$ has period $k$ iff $10^k \cdot \frac{a}{b}$ and $\frac{a}{b}$ have the same fractional part, iff $b \mid a(10^k - 1)$, iff $b \mid 10^k-1$ (as $\gcd(a,b)=1$), iff $10^k \equiv 1 \pmod b$. The least such $k$ is $\mathrm{ord}_b(10)$ by definition, and by the order theorem of Fermat and Euler the set of valid $k$ is exactly the multiples of it.
\end{proof}

So terminating decimals is Fermat and Euler in disguise: **the period of $1/b$ is the order of 10 mod $b$.** That is why $1/7$ has period 6 (the order of 10 mod 7 is 6) and $1/11$ has period 2 ($10^2 = 100 \equiv 1 \pmod{11}$).

\begin{theorem}[Counting fractions in lowest terms]
The number of $n \in [1,m]$ with $\gcd(n,m)=1$ is $\varphi(m)$.
\end{theorem}

\begin{proof}
This is the definition of $\varphi$; the content is the formula, proved in the Chinese Remainder Theorem.
\end{proof}

\emph{Example.} Among $1,\dots,12$ the integers coprime to $12$ are $1,5,7,11$, so $\varphi(12)=4$.

### Worked examples

\begin{example}
\emph{How many of $\frac{1}{2026}, \frac{2}{2026},\dots,\frac{2025}{2026}$ are in lowest terms?}

$2026 = 2\cdot 1013$. Is 1013 prime? Test primes up to $\sqrt{1013} \approx 31.8$: not divisible by 2,3,5,7,11,13,17,19,23,29,31. So yes, prime.

$$\varphi(2026) = \varphi(2)\varphi(1013) = 1\cdot 1012 = 1012.$$

Note we want $n\in[1,2025]$, but $\gcd(2026,2026) = 2026 \ne 1$, so the count over $[1,2026]$ and over $[1,2025]$ agree. Answer: $1012$.
\end{example}

\begin{example}
\emph{For how many $n$ with $1\le n\le 100$ does $\frac{n}{100}$ terminate?}

All 100. After reduction, the denominator divides 100, whose only primes are 2 and 5. So termination is automatic.

The trap is starting to compute $\gcd(n,100)$ for each $n$. The criterion is about the \emph{reduced} denominator, and every divisor of $100 = 2^25^2$ is of the form $2^s5^t$.
\end{example}

\begin{example}
\emph{Find the period of $\frac{1}{13}$, and of $\frac{1}{7}$.}

$\mathrm{ord}_{13}(10)$: divides $\varphi(13)=12$. Test: $10^1=10$, $10^2 = 100\equiv 9$, $10^3 \equiv 90\equiv 12 \equiv -1$, so $10^6 \equiv 1$. Since $10^3 \equiv -1 \ne 1$ and $10^2\ne1$, $10^1 \ne 1$, the order is 6.
Indeed $\frac{1}{13} = 0.\overline{076923}$ — six digits.

$\mathrm{ord}_7(10)$: $10\equiv 3$, and powers of 3 mod 7 are $3,2,6,4,5,1$ — order 6. And $\frac{1}{7} = 0.\overline{142857}$ \checkmark
\end{example}

\begin{example}
\emph{Convert $0.\overline{27}$ to a fraction, using the theory rather than the trick.}

Period 2 means $10^2 x - x = 27$, i.e. $99x = 27$, so $x = \frac{27}{99} = \frac{3}{11}$.

Why 99? Because $10^2 - 1 = 99$, and the theorem says the denominator of a period-$k$ repeating decimal divides $10^k-1$. Consistent: $\mathrm{ord}_{11}(10) = 2$ \checkmark
\end{example}

### Isomorphs

1. How many of $\frac{1}{2025},\dots,\frac{2024}{2025}$ are in lowest terms?
2. What is the period of $\frac{1}{17}$?
3. For which $n \le 20$ does $\frac{1}{n}$ terminate?
4. Express $0.\overline{123}$ as a fraction in lowest terms.
5. Compute $\varphi(1000)$.
6. Find the smallest $n$ such that $\frac{1}{n}$ has period exactly 3. (Hint: you need $\mathrm{ord}_n(10)=3$, so $n \mid 999$ but $n \nmid 9$.)
7. For how many $n$ with $1\le n\le100$ does $\frac{1}{n}$ terminate?
8. Find the period of $\frac{1}{7}$.
9. Find the period of $\frac{1}{13}$.
10. Express $0.\overline{36}$ as a fraction in lowest terms.
11. Express $0.1\overline{6}$ as a fraction in lowest terms.
12. How many digits are in the repeating block of $\frac{1}{27}$?
13. For how many $n\le50$ does $\frac{1}{n}$ have period exactly 1?
14. Find the smallest $n$ for which $\frac{1}{n}$ has period 6.
15. How many terminating decimals $\frac{n}{2024}$ are there with $1\le n\le2024$?
16. Express $0.\overline{142857}$ as a fraction.
17. Find the 100th digit after the decimal point of $\frac{1}{7}$.
18. How many fractions $\frac{k}{15}$ with $1\le k\le15$ are in lowest terms?
19. Find the period of $\frac{1}{101}$.
20. Express $2.\overline{3}$ as a fraction.
21. For how many $n\le100$ does $\frac{1}{n}$ have a purely periodic decimal (no pre-period)?
22. Find the smallest denominator $n$ with $\frac{1}{n}$ of period 3.
23. How many of $\frac{1}{1},\dots,\frac{1}{20}$ terminate?
24. Express $0.\overline{9}$ as a fraction.
25. Find the length of the repeating block of $\frac{1}{37}$.
26. How many $n\le30$ give $\frac{1}{n}$ a period dividing 2?
27. How many of $\dfrac{1}{n}$ for $n=1,\dots,20$ terminate?
28. Find the length of the repeating block of $\dfrac{1}{7}$.
29. How many fractions $\dfrac{k}{2026}$ ($1\le k\le2026$) are in lowest terms?
30. Find the $50$th digit after the decimal point of $\dfrac{1}{13}$.
31. Of $\{6,8,12,15,40\}$, how many give a terminating $\dfrac{1}{n}$?

**Confusable with.** *GCD, LCM, and the Euclidean Algorithm*. Lowest terms is a gcd condition, so gcd and lcm is the engine; *Fractions, Terminating Decimals, Lowest Terms* is the packaging the contest uses.

---

## Consecutive Integers and Guaranteed Divisibility

\begin{trigger}
Products of consecutive integers. "Show that $n(n+1)(n+2)$ is divisible by 6." The word \textbf{always}.
\end{trigger}

### Theory

\begin{theorem}[Consecutive integers hit every residue]
Among any $k$ consecutive integers, exactly one is divisible by $k$. More precisely, they represent each residue class mod $k$ exactly once.
\end{theorem}

\begin{proof}
The integers are $n, n+1, \dots, n+k-1$. Two of them, $n+i$ and $n+j$ with $0\le i<j\le k-1$, are congruent mod $k$ iff $k \mid (j-i)$; but $0<j-i<k$, so this never happens. So the $k$ integers lie in $k$ distinct residue classes, and there are exactly $k$ classes --- so each occurs once. This is the pigeonhole principle in its injective form: $k$ items dropped into $k$ classes with no two sharing a class must fill every class exactly once.
\end{proof}

\emph{Example.} Among $7,8,9$ the residues mod $3$ are $1,2,0$ --- each once --- and the multiple of $3$ is $9$.

\begin{theorem}[The product of $k$ consecutive integers is divisible by $k!$]
For any integer $n$ and positive integer $k$,
$$k! \;\Big|\; n(n+1)\cdots(n+k-1).$$
\end{theorem}

\begin{proof}
For $n \ge 1$, the product equals $\frac{(n+k-1)!}{(n-1)!} = k!\binom{n+k-1}{k}$, and binomial coefficients are integers because they \emph{count} $k$-element subsets of an $(n+k-1)$-element set (combinations). So the product is $k!$ times an integer.

For $n \le 0$: if any factor is 0 the product is 0 and divisibility is trivial; otherwise all factors are negative and the product is $\pm$ a product of $k$ consecutive positive integers, reducing to the previous case.
\end{proof}

\emph{Example.} $6\cdot 7\cdot 8 = 336 = 3!\cdot 56$, so $3!=6$ divides the product of these three consecutive integers.

That proof is worth dwelling on with a student. A *divisibility* statement was proved by a *counting* argument — the integrality of $\binom{n}{k}$ is a combinatorial fact, and it does number-theoretic work. There is no separate "number theory proof" needed. The chapters are one subject.

\begin{corollary}
$n^3-n$ is divisible by 6, and $n^5-n$ by 30, for every integer $n$.
\end{corollary}

\begin{proof}
$n^3-n = (n-1)n(n+1)$: three consecutive integers, so divisible by $3! = 6$.

$n^5-n = n(n^2-1)(n^2+1) = (n-1)n(n+1)(n^2+1)$. The first three give $6$. For 5: Fermat says $n^5\equiv n \pmod 5$ directly, so $5 \mid n^5-n$. Since $\gcd(6,5)=1$, $30 \mid n^5-n$.
\end{proof}

\emph{Example.} At $n=3$: $n^3-n=24=6\cdot 4$ and $n^5-n=240=30\cdot 8$.

### Worked examples

\begin{example}
\emph{Show $n^3-n$ is divisible by 6 for every integer $n$, without quoting the $k!$ theorem.}

$n^3-n = (n-1)n(n+1)$.

Among any 2 consecutive integers one is even, and we have at least two consecutive here, so $2 \mid$ the product. Among any 3 consecutive integers one is divisible by 3, so $3\mid$ the product. As $\gcd(2,3)=1$, $6 \mid$ the product. $\blacksquare$
\end{example}

\begin{example}
\emph{What is the largest integer that always divides $n(n+1)(n+2)(n+3)$?}

By the theorem, $4! = 24$ always divides it. Can anything larger always divide it? Take $n=1$: the product is $1\cdot2\cdot3\cdot4 = 24$. So no integer larger than 24 divides \emph{this} instance, hence none always divides. Answer: $24$.

The structure of the argument matters: the theorem gives a lower bound; \textbf{a single example gives the matching upper bound.} Both halves are needed.
\end{example}

\begin{example}
\emph{Show that $\frac{n(n+1)}{2}$ is an integer, three ways.}

(i) Two consecutive integers, one even, so $2\mid n(n+1)$.
(ii) It equals $\binom{n+1}{2}$, which counts pairs, hence is an integer.
(iii) It is the sum $1+2+\cdots+n$ of integers (arithmetic series).
\end{example}

\begin{example}
\emph{Show $24 \mid n(n^2-1)$ for every odd $n$.}

$n(n^2-1) = (n-1)n(n+1)$. Since $n$ is odd, $n-1$ and $n+1$ are consecutive \emph{even} numbers, so one of them is divisible by 4 and the other by 2 — giving $8 \mid (n-1)(n+1)$. And $3$ divides one of the three consecutive integers. As $\gcd(8,3)=1$, we get $24 \mid$ the product. $\blacksquare$

Note that the generic bound from the $k!$ theorem is only 6 here; the extra hypothesis (n odd) bought a factor of 4. Special hypotheses beat general theorems.
\end{example}

### Isomorphs

1. Show $n^5-n$ is divisible by 30 for all $n$.
2. Largest integer always dividing $n(n+1)(n+2)(n+3)(n+4)$.
3. Show $6 \mid n^3+5n$ for all integers $n$.
4. Show that the product of any 3 consecutive even integers is divisible by 48.
5. Prove $\binom{2n}{n}$ is even for $n\ge1$.
6. Show $n^7 \equiv n \pmod{42}$ for all $n$.
7. Show the product of any 3 consecutive integers is divisible by 6. What is the largest guaranteed divisor?
8. What is the largest integer dividing $n(n+1)(n+2)(n+3)$ for every $n$?
9. Show $n^3-n$ is divisible by 6 for all $n$.
10. What is the largest integer dividing $n^5-n$ for all $n$?
11. Show $n^2+n$ is always even.
12. What is the largest integer dividing $n(n+1)(2n+1)$ for all $n$?
13. Find the largest integer dividing the product of 5 consecutive integers.
14. Show $n^7-n$ is divisible by 42 for all $n$.
15. Show the product of any 2 consecutive even integers is divisible by 8.
16. What is the largest integer dividing $n^3+3n^2+2n$ for all $n$?
17. Show that among any 3 consecutive integers, one is divisible by 3.
18. What is the largest integer dividing $n(n^2-1)(n^2+1)$ for every $n$? Test $n=2,3,4$.
19. Show $4^n+15n-1$ is divisible by 9 for all $n\ge1$. Test $n=1,2$.
20. What is the largest integer dividing $n^4-n^2$ for all $n$?
21. Show the sum of any 3 consecutive integers is divisible by 3.
22. Is the sum of any 4 consecutive integers divisible by 4? Justify.
23. What is the largest integer dividing $n^2(n^2-1)$ for all $n$?
24. Show $6\mid n^3+5n$ for all $n$.
25. What is the largest integer dividing $n(n+2)(n+4)$ for all odd $n$?
26. Show $2^n+1$ is divisible by 3 exactly when $n$ is odd.
27. Compute $\dfrac{7\cdot8\cdot9\cdot10}{24}$ (illustrating $24\mid$ four consecutive).
28. Find the largest integer dividing $n^3-n$ for all integers $n$.
29. Find the largest integer dividing $n^5-n$ for all integers $n$.
30. For any $6$ consecutive integers, what is the largest guaranteed divisor of their product?
31. Find the largest integer dividing $n^7-n$ for all integers $n$.

**Confusable with.** *Prime Factorization, Divisor Count, Divisor Sum*. Here divisibility is guaranteed *for all $n$* by structure; in divisor counting it is computed for one specific number. **"Always" is the trigger word.**

---

## Telescoping and Digit Manipulation

\begin{trigger}
A sum whose consecutive terms nearly cancel: $\sum\frac{1}{n(n+1)}$. Also sums of digit-related functions over a range.
\end{trigger}

### Theory

\begin{theorem}[Telescoping]
For any function $f$ defined on $\{1,\dots,N+1\}$,
$$\sum_{n=1}^{N}\left[f(n)-f(n+1)\right] = f(1)-f(N+1).$$
\end{theorem}

\begin{proof}
Induct on $N$. For $N=1$ both sides are $f(1)-f(2)$. If it holds for $N-1$, then
$$\sum_{n=1}^{N}[f(n)-f(n+1)] = \left(f(1)-f(N)\right) + \left(f(N)-f(N+1)\right) = f(1)-f(N+1). \qedhere$$
\end{proof}

\emph{Example.} $\sum_{n=1}^{3}\left(\tfrac{1}{n}-\tfrac{1}{n+1}\right)=1-\tfrac{1}{4}=\tfrac{3}{4}$, everything between cancelling.

The theorem is trivial; the archetype is **finding $f$**. Partial fractions is the standard route.

\begin{proposition}[Partial fractions for the standard shape]
$$\frac{1}{n(n+k)} = \frac{1}{k}\left(\frac{1}{n} - \frac{1}{n+k}\right).$$
\end{proposition}

\begin{proof}
$\frac{1}{n} - \frac{1}{n+k} = \frac{(n+k)-n}{n(n+k)} = \frac{k}{n(n+k)}$. Divide by $k$.
\end{proof}

\emph{Example.} $\dfrac{1}{3\cdot 5}=\tfrac{1}{2}\left(\tfrac{1}{3}-\tfrac{1}{5}\right)=\tfrac{1}{2}\cdot\tfrac{2}{15}=\tfrac{1}{15}$.

\begin{theorem}[The general shifted telescope]
$$\sum_{n=1}^{N}\frac{1}{n(n+k)} = \frac{1}{k}\left(\sum_{n=1}^{k}\frac{1}{n} - \sum_{n=N+1}^{N+k}\frac{1}{n}\right).$$
\end{theorem}

\begin{proof}
By the proposition the sum is $\frac{1}{k}\sum_{n=1}^N\left(\frac{1}{n} - \frac{1}{n+k}\right) = \frac{1}{k}\left(\sum_{n=1}^{N}\frac{1}{n} - \sum_{n=k+1}^{N+k}\frac{1}{n}\right)$. The two sums overlap on $[k+1, N]$, which cancels, leaving the first $k$ terms of the first sum and minus the last $k$ terms of the second.
\end{proof}

\emph{Example.} $\sum_{n=1}^{4}\dfrac{1}{n(n+2)}=\tfrac{1}{2}\!\left(1+\tfrac{1}{2}-\tfrac{1}{5}-\tfrac{1}{6}\right)=\tfrac{17}{30}$ --- with $k=2$, two terms survive at each end.

**This is the part students get wrong.** For $k=1$ exactly one term survives at each end. For $k \ge 2$, **$k$ terms survive at each end**. A student who memorizes the $k=1$ answer and applies its shape at $k=3$ will be wrong every time.

\begin{proposition}[Digit-sum over a full range]
$$\sum_{n=0}^{10^k - 1} S(n) = 45k\cdot 10^{k-1},$$
where $S$ is the base-10 digit sum.
\end{proposition}

\begin{proof}
Write every integer in $[0, 10^k-1]$ as a $k$-digit string with leading zeros allowed — a bijection onto all such strings. In each of the $k$ positions, each digit $0$–$9$ appears equally often, namely $10^{k-1}$ times (fix the digit, and the other $k-1$ positions range freely — the multiplication principle). So the total contribution of one position is $10^{k-1}(0+1+\cdots+9) = 45\cdot 10^{k-1}$, and there are $k$ positions.
\end{proof}

\emph{Example.} $\sum_{n=0}^{99}S(n)=45\cdot 2\cdot 10^{1}=900$, summing the digit sums of $00$ through $99$.

This is a *counting* proof of a number-theoretic sum — the multiplication principle again. The lesson repeats because it is the most important one in the chapter.

### Worked examples

\begin{example}
\emph{Compute $\sum_{n=1}^{99}\frac{1}{n(n+1)}$.}

$$\sum_{n=1}^{99}\left(\frac{1}{n} - \frac{1}{n+1}\right) = 1 - \frac{1}{100} = \frac{99}{100}.$$
\end{example}

\begin{example}
\emph{Compute $\sum_{n=1}^{50}\frac{1}{n(n+2)}$.}

Here $k=2$, so \emph{two} terms survive at each end:
$$\frac{1}{2}\left(\frac{1}{1}+\frac{1}{2} - \frac{1}{51} - \frac{1}{52}\right) = \frac{1}{2}\left(\frac{3}{2} - \frac{103}{2652}\right) = \frac{3875}{5304}.$$
\end{example}

\begin{example}
\emph{Compute $\sum_{n=1}^{999} S(n)$.}

By the proposition with $k=3$: $45\cdot 3\cdot 100 = 13500$. (Including $n=0$ adds nothing.)
\end{example}

\begin{example}
\emph{Compute $\prod_{n=2}^{100}\left(1-\frac{1}{n^2}\right)$.}

Factor each term — always factor first:
$$1 - \frac{1}{n^2} = \frac{n^2-1}{n^2} = \frac{(n-1)(n+1)}{n\cdot n}.$$
So the product is
$$\prod_{n=2}^{100}\frac{n-1}{n}\cdot\prod_{n=2}^{100}\frac{n+1}{n} = \frac{1}{100}\cdot\frac{101}{2} = \frac{101}{200}.$$
Two telescopes running at once: the first collapses to $\frac{1}{100}$, the second to $\frac{101}{2}$.
\end{example}

### Isomorphs

1. Compute $\sum_{n=1}^{20}\frac{1}{n(n+1)}$.
2. Compute $\sum_{n=1}^{10}\frac{1}{n(n+3)}$.
3. Compute $\sum_{n=1}^{9999} S(n)$.
4. Compute $\prod_{n=2}^{50}\frac{n^2-1}{n^2}$.
5. Compute $\sum_{n=1}^{99}\frac{1}{\sqrt{n}+\sqrt{n+1}}$. (Rationalize first.)
6. Compute $\sum_{n=1}^{N}\frac{n}{(n+1)!}$. (Hint: $\frac{n}{(n+1)!} = \frac{1}{n!}-\frac{1}{(n+1)!}$.)
7. Evaluate $\sum_{n=1}^{99}\frac{1}{n(n+1)}$.
8. Evaluate $\sum_{n=1}^{50}\frac{1}{n(n+2)}$.
9. Evaluate $\prod_{n=2}^{100}\left(1-\frac{1}{n}\right)$.
10. Evaluate $\prod_{n=2}^{50}\frac{n^2-1}{n^2}$.
11. Evaluate $\sum_{n=1}^{20}\frac{1}{\sqrt{n}+\sqrt{n+1}}$.
12. Evaluate $\sum_{n=1}^{99}\log\left(\frac{n+1}{n}\right)$.
13. Evaluate $\sum_{n=1}^{30}\frac{1}{n(n+1)(n+2)}$.
14. Find the sum $\frac{1}{1\cdot3}+\frac{1}{3\cdot5}+\cdots+\frac{1}{99\cdot101}$.
15. Evaluate $\prod_{n=1}^{10}\frac{n}{n+1}$.
16. Evaluate $\sum_{n=1}^{100}\left(\frac{1}{n} - \frac{1}{n+1}\right)$.
17. Find $\sum_{k=1}^{10} k\cdot k!$.
18. Evaluate $\sum_{n=1}^{63}\frac{1}{\sqrt{n}+\sqrt{n+1}}$.
19. Evaluate $\prod_{n=2}^{20}\left(1-\frac{1}{n^2}\right)$.
20. Find $\sum_{n=1}^{40}\frac{2n+1}{n^2(n+1)^2}$.
21. Evaluate $\sum_{n=1}^{24}\frac{1}{n(n+1)}$ and express in lowest terms.
22. Evaluate $\sum_{k=1}^{99}\frac{1}{k(k+1)}$ then multiply by 100.
23. Find $\sum_{n=1}^{15}\left(\frac{1}{2n-1}-\frac{1}{2n+1}\right)$.
24. Evaluate $\sum_{n=1}^{35}\frac{1}{n(n+1)}$.
25. Find $\sum_{n=2}^{10}\log_2\left(\frac{n}{n-1}\right)$.
26. Evaluate $\sum_{n=1}^{8}\frac{1}{\sqrt{n}+\sqrt{n+1}}$.
27. Compute $\displaystyle\sum_{n=1}^{99}\frac{1}{n(n+1)}$.
28. Compute $\displaystyle\sum_{n=1}^{50}\frac{1}{n(n+2)}$.
29. Find $\displaystyle\sum_{n=1}^{2025}\frac{1}{\sqrt{n}+\sqrt{n+1}}$.
30. Compute $\displaystyle\sum_{n=0}^{99}S(n)$, where $S$ is the base-ten digit sum.
31. Find $\displaystyle\prod_{n=2}^{100}\left(1-\frac{1}{n^2}\right)$.

**Confusable with.** *Telescoping Sums and Products*. Same technique, both chapters, because the contest disguises it as both. If the terms are fractions of integers, you'll meet it here.

---

## Beyond the AMC: Four Olympiad Tools

**Nothing here is needed for the AMC.** As with the Algebra chapter's closing section, this is a bridge, not a catalogue — and the same warning applies: the archetype thesis stops at the AMC's door. Olympiad number theory has a small toolkit and an unbounded demand for ingenuity, and only the toolkit can be handed over.

Four tools, chosen because they recur constantly and because each is reachable from what this chapter already proved.

### Wilson's theorem

\begin{theorem}[Wilson]
An integer $p>1$ is prime if and only if
$$(p-1)! \equiv -1 \pmod p.$$
\end{theorem}

\begin{proof}
($\Rightarrow$) Let $p$ be prime. Every $a \in \{1,\dots,p-1\}$ is invertible mod $p$, and its inverse is unique and lies in the same set. Pair each $a$ with $a^{-1}$.

An element is \emph{self}-paired exactly when $a \equiv a^{-1}$, i.e. $a^2\equiv1$, i.e. $p \mid (a-1)(a+1)$. By Euclid's lemma $p$ divides one factor, so $a \equiv 1$ or $a\equiv p-1$. Those two are the only fixed points.

The remaining $p-3$ elements split into $\frac{p-3}{2}$ genuine pairs, each contributing a product of $1$. Hence
$$(p-1)! \equiv 1\cdot(p-1)\cdot 1^{(p-3)/2} \equiv -1 \pmod p.$$

($\Leftarrow$) Suppose $n$ is composite and $n>4$; write $n = ab$ with $1<a\le b<n$. If $a<b$ then both appear among $1,\dots,n-1$, so $n = ab \mid (n-1)!$. If $a = b$ then $n = a^2$ with $a>2$, so $a$ and $2a$ are distinct and both below $n$, giving $2a^2 \mid (n-1)!$ and hence $n \mid (n-1)!$. Either way $(n-1)!\equiv 0 \not\equiv -1$. The case $n=4$ is checked directly: $3! = 6 \equiv 2 \pmod 4$.
\end{proof}

\emph{Example.} $p=7$: $(7-1)!=720=103\cdot 7-1\equiv -1\pmod 7$. Composite $6$: $(6-1)!=120\equiv 0\not\equiv -1\pmod 6$.

**Wilson is a primality *characterization*, not a primality *test*** — computing $(p-1)!$ is far worse than trial division. Its real use is structural: it is the standard way to evaluate factorials modulo a prime, and it is the engine behind results on when $-1$ is a quadratic residue.

### Primitive roots

\begin{definition}
$g$ is a \emph{primitive root} mod $n$ if $\operatorname{ord}_n(g) = \varphi(n)$ — that is, the powers of $g$ run through every residue coprime to $n$.
\end{definition}

\emph{Example.} $3$ is a primitive root mod $7$: its powers $3,2,6,4,5,1$ run through all six units.

\begin{theorem}[Existence]
A primitive root mod $n$ exists if and only if $n \in \{1, 2, 4, p^k, 2p^k\}$ for an odd prime $p$.
\end{theorem}

\emph{Example.} Primitive roots exist mod $7,9,10,14$ (each of the form $p^k$ or $2p^k$), but not mod $8,12,15$.

We **quote** this without proof. The existence half for prime $n$ needs a counting argument over the divisors of $p-1$; the rest is casework. It is the one genuinely heavy prerequisite in this section, and pretending otherwise would be dishonest.

\begin{proposition}[How many]
If a primitive root mod $m$ exists, there are exactly $\varphi(\varphi(m))$ of them.
\end{proposition}

\begin{proof}
Let $g$ be one, so every unit is $g^k$ for a unique $k \in \{0,\dots,\varphi(m)-1\}$. The order of $g^k$ is $\frac{\varphi(m)}{\gcd(k,\varphi(m))}$ — this is the order theorem proved earlier in the chapter. So $g^k$ is a primitive root exactly when $\gcd(k,\varphi(m)) = 1$, and the number of such $k$ is $\varphi(\varphi(m))$ by definition.
\end{proof}

\emph{Example.} Mod $7$ there are $\varphi(\varphi(7))=\varphi(6)=2$ primitive roots, namely $3$ and $5$.

\begin{theorem}[Euler's criterion]
For an odd prime $p$ and $p\nmid a$,
$$a^{(p-1)/2} \equiv \begin{cases} +1 & \text{if } a \text{ is a quadratic residue mod } p,\\ -1 & \text{otherwise.}\end{cases}$$
\end{theorem}

\begin{proof}
Let $g$ be a primitive root mod $p$ and write $a = g^k$.

If $k$ is even, say $k = 2m$, then $a = \left(g^m\right)^2$ is a residue, and $a^{(p-1)/2} = g^{m(p-1)} = 1$ by Fermat.

If $k$ is odd, then $a^{(p-1)/2} = \left(g^{(p-1)/2}\right)^{k}$. Now $t = g^{(p-1)/2}$ satisfies $t^2 = 1$ and $t \ne 1$ (else $g$ would have order dividing $\frac{p-1}{2}$, contradicting that it is primitive), so $t = -1$. Hence $a^{(p-1)/2} = (-1)^k = -1$.

Finally, the residues are exactly the even powers of $g$: there are $\frac{p-1}{2}$ of each, and squares are even powers by construction.
\end{proof}

\emph{Example.} Mod $7$: $2^{3}=8\equiv 1$, so $2$ is a residue (indeed $3^2\equiv 2$); $3^{3}=27\equiv 6\equiv -1$, so $3$ is a non-residue.

\begin{definition}[Legendre symbol]
Recall the symbol introduced in the \emph{Quadratic Residues} archetype: for an odd prime $p$ and $p \nmid a$, set $\left(\frac{a}{p}\right) = +1$ if $a$ is a quadratic residue mod $p$ and $-1$ otherwise; and $\left(\frac{a}{p}\right)=0$ if $p \mid a$.
\end{definition}

\emph{Example.} $\left(\tfrac{2}{7}\right)=+1$ (as $3^2\equiv 2$) and $\left(\tfrac{3}{7}\right)=-1$ (no square is $\equiv 3$).

\begin{theorem}[Quadratic reciprocity, with its supplements]
For distinct odd primes $p,q$:
$$\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}},$$
$$\left(\frac{-1}{p}\right) = (-1)^{\frac{p-1}{2}}, \qquad \left(\frac{2}{p}\right) = (-1)^{\frac{p^2-1}{8}}.$$
\end{theorem}

\emph{Example.} For $p=3$, $q=7$: $\left(\tfrac{3}{7}\right)\left(\tfrac{7}{3}\right)=(-1)^{1\cdot 3}=-1$; the supplements give $\left(\tfrac{-1}{7}\right)=(-1)^3=-1$ and $\left(\tfrac{2}{7}\right)=(-1)^{6}=+1$.

\begin{lemma}[Gauss]
Let $p$ be an odd prime and $p \nmid a$. Reduce each of $a, 2a, \dots, \frac{p-1}{2}a$ modulo $p$ to lie in $(0,p)$, and let $\mu$ be how many of these reduced values exceed $\frac{p}{2}$. Then $\left(\frac{a}{p}\right) = (-1)^\mu$.
\end{lemma}

\begin{proof}
Call the reduced values exceeding $\frac{p}{2}$ by $r_1,\dots,r_\mu$ and those below it $s_1,\dots,s_\nu$, so $\mu+\nu = \frac{p-1}{2}$. Every $p-r_i$ and every $s_j$ lies in $\left(0,\frac{p}{2}\right)$, hence in $\left\{1,\dots,\frac{p-1}{2}\right\}$. We claim these $\frac{p-1}{2}$ numbers are exactly that set, each once.

They are distinct within each family, since $ka \equiv la \pmod p$ forces $k \equiv l$. And $p - r_i \ne s_j$: if $r_i \equiv ka$ and $s_j \equiv la$ with $p - r_i = s_j$, then $(k+l)a \equiv 0$, so $p \mid k+l$ — impossible for $2 \le k+l \le p-1$. Counting $\frac{p-1}{2}$ distinct elements in a set of that size settles it.

Multiplying them all together, $\prod_i(p-r_i)\prod_j s_j = \left(\frac{p-1}{2}\right)!$. But $p - r_i \equiv -r_i$, so
$$\left(\tfrac{p-1}{2}\right)! \equiv (-1)^\mu \prod_i r_i \prod_j s_j \equiv (-1)^\mu\, a^{(p-1)/2}\left(\tfrac{p-1}{2}\right)! \pmod p,$$
the last step because $\{r_i\}\cup\{s_j\}$ is $\left\{a,2a,\dots,\frac{p-1}{2}a\right\}$ reduced. Cancelling $\left(\frac{p-1}{2}\right)!$, which is coprime to $p$, gives $a^{(p-1)/2}\equiv(-1)^\mu$, and Euler's criterion finishes it.
\end{proof}

\emph{Example.} Gauss's count for $a=2$, $p=7$: reduce $2,4,6$; those exceeding $\tfrac{7}{2}$ are $4,6$, so $\mu=2$ and $\left(\tfrac{2}{7}\right)=(-1)^2=+1$.

\begin{lemma}[Eisenstein]
For odd $a$ with $p\nmid a$, $\;\left(\frac{a}{p}\right) = (-1)^{E}$ where $E = \sum_{k=1}^{(p-1)/2}\left\lfloor \frac{ka}{p}\right\rfloor$.
\end{lemma}

\begin{proof}
Division with remainder gives $ka = p\left\lfloor \frac{ka}{p}\right\rfloor + (ka \bmod p)$. Summing over $k = 1,\dots,\frac{p-1}{2}$ and writing $S = \sum_{k} k = \frac{p^2-1}{8}$,
$$aS = pE + \sum_i r_i + \sum_j s_j.$$
From the previous proof, $\sum_i (p-r_i) + \sum_j s_j = S$, that is,
$$\mu p - \sum_i r_i + \sum_j s_j = S.$$
Subtracting the second display from the first,
$$(a-1)S = pE - \mu p + 2\sum_i r_i.$$
Now read this modulo 2. Since $a$ is odd, the left side is even; $p$ is odd; and $2\sum r_i$ is even. So $0 \equiv E - \mu \pmod 2$, giving $\mu \equiv E$ and hence $(-1)^\mu = (-1)^E$.
\end{proof}

\emph{Example.} Eisenstein for $a=3$, $p=7$: $\sum_{k=1}^{3}\lfloor 3k/7\rfloor=0+0+1=1$, so $\left(\tfrac{3}{7}\right)=(-1)^1=-1$.

\begin{proof}[Proof of reciprocity]
Let $p \ne q$ be odd primes. By Eisenstein's lemma it suffices to prove the lattice-point identity
$$\sum_{k=1}^{(p-1)/2}\left\lfloor\frac{kq}{p}\right\rfloor \;+\; \sum_{l=1}^{(q-1)/2}\left\lfloor\frac{lp}{q}\right\rfloor \;=\; \frac{p-1}{2}\cdot\frac{q-1}{2},$$
since then $\left(\frac{q}{p}\right)\left(\frac{p}{q}\right) = (-1)^{\text{left side}} = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}$.

Count the lattice points $(x,y)$ with $1\le x\le\frac{p-1}{2}$ and $1\le y\le\frac{q-1}{2}$. There are $\frac{p-1}{2}\cdot\frac{q-1}{2}$ of them. Sort them by the line $py = qx$. No counted point lies on it: $py = qx$ would force $p \mid x$, impossible for $1 \le x < p$.

For fixed $x$, the points below the line are those with $y < \frac{qx}{p}$, and there are $\left\lfloor\frac{qx}{p}\right\rfloor$ of them — this does not overshoot the range, because $x \le \frac{p-1}{2}$ gives $\frac{qx}{p} < \frac{q}{2}$, so $\left\lfloor\frac{qx}{p}\right\rfloor \le \frac{q-1}{2}$. Summing over $x$ counts every point below the line. The identical argument with the roles swapped counts those above. Adding the two gives the total.

\emph{First supplement.} Euler's criterion at $a=-1$ reads $\left(\frac{-1}{p}\right)\equiv(-1)^{(p-1)/2}$, and both sides are $\pm1$ while $p>2$, so they are equal.

\emph{Second supplement.} Apply Gauss's lemma with $a=2$: $\mu$ counts the $k \le \frac{p-1}{2}$ with $2k > \frac{p}{2}$, i.e. $\frac{p}{4} < k \le \frac{p-1}{2}$, so $\mu = \frac{p-1}{2} - \left\lfloor \frac{p}{4}\right\rfloor$. Checking the four cases $p \equiv 1,3,5,7 \pmod 8$ gives $\mu$ even exactly when $p\equiv\pm1\pmod 8$, which is the claim $\left(\frac{2}{p}\right)=(-1)^{(p^2-1)/8}$.
\end{proof}

**The whole proof is one counting argument wearing a disguise.** Gauss's lemma converts a multiplicative question — is $a$ a square? — into a parity count. Eisenstein's lemma converts that count into a sum of floors. And a sum of floors is a count of lattice points under a line, at which point the symmetry between $p$ and $q$ is visible: the same rectangle, cut by the same diagonal, counted from both sides. Gauss found eight proofs; this one, essentially his third, is the one that explains why the theorem is true rather than merely that it is.

What reciprocity *buys* you is an algorithm: combined with multiplicativity of the symbol, reciprocity lets you decide whether $a$ is a residue mod $p$ by a Euclidean-style descent, without testing a single square. That is why olympiad number theory treats it as a basic operation.

Note the first supplement is a Wilson corollary in disguise: $-1$ is a residue mod $p$ exactly when $p\equiv1\pmod4$, which is the fact the Quadratic Residues archetype used to rule out $x^2+y^2 = 3z^2$.

### Lifting the Exponent

Write $v_p(n)$ for the exponent of $p$ in $n$ — the notation of Legendre's formula, earlier in this chapter.

\begin{theorem}[LTE, odd prime]
Let $p$ be an odd prime and let $a,b$ be integers with $p \mid a-b$ but $p\nmid a$ and $p \nmid b$. Then for every positive integer $n$,
$$v_p\left(a^n-b^n\right) = v_p(a-b) + v_p(n).$$
\end{theorem}

\begin{proof}
\emph{Step 1: if $p \nmid n$ then $v_p(a^n-b^n) = v_p(a-b)$.}

Factor $a^n - b^n = (a-b)S$ with $S = a^{n-1}+a^{n-2}b+\cdots+b^{n-1}$, which has $n$ terms. Since $a\equiv b \pmod p$, every term is $\equiv a^{n-1}$, so
$$S \equiv n\,a^{n-1} \pmod p.$$
As $p\nmid n$ and $p \nmid a$, we get $p \nmid S$, so $S$ contributes nothing.

\emph{Step 2: $v_p(a^p-b^p) = v_p(a-b)+1$.}

Write $a = b+d$ with $p \mid d$, and consider $S = \sum_{i=0}^{p-1}a^ib^{p-1-i}$. Expanding $a^i = (b+d)^i$ and discarding terms with $d^2$ (which vanish mod $p^2$, since $p^2\mid d^2$),
$$a^i \equiv b^i + i\,b^{i-1}d \pmod{p^2}.$$
Therefore
$$S \equiv \sum_{i=0}^{p-1}\left(b^i + i\,b^{i-1}d\right)b^{p-1-i} = p\,b^{p-1} + d\,b^{p-2}\sum_{i=0}^{p-1} i = p\,b^{p-1} + d\,b^{p-2}\cdot\frac{p(p-1)}{2} \pmod{p^2}.$$
Because $p$ is \textbf{odd}, $\frac{p-1}{2}$ is an integer, so the second term is $d\,b^{p-2}\,p\cdot\frac{p-1}{2}$, which is divisible by $p\cdot p = p^2$ (as $p \mid d$). Hence
$$S \equiv p\,b^{p-1}\pmod{p^2},$$
and since $p\nmid b$ this gives $v_p(S) = 1$ exactly. So $v_p(a^p-b^p) = v_p(a-b)+1$.

\emph{Step 3: combine.} Write $n = p^{k}m$ with $p \nmid m$, so $v_p(n) = k$. Applying Step 2 $k$ times and Step 1 once,
$$v_p\left(a^n-b^n\right) = v_p(a-b) + k = v_p(a-b)+v_p(n). \qedhere$$
\end{proof}

\emph{Example.} $p=3$: $v_3\!\left(4^3-1^3\right)=v_3(63)=2$, matching $v_3(4-1)+v_3(3)=1+1=2$.

**Step 2 is where $p$ odd is essential**, and it is exactly why the prime 2 is excluded. For $p=2$ the correct statement is different: for odd $a,b$ and even $n$,
$$v_2\left(a^n-b^n\right) = v_2(a-b)+v_2(a+b)+v_2(n) - 1.$$
We state this without proof. **The habit worth taking away is noticing *where* a hypothesis was used** — the $\frac{p-1}{2}$ step — rather than memorizing that "$p=2$ is special."

### Vieta jumping

The flagship technique, and the one that most reliably separates a contest student from an olympiad student. It is descent — the Well-Ordering Principle from this chapter's foundations — dressed in the Algebra chapter's Vieta.

**The shape.** A Diophantine condition is symmetric and quadratic in one variable. Fix the value of the expression; the condition becomes a quadratic whose two roots are both solutions. Take a *minimal* solution, jump to the other root, and derive a smaller one — contradiction, unless the minimal solution is degenerate, which is where the answer lives.

\begin{theorem}
Let $a,b$ be positive integers such that $\dfrac{a^2+b^2}{ab+1}$ is an integer $k$. Then $k$ is a perfect square.
\end{theorem}

\emph{Example.} $(a,b)=(2,8)$ gives $\dfrac{2^2+8^2}{2\cdot 8+1}=\dfrac{68}{17}=4=2^2$, a perfect square as the theorem promises.

This is IMO 1988, Problem 6 — famously the hardest problem on that paper. The statement is given here in my own words; the proof below is the standard one.

\begin{proof}
Fix $k$ and consider all pairs of non-negative integers $(a,b)$ with $a^2+b^2 = k(ab+1)$. Suppose the set is non-empty; by Well-Ordering choose a pair minimizing $a+b$, and label it so that $a \ge b$.

Freeze $b$ and read the equation as a quadratic in the first coordinate:
$$x^2 - (kb)x + \left(b^2-k\right) = 0.$$
One root is $x = a$. Let $a'$ be the other. By Vieta,
$$a + a' = kb \qquad\text{and}\qquad a\,a' = b^2-k.$$

From the first, $a' = kb - a$ is an \textbf{integer}. We show it is also non-negative and that $(a', b)$ is a solution, then that it is smaller — the contradiction.

That $(a',b)$ satisfies the original equation is immediate, since $a'$ is a root of the same quadratic.

\emph{$a' \ge 0$.} Suppose $a' < 0$. Then
$$a'^2 - kba' + b^2 - k \ \ge\ a'^2 + kb + b^2 - k \ >\ 0,$$
using $-kba' \ge kb$ (as $a'\le -1$) and $b^2 \ge 0$, $kb - k \ge 0$ (as $b\ge1$). But $a'$ is a root, so the left side is $0$ — a contradiction. Hence $a' \ge 0$.

\emph{$a' < b$, unless $b$ is already $0$.} If $b \ge 1$, then from $a\,a' = b^2-k$ and $a \ge b$:
$$a' = \frac{b^2-k}{a} \le \frac{b^2-k}{b} < b.$$
So $(a',b)$ is a solution with $a'+b < a+b$, contradicting minimality — \textbf{unless the minimal solution has $b = 0$.}

So the minimal solution is $(a,0)$, and the equation gives $a^2 = k(0+1) = k$. Hence $k = a^2$ is a perfect square. $\qedhere$
\end{proof}

Notice what the descent did. **It never found a solution; it proved that the bottom of the ladder has a special shape, and read the answer off the bottom.** That is the move to internalize, and it is the same move as the infinite descent that killed $x^2+y^2 = 3z^2$ earlier in this chapter.

**Where it applies:** symmetric, quadratic in each variable, integrality. When you see those three together, look for the jump before anything else.

### What this section deliberately omits

Zsygmondy, Hensel lifting, the full theory of Pell equations, $p$-adic valuations beyond LTE, and Dirichlet on primes in arithmetic progressions. Each is a genuine tool and each is the next book.

---

## Answers to Isomorphs
**Prime Factorization, Divisor Count, Divisor Sum.** (1) $2024 = 2^3\cdot 11\cdot 23$; $d = 4\cdot2\cdot2 = 16$; $\sigma = 15\cdot 12\cdot 24 = 4320$. (2) $12 = 2\cdot 2\cdot 3$: candidates $2^5\cdot3 = 96$, $2^3\cdot3^2 = 72$, $2^2\cdot3\cdot5 = 60$, $2^{11}$. Smallest is $60$. (3) $6^6 = 2^63^6$; cube divisors need exponents in $\{0,3,6\}$: $3\cdot3 = 9$. (4) $36$ has $d=9$ divisors; product $= 36^{9/2} = 6^9 = 10077696$. (5) $d(n)$ odd iff $n$ is a square: $1,4,9,\dots,100$ — $10$ values. (6) $d(n)=6$ means exponent pattern $(5)$ or $(2,1)$: $n = p^5$ or $n=p^2q$ with $p,q$ odd distinct primes. (7) $240$ --- exponent patterns for 20. (8) $270$ --- factor $10!$ first. (9) $1170$ --- multiplicative. (10) $25$ --- even exponents only. (11) $4$ --- exponents divisible by 3. (12) $60^6$ --- $n^{d(n)/2}$; $d(60)=12$. (13) $32$ --- $p^3$ or $pq$. (14) $20$ --- search the small cases. (15) $8$ --- pair $d$ with $n/d$. (16) $78$ --- strip the powers of 2. (17) $30$ --- each divisor gives one pair. (18) $15$ --- 720 is not a square, so no fixed point. (19) $45$ --- $p^5$ or $p^2q$, odd. (20) $231$ --- $2^{20}3^{10}$. (21) $25$ --- shift both exponents down by 1. (22) $7$ --- perfect squares. (23) $2047$ --- geometric series $2^{11}-1$. (24) $6$ --- squares of primes. (25) $23$ --- $2024=2^3\cdot11\cdot23$. (26) $105$ --- count then subtract the common ones. (27) $144$ --- $15=3\cdot5$: shape $p^2q^4$, smallest $2^4\cdot3^2$. (28) $12$ --- even exponents only: $\{0,2,4\}\times\{0,2\}\times\{0,2\}$. (29) $1008$ --- such divisors are $6\times(\text{divisors of }60)$, so sum $=6\sigma(60)$. (30) $60$ --- $60=2^2\cdot3\cdot5$ has $(2{+}1)(1{+}1)(1{+}1)=12$ divisors. (31) $9$ --- only perfect squares $1,4,\dots,81$.

**GCD, LCM, and the Euclidean Algorithm.** (1) $4321 = 3\cdot1234+619$; $1234 = 1\cdot619+615$; $619 = 1\cdot615+4$; $615 = 153\cdot4+3$; $4 = 1\cdot3+1$; $3 = 3\cdot1$. $\gcd = 1$. (2) Back-substitute: $21 = 462 - 3\cdot147$ and $147 = 1071-2\cdot462$, so $21 = 462 - 3(1071-2\cdot462) = 7\cdot462 - 3\cdot 1071$. So $x=-3, y=7$. (3) $n\equiv-2$, so $n^2+n+1 \equiv 4-2+1 = 3$; $\gcd = \gcd(3, n+2)$, which is 3 if $3\mid n+2$, else 1. (4) $\mathrm{lcm} = 3456/12 = 288$. (5) $\mathrm{lcm}(12,18)=36$ seconds. (6) $\gcd(a,a+2) = \gcd(a,2)$, so 2 if $a$ even, 1 if $a$ odd. (7) $2$ --- Euclid. (8) $924$ --- $ab/\gcd$. (9) $4$ --- work prime by prime. (10) $n+1$ --- $n^2+3n+2=(n+1)(n+2)$. (11) $23$ --- write $a=5a'$. (12) $63$ --- $\gcd(2^m-1,2^n-1)=2^{\gcd(m,n)}-1$. (13) $x=3,\ y=-10$ --- extended Euclid. (14) $13$ --- Bezout: the gcd. (15) $8$ --- $\gcd(F_m,F_n)=F_{\gcd(m,n)}=F_6=8$. (16) $40$ --- $\varphi(100)=40$. (17) $2520$ --- highest prime powers below 10. (18) $180$ --- $\gcd\cdot\operatorname{lcm}=ab$. (19) $3486784400$ --- $3^{\gcd(100,60)}-1=3^{20}-1$. (20) $255$ --- count directly. (21) $35$ --- prime by prime: $\max$ conditions. (22) $2\text{ if }n\text{ even},\ 1\text{ if }n\text{ odd}$ --- any common divisor divides the difference 2. (23) $3$ --- $2024=2^3\cdot11\cdot23$. (24) $12$ --- write $a=7a'$, $b=7b'$, $a'+b'=13$. (25) $272160$ --- max of exponents. (26) $20$ --- $d(\gcd)$. (27) $4095$ --- $\gcd(2^a-1,2^b-1)=2^{\gcd(a,b)}-1$; $\gcd(60,48)=12$. (28) $4$ --- $210/6=35=5\cdot7$: two prime slots, $2^2$ ways. (29) $1$ --- $n^2+1=(n+1)(n-1)+2$, so $\gcd=\gcd(n+1,2)=1$ when $n$ even. (30) $5$ --- $\gcd(F_a,F_b)=F_{\gcd(a,b)}=F_5=5$. (31) $27720$ --- introduce the new prime $11$; $12=2^2\cdot3$ adds nothing.

**Modular Arithmetic.** (1) $3^6\equiv1\pmod 7$; $2026 = 6\cdot337+4$; $3^4 = 81\equiv 4$. (2) $1000 = 7\cdot142+6$; six days past Tuesday is Monday. (3) $7^4 = 2401\equiv 1\pmod{100}$, so order 4; $2026\equiv 2\pmod 4$; $7^2 = 49$. (4) $\gcd(6,10)=2 \mid 4$, so solutions exist; divide: $3x\equiv2\pmod5 \Rightarrow x\equiv 4\pmod 5$; so $x\equiv 4, 9 \pmod{10}$ — **two** solutions mod 10. (5) Cubes mod 9: $0,1,8,0,1,8,0,1,8$ for $n=0..8$, i.e. $\{0,1,-1\}$. (6) $17\cdot 38 = 646 = 15\cdot43+1$, so $17^{-1}\equiv 38 \pmod{43}$. (7) $2$ --- order of 2 mod 7 is 3. (8) $1$ --- mod 100. (9) $3$ --- $k!\equiv0$ for $k\ge5$. (10) $5$ --- multiply by $5^{-1}=9$. (11) $81$ --- order of 3 mod 100 is 20. (12) $1$ --- digit sum reduces the base. (13) $[1, 5, 7, 11, 13, 17, 19, 23]$ --- 8 solutions -- more than the naive $\pm1$. (14) $4$ --- $10\equiv3$. (15) $3$ --- tower: reduce the exponent mod 4. (16) $[4, 9]$ --- $\gcd(6,10)=2\mid4$: two solutions. (17) $9$ --- $2\cdot9=18\equiv1$. (18) $4$ --- reduce base, then Fermat. (19) $12$ --- order of 5 mod 13 is 4. (20) $7$ --- check mod 2, 3, 5 separately. (21) $2$ --- both have order 4. (22) $[0, 1, 8]$ --- cube map mod 9. (23) $8$ --- digit sum $=2024$. (24) $0$ --- inconsistent: no solution. (25) $1$ --- $9\equiv1$. (26) $58$ --- CRT -- confusable with that archetype. (27) $9$ --- $\mathrm{ord}_{13}(7)=12$; $100\equiv4$. (28) $1$ --- $\mathrm{ord}_{100}(3)=20$; $1000\equiv0$. (29) $64$ --- $2^n\bmod100$ has period $20$ for $n\ge2$. (30) $26$ --- Wilson: $52!\equiv-1$; divide by $52\cdot51\equiv(-1)(-2)$. (31) $9$ --- $k!\equiv0\pmod{12}$ for $k\ge4$; only $1!+2!+3!=9$ survives.

**Cyclicity of Powers.** (1) $3^{2026}$: $2026\equiv2\pmod4$, cycle $(3,9,7,1)$ gives 9. $7^{2026}$: gives 9. Sum $18$, units digit $8$. (2) Cycle of 4 is $(4,6)$, length 2; $2026$ even, so second entry: $6$. (3) $2^{100}$: $100\equiv0\pmod4$, 4th entry of $(2,4,8,6)$ is 6. $3^{100}$: 4th of $(3,9,7,1)$ is 1. $7^{100}$: 4th of $(7,9,3,1)$ is 1. Sum $8$. (4) $7^7$: $7\equiv3\pmod4$, so we need $7^{(7^7 \bmod 4)}$; $7\equiv3\equiv-1\pmod 4$ so $7^7\equiv-1\equiv3\pmod4$; third entry of $(7,9,3,1)$ is $3$. (5) $1+4+7+6+5+6+3+6+9+0 = 47$, units digit $7$. (6) $1$ --- cycle 3,9,7,1 of length 4. (7) $1$ --- cycle length 4. (8) $8$ --- add the cycles. (9) $1$ --- order of 3 mod 100 is 20. (10) $12$ --- $2^{12}\equiv1$; the order divides 12. (11) $6$ --- base $\equiv4$; cycle 4,6. (12) $n\equiv3\pmod4$ --- cycle 2,4,8,6. (13) $9$ --- 9 has cycle length 2; $9^9$ is odd. (14) $6$ --- 3 is a primitive root mod 7. (15) $3$ --- base $\equiv3$. (16) $1$ --- order 4 mod 100. (17) $7$ --- each term's own cycle. (18) $8$ --- order of 2 mod 17. (19) $6$ --- 6 is idempotent. (20) $6$ --- cycle 4,6; $4^4$ is even. (21) $6$ --- cycle 8,4,2,6. (22) $6$ --- $1/7$ has a 6-digit repeat. (23) $1$ --- binomial: $(10+1)^{100}$. (24) $0$ --- sum over the cycle. (25) $2$ --- $5^2=25\equiv1$. (26) $3$ --- units cycle length $4$; $7^7\equiv3\pmod4$. (27) $3$ --- $2^{2026}$ ends in $4$, $3^{2026}$ ends in $9$. (28) $3$ --- cycle of $3$: $13^{13}\equiv1\pmod4$. (29) $3$ --- $k!$ ends in $0$ for $k\ge5$; $1!+2!+3!+4!=33$. (30) $49$ --- $\mathrm{ord}_{100}(7)=4$; $2026\equiv2$.

**Divisibility Rules and Digit Sums.** (1) $44 = 4\cdot11$. Div by 4: $\overline{6B}$, $60+B\equiv0\pmod4 \Rightarrow B\in\{0,4,8\}$. Div by 11: $5-A+6-B\equiv0\pmod{11}\Rightarrow A+B\equiv0\pmod{11}$. $B=0\Rightarrow A=0$; $B=4\Rightarrow A=7$; $B=8\Rightarrow A=3$. Numbers: $5060, 5764, 5368$. (2) $1+d+2+d+3 = 6+2d\equiv0\pmod9 \Rightarrow 2d\equiv3\pmod 9\Rightarrow d\equiv 6\pmod 9$, so $d=6$. (3) $\overline{abcabc} = \overline{abc}\cdot 1001 = \overline{abc}\cdot 7\cdot11\cdot13$. (4) Digit sum must be $\ge9$ and divisible by 9, so nine 1's: $111111111$. (5) $\overline{ab}-\overline{ba} = (10a+b)-(10b+a) = 9(a-b)$. (6) $10^2 \equiv -1 \pmod{101}$, so group digits in pairs from the right and alternate signs. (7) $6$ --- digit sum $12+d\equiv0\pmod9$. (8) $3$ --- $\overline{dddd}$ has digit sum $4d$. (9) $12222$ --- digit sum must reach 9. (10) $5$ --- only the last two digits matter. (11) $7$ --- digit sum $700\equiv7$. (12) $81$ --- alternating sum rule. (13) $[1]$ --- alternating sum $2-d+3-4$. (14) $900$ --- one hundred 9s. (15) $333333$ --- $333333=3\cdot111111$ and $7\mid111111$. (16) $90$ --- \emph{every} one: $\overline{abba}$ has alternating sum 0. (17) $19$ --- count directly. (18) $0$ --- digit sum 45. (19) $9936$ --- $\operatorname{lcm}(8,9)=72$. (20) $180$ --- 5 has \emph{no} digit-sum rule --- count instead. (21) $[1, 8]$ --- 7 has no simple rule: test each. (22) $1111111110$ --- must end in 0 (for 5) and have digit sum 9. (23) $396$ --- $99(5-1)=396$. (24) $23$ --- Harshad numbers. (25) $44$ --- $44$: alternating sum 0. (26) $8$ --- digit sum determines the residue. (27) $0$ --- digit sum $18+d\equiv0\pmod9$. (28) $4$ --- need $12+d\equiv0\pmod3$. (29) $1$ --- digit sum $=2026$. (30) $111111111$ --- digit sum divisible by $9$ needs nine $1$s. (31) $1001$ --- $\overline{abcabc}=\overline{abc}\cdot1001$.

**The Chinese Remainder Theorem.** (1) $x=3+7k$; $3+7k\equiv2\pmod5\Rightarrow 2k\equiv4\Rightarrow k\equiv2\pmod5$; $x=17+35j$; $17+35j\equiv1\pmod4 \Rightarrow 1+3j\equiv1\Rightarrow j\equiv0\pmod4$. $x=17$. (2) Both say $\equiv3$, so $x\equiv3\pmod{\mathrm{lcm}(4,15)=60}$: $x=3$. (3) $\gcd(6,9)=3$; first gives $x\equiv2\pmod3$, second gives $x\equiv2\pmod3$ — consistent. $x=2+6k$; $2+6k\equiv5\pmod9\Rightarrow 6k\equiv3\pmod 9\Rightarrow 2k\equiv1\pmod3\Rightarrow k\equiv2\pmod3$; $x = 14+18j$, so $x\equiv14\pmod{18}$. (4) Formula: $360(1-\frac{1}{2})(1-\frac{1}{3})(1-\frac{1}{5}) = 96$. CRT: $\varphi(8)\varphi(9)\varphi(5) = 4\cdot6\cdot4 = 96$ \checkmark (5) Note $x\equiv-2$ mod 3, 4, and 5, so $x\equiv-2\equiv58\pmod{60}$. (6) $23$ --- CRT on coprime moduli. (7) $17$ --- modulus $140$. (8) $13$ --- one class mod 77. (9) $1$ --- moduli \emph{not} coprime but consistent: $n\equiv1\pmod{60}$. (10) $19$ --- $\gcd(6,15)=3$ and $1\equiv4\pmod3$, so solvable. (11) $0$ --- $\gcd=3$ but $1\not\equiv2\pmod3$; coprimality is sufficient, not necessary. (12) $640$ --- modulus 792. (13) $119$ --- $n\equiv-1\pmod{60}$ and $7\mid n$. (14) $0$ --- $\gcd(12,18)=6$, but $5\equiv5$ and $7\equiv1$ mod 6 --- inconsistent, so none. (15) $9$ --- one class mod 60. (16) $52$ --- $3\cdot5\cdot7=105$. (17) $27$ --- $4\cdot25=100$. (18) $4$ --- $\pm1$ mod 5 and mod 7: four roots. (19) $8$ --- $2^3=8$: one sign per prime. (20) $355$ --- modulus 900. (21) $24$ --- invert the coefficients, then CRT. (22) $34$ --- $n\equiv1\pmod{30}$. (23) $57$ --- modulus 77. (24) $[0]$ --- $\operatorname{lcm}=60$. (25) $419$ --- $n\equiv-1\pmod{420}$. (26) $23$ --- CRT gives a unique class mod $105$. (27) $27$ --- one class mod $36$. (28) $36$ --- $x\equiv1\pmod{35}$; the square $36$. (29) $\text{impossible}$ --- reducing mod $5$ gives $3$ vs $2$: inconsistent. (30) $8$ --- $105=3\cdot5\cdot7$; $2^3$ combinations.

**Fermat, Euler, and Order.** (1) $\mathrm{ord}_{11}(2) = 10$; $2026\equiv6\pmod{10}$; $2^6 = 64\equiv9$. (2) $\mathrm{ord}_7(2)=3\mid6$; $\mathrm{ord}_{11}(2)=10\mid10$; $\mathrm{ord}_{13}(2)=12\mid12$. (3) $\varphi(100)=40$; $\mathrm{ord}_{100}(7)=4$; $2026\equiv2\pmod4$; $7^2=49$. (4) $a^i\equiv a^j$ with $i\ge j$ iff $a^{i-j}\equiv1$ (cancel $a^j$, legal since $\gcd(a,p)=1$) iff $d \mid i-j$. (5) $\varphi(125)=100$, so $2^{100}\equiv1\pmod{125}$. (6) For each $p \in\{2,3,5,7,13\}$, $(p-1) \mid 12$; so $n^{13}\equiv n$ mod each, hence mod their product. (7) $1$ --- Fermat: 101 is prime. (8) $4$ --- $3^6\equiv1$; $1000\equiv4\pmod6$. (9) $1$ --- $\varphi(100)=40$. (10) $5$ --- $2^5=32\equiv1$. (11) $4$ --- $5^{10}\equiv1$. (12) $96$ --- $360=2^3 3^2 5$. (13) $1$ --- Fermat. (14) $91$ --- $\varphi(125)=100$. (15) $6$ --- 6-digit repeat. (16) $481$ --- $\varphi(1000)=400$. (17) $[2, 3, 5, 7, 13]$ --- $2730=2\cdot3\cdot5\cdot7\cdot13$; each $p-1\mid12$. (18) $54$ --- $p^k-p^{k-1}$. (19) $n prime$ --- only primes. (20) $11$ --- order divides 22. (21) $1$ --- $6\equiv-1$. (22) $16$ --- $\varphi(100)=40$, $\varphi(40)=16$. (23) $51$ --- $a^{-1}\equiv a^{p-2}$. (24) $20$ --- divides $\varphi(100)=40$. (25) $3$ --- $d/\gcd(d,2)=d$ when $d$ odd. (26) $9$ --- $11^{12}\equiv1$. (27) $5$ --- $10^5=100000\equiv1\pmod{41}$. (28) $4$ --- $\mathrm{ord}_7(3)=6$; $2026\equiv4$. (29) $20$ --- $\mathrm{ord}_{25}(2)\mid\varphi(25)=20$, and equals $20$. (30) $13$ --- $7\cdot13=91\equiv1\pmod{30}$. (31) $1$ --- $\varphi(50)=20$, $100\equiv0$.

**Base Representation.** (1) Base-8 3-digit numbers span $[64,511]$; intersect with $[100,999]$: $[100,511]$, giving $412$. (2) $1011011_2 = 91$; in base 8, group bits in threes from the right: $001\,011\,011 = 133_8$. Grouping works because $8=2^3$, so three binary digits carry exactly one octal digit. (3) $121_b = b^2+2b+1 = (b+1)^2$ for every $b>2$. (4) $2^{100}$: $\lfloor 100\log_{10}2\rfloor+1 = \lfloor 30.103\rfloor+1 = 31$. (5) $100 = 10201_3$ (since $81+18+1 = 81+2\cdot9+1$). (6) $3^2 = 9 \equiv 1 \pmod 8$, so group base-3 digits in pairs from the right and sum. (7) $5621$ --- repeated division. (8) $45$ --- place values. (9) $101$ --- $101$ digits. (10) $6$ --- three digits means $b^2 \le 100 < b^3$, i.e.\ $b \in \{5,6,7,8,9,10\}$. (11) $7$ --- $3b+4=25$. (12) $7$ --- popcount. (13) $(b+1)^2$ --- $b^2+2b+1$. (14) $100$ --- leading digit nonzero. (15) $264$ --- $2\cdot125+0+2\cdot5+4$. (16) $31$ --- $31$. (17) $8$ --- $(b+2)^2=100$. (18) $10$ --- all ones. (19) $0.1_3$ --- exact in base 3. (20) $7$ --- repeated division. (21) $777$ --- $777_8$. (22) $9$ --- $b^2$ always. (23) $8$ --- $2024\bmod9$. (24) $5$ --- $4^4=256\le1000<1024$. (25) $22$ --- $10+12$. (26) $7$ --- $b^3\le2024<b^4$. (27) $31$ --- $\lfloor100\cdot0.30103\rfloor+1$. (28) $5623_7$ --- repeated division by $7$. (29) $8$ --- $b^2+4b+4=(b+2)^2=100$. (30) $10$ --- $2^{10}-1$ is ten $1$s. (31) $728$ --- search.

**Linear Diophantine Equations.** (1) Mod 5: $9y\equiv200\Rightarrow4y\equiv0\Rightarrow y\equiv0\pmod5$; $y\in\{5,10,15,20\}$ with $9y<200$: $4$ pairs. (2) Mod 3: $5y\equiv100 \Rightarrow 2y\equiv1\pmod3\Rightarrow y\equiv2\pmod3$; $y\in\{2,5,8,11,14,17,20\}$ with $5y\le100$: $7$ solutions. (3) $\gcd(14,21)=7\mid35$; divide: $2x+3y=5$; one solution $(1,1)$; general $x=1+3t$, $y=1-2t$. (4) $5\cdot8-5-8 = 27$. (5) $7\cdot11-7-11 = 59$. (6) The parametrization gives infinitely many integer solutions; positivity forces $-x_0g/b \le t \le y_0g/a$, a bounded range. (7) $6$ --- step by 5 in $x$. (8) $1$ --- check residues. (9) $x=2+3t,\ y=1-2t$ --- divide by 3 first. (10) $0$ --- $\gcd(6,9)=3\nmid20$. (11) $5$ --- count directly. (12) $23$ --- Chicken McNugget: $5\cdot7-5-7=23$. (13) $23$ --- $4\cdot9-4-9=23$. (14) $16$ --- step 3 in $x$. (15) $6$ --- extended Euclid. (16) $14$ --- pivot on $z$. (17) $[(1, 3), (4, 1)]$ --- divide by 2. (18) $29$ --- pivot on quarters. (19) $5$ --- count. (20) $x=3,\ y=-4$ --- $69-68=1$. (21) $6$ --- pivot on $z$. (22) $29$ --- three coins: no simple formula. (23) $7$ --- count directly. (24) $x=6,\ y=-5$ --- $66-65=1$. (25) $1$ --- check residues mod 5. (26) $15$ --- multiples of 3 only, and not all. (27) $3$ --- $y$ must be a multiple of $5$. (28) $59$ --- Frobenius $7\cdot11-7-11$. (29) $30$ --- $6\cdot5=10\cdot3=15\cdot2$. (30) $12$ --- $\frac{(4-1)(9-1)}{2}$. (31) $0$ --- only $(3,-1)$ fails positivity; enumerate.

**Simon's Favorite Factoring Trick.** (1) $d(144) = d(2^43^2) = 5\cdot3 = 15$. (2) $(x-3)(y-2)=6$; $x\ge1,y\ge1$ with positive product: $x-3\in\{1,2,3,6\}$ gives $(4,8),(5,5),(6,4),(9,3)$; also negative factor pairs give $x-3=-1,y-2=-6$: $(2,-4)$ rejected. Four solutions. (3) $(a+1)(b+2) = 102$; $a\ge1\Rightarrow a+1\ge2$; $b\ge1\Rightarrow b+2\ge3$. $102 = 2\cdot3\cdot17$, $d=8$; so check each divisor $u$ of 102 against the requirement $v = 102/u \ge 3$: $u=1(v=102)$✗, $2(51)$✓, $3(34)$✓, $6(17)$✓, $17(6)$✓, $34(3)$✓, $51(2)$✗, $102(1)$✗. Five survive, so $5$. (4) $n^2+3 = (n+5)(n-5)+28$, so $n+5 \mid 28$; $n+5\in\{7,14,28\}$ gives $n\in\{2,9,23\}$. (5) $d(p^2) = 3$. (6) $(x-y)(x+y)=60$; same parity needed, both even: $(x-y,x+y) \in \{(2,30),(6,10)\}$ giving $(16,14),(8,2)$. (7) $10$ --- $(x+1)(y+1)=72$. (8) $1$ --- $(x+2)(y-3)=4$. (9) $15$ --- $(x-12)(y-12)=144$. (10) $3$ --- $(x-1)(y-1)=4$. (11) $15$ --- $(x-20)(y-20)=400$; $d(400)=15$. (12) $0$ --- $(a+3)(b+2)=106$. (13) $6$ --- $(x-y)^2+(x-1)^2+(y-1)^2=2$. (14) $0$ --- multiply by 2: $(2x+1)(2y+1)=83$. (15) $3$ --- $(x-5)(y-5)=25$. (16) $3$ --- $(m-2)(n-2)=4$. (17) $4$ --- $(x-3)(y-2)=6$. (18) $0$ --- multiply by 3: $(3x+1)(3y+1)=151$, prime. (19) $3$ --- $(x-y)(x+y)=45$, same parity. (20) $4$ --- same parity: both even. (21) $6$ --- $(x+2)(y+2)=48$. (22) $6$ --- $(a-3)(b-6)=18$. (23) $4$ --- $x(x+y)=30$. (24) $6$ --- $(x-1)(y-1)=12$. (25) $2$ --- parity constraint kills the odd factorisations. (26) $0$ --- divide by 2, then SFFT. (27) $15$ --- $(x-12)(y-12)=144$. (28) $4$ --- $(x-3)(y-2)=6$. (29) $8$ --- $(x+1)(y+1)=55$; count signed divisor pairs. (30) $2$ --- $(n-m)(n+m)=60$, same parity factors. (31) $15$ --- $(x-20)(y-20)=400$.

**Legendre's Formula.** (1) $100+20+4+0 = 124$. (2) $33+11+3+1 = 48$. (3) $6 = 2\cdot3$; $v_2(50!) = 47$, $v_3(50!) = 16+5+1 = 22$; $k = \min(47,22) = 22$. (4) $6=2\cdot3$: $v_2(50!)=47$, $v_3(50!)=22$; $k=22$. (5) $1000 = 1111101000_2$, $s_2 = 6$; $v_2(1000!) = 1000-6 = 994$. (6) $v_5(200!) = 40+8+1 = 49$; $v_5(100!) = 24$; $49 - 2\cdot24 = 1$. (7) $97$ --- $\sum\lfloor100/2^k\rfloor$. (8) $24$ --- count 5s. (9) $503$ --- $\sum\lfloor2024/5^k\rfloor$. (10) $22$ --- $16+5+1$. (11) $164$ --- Legendre. (12) $48$ --- $12=2^2\cdot3$. (13) $0$ --- Legendre on the quotient. (14) $1$ --- Kummer: carries in base 5. (15) $14$ --- $6=2\cdot3$; 3 is the binding constraint. (16) $24$ --- additive. (17) $1$ --- Kummer: carries in base 2. (18) $25$ --- note some counts are skipped. (19) $5$ --- a run of consecutive $n$. (20) $[5]$ --- $5,11,17,23,\dots$ are skipped. (21) $249$ --- 5s are scarcer than 2s. (22) $49$ --- Legendre. (23) $3$ --- Kummer. (24) $1$ --- Kummer in base 3. (25) $31$ --- $25+5+1$. (26) $24$ --- $15=3\cdot5$; 5 binds. (27) $62$ --- $\lfloor250/5\rfloor+\lfloor250/25\rfloor+\lfloor250/125\rfloor$. (28) $32$ --- $\lfloor200/7\rfloor+\lfloor200/49\rfloor+\lfloor200/343\rfloor$. (29) $505$ --- $\sum\lfloor2026/5^i\rfloor$. (30) $3$ --- $v_2(100!)-2v_2(50!)$ (Kummer: carries adding $50+50$ in base $2$). (31) $164$ --- $\lfloor1000/7\rfloor+\lfloor1000/49\rfloor+\lfloor1000/343\rfloor$.

**Quadratic Residues and Modular Obstructions.** (1) Mod 4: $x^2+y^2 \equiv 3z^2$. If $z$ odd, RHS $\equiv3$, impossible since LHS $\in\{0,1,2\}$. So $z$ even, forcing $x^2+y^2\equiv0\pmod4$, so $x,y$ both even. Divide all by 2 and repeat — infinite descent, so only $x=y=z=0$. (2) $500 = 2^25^3$; odd exponent on 5, so $k=5$. (3) $72 = 2^33^2$; need exponents $\equiv0\pmod3$: multiply by $3$, so $k=3$. (4) $n^2 \equiv 0,1 \pmod 4$, so $n^2+2\equiv 2,3$ — never 0. (5) Squares mod 10 are $\{0,1,4,5,6,9\}$; 2,3,7,8 are absent. (6) $2^3+1 = 9 = 3^2$ — a counterexample at $n=3$. (The claim is true for all other $n\ge1$; this is Catalan's conjecture territory.) (7) $1$ --- $3^2=2$; yes. (8) $6$ --- $(p-1)/2=6$. (9) $4$ --- squares are $0,1$ mod 4. (10) $[0, 1, 0, 1]$ --- only 0 and 1. (11) $[1, 3, 4, 5, 9]$ --- 5 residues. (12) $0$ --- check mod 4: $2024\equiv0$. (13) $9$ --- cubes are $0,\pm1$ mod 9. (14) $-1$ --- Euler's criterion or reciprocity. (15) $-1$ --- both $\equiv3\pmod4$: a sign flip. (16) $[1, -1]$ --- $p\equiv1\pmod4$. (17) $3$ --- $y^2\equiv2\pmod3$ is impossible. (18) $4$ --- CRT: 2 per prime. (19) $1$ --- multiplicativity: $\left(\frac{2}{13}\right)\left(\frac{5}{13}\right)$. (20) $[3, 4]$ --- $\pm3$. (21) $[0, 1, 4, 2, 2, 4, 1]$ --- $-1$ is not a QR mod 7 since $7\equiv3\pmod4$. (22) $[1, -1]$ --- $(-1)^{(p^2-1)/8}$. (23) $11$ --- $(p-1)/2=11$. (24) $8$ --- $7\equiv7\pmod8$ is not a sum of three squares. (25) $1$ --- reciprocity: $5\equiv1\pmod4$. (26) $[2, 4, 1]$ --- $2^n$ cycles $2,4,1$; never 6. (27) $\text{No}$ --- $2023\equiv3\pmod4$; a sum of two squares is never $3\bmod4$. (28) $6$ --- $\frac{p-1}{2}$. (29) $\{0,1,4\}$ --- odd$^2\equiv1$, even$^2\equiv0$ or $4$. (30) $-1$ --- Euler: $7^5\bmod11$. (31) $\text{No}$ --- $-1$ is not a QR mod $7$ (as $7\equiv3\pmod4$).

**Fractions, Terminating Decimals, Lowest Terms.** (1) $2025 = 3^45^2$; $\varphi = 2025\cdot\frac{2}{3}\cdot\frac{4}{5} = 1080$. (2) $\mathrm{ord}_{17}(10) = 16$. (3) $n$ whose only primes are 2 and 5: $1,2,4,5,8,10,16,20$. (4) $\frac{123}{999} = \frac{41}{333}$. (5) $\varphi(1000) = 1000\cdot\frac{1}{2}\cdot\frac{4}{5} = 400$. (6) Need $n \mid 999 = 3^3\cdot37$ but $n\nmid 9$; smallest such is $27$ ($\mathrm{ord}_{27}(10)=3$ since $10^3 = 1000 = 37\cdot27+1$). (7) $15$ --- denominators $2^a5^b$. (8) $6$ --- $\operatorname{ord}_7(10)=6$. (9) $6$ --- 6. (10) $4/11$ --- $\frac{36}{99}=\frac{4}{11}$. (11) $1/6$ --- $\frac{16-1}{90}$. (12) $3$ --- $\operatorname{ord}_{27}(10)=3$. (13) $11$ --- $n\mid9\cdot2^a5^b$. (14) $7$ --- 7. (15) $8$ --- reduce first. (16) $1/7$ --- $\frac{1}{7}$. (17) $8$ --- period 6; $100\equiv4\pmod6$, and the 4th digit of $142857$ is 8. (18) $8$ --- $\varphi(15)=8$. (19) $4$ --- $\operatorname{ord}_{101}(10)=4$. (20) $7/3$ --- $2+\frac{3}{9}$. (21) $40$ --- $\gcd(n,10)=1$. (22) $27$ --- 27. (23) $8$ --- $1,2,4,5,8,10,16,20$. (24) $1$ --- exactly 1. (25) $3$ --- 3. (26) $19$ --- $n\mid 99\cdot2^a5^b$. (27) $8$ --- denominators built only from $2,5$. (28) $6$ --- $\mathrm{ord}_7(10)=6$. (29) $1012$ --- $\varphi(2026)$. (30) $7$ --- $1/13=0.\overline{076923}$ (period $6$); $50\equiv2\pmod6$ gives the 2nd digit. (31) $2$ --- only $8$ and $40$.

**Consecutive Integers and Guaranteed Divisibility.** (1) $(n-1)n(n+1)(n^2+1)$ gives 6; Fermat gives $5\mid n^5-n$; coprime, so 30. (2) $5! = 120$; and $n=1$ gives $1\cdot2\cdot3\cdot4\cdot5 = 120$, so exactly $120$. (3) $n^3+5n = (n^3-n)+6n$; the first is divisible by 6, the second obviously. (4) $2k(2k+2)(2k+4) = 8k(k+1)(k+2)$, and $6 \mid k(k+1)(k+2)$, so $48 \mid$ the product. (5) $\binom{2n}{n} = \frac{2n}{n}\binom{2n-1}{n-1} = 2\binom{2n-1}{n-1}$. (6) $42 = 2\cdot3\cdot7$ and $(p-1)\mid6$ for each; Fermat gives $n^7\equiv n$ mod each. (7) $6$ --- $3!$. (8) $24$ --- $4!$. (9) $6$ --- $(n-1)n(n+1)$. (10) $30$ --- $2,3,5$ all divide it. (11) $2$ --- consecutive integers. (12) $6$ --- $6\mid$ the sum-of-squares formula. (13) $120$ --- $5!$. (14) $42$ --- $2\cdot3\cdot7$; Fermat at each. (15) $8$ --- $2k(2k+2)=4k(k+1)$. (16) $6$ --- $n(n+1)(n+2)$. (17) $3$ --- pigeonhole on residues. (18) $6$ --- $(n-1)n(n+1)$ sits inside it. (19) $9$ --- induction, or binomial on $4=1+3$. (20) $12$ --- $n^2(n-1)(n+1)$. (21) $3$ --- $3(n+1)$. (22) $\text{No}$ --- the sum is $4n+6\equiv2\pmod4$, never divisible by 4. (23) $12$ --- test small $n$. (24) $6$ --- $n^3-n+6n$. (25) $3$ --- three odd numbers in arithmetic progression: one is divisible by 3. (26) $3$ --- $2\equiv-1\pmod3$. (27) $210$ --- $4!=24$ always divides a product of $4$ consecutive integers. (28) $6$ --- three consecutive integers. (29) $30$ --- $2,3,5$ each divide by Fermat. (30) $720$ --- $6!=720$. (31) $42$ --- primes $p$ with $(p-1)\mid6$: $2,3,7$.

**Telescoping and Digit Manipulation.** (1) $1-\frac{1}{21} = \frac{20}{21}$. (2) $k=3$, so three terms survive each end: $\frac{1}{3}\left(1+\frac{1}{2}+\frac{1}{3}-\frac{1}{11}-\frac{1}{12}-\frac{1}{13}\right) = \frac{905}{1716}$. (3) $45\cdot4\cdot1000 = 180000$. (4) $\prod_{n=2}^{50}\frac{(n-1)(n+1)}{n^2} = \frac{1}{50}\cdot\frac{51}{2} = \frac{51}{100}$. (5) Each term rationalizes to $\sqrt{n+1}-\sqrt{n}$; telescopes to $\sqrt{100}-1 = 9$. (6) Telescopes to $1 - \frac{1}{(N+1)!}$. (7) $99/100$ --- $\frac{1}{n}-\frac{1}{n+1}$. (8) $3875/5304$ --- $\frac{1}{2}(\frac{1}{n}-\frac{1}{n+2})$. (9) $1/100$ --- $\prod\frac{n-1}{n}$. (10) $51/100$ --- $\frac{(n-1)(n+1)}{n\cdot n}$. (11) $\sqrt{21}-1$ --- rationalise: $\sqrt{n+1}-\sqrt{n}$. (12) $2$ --- $\log100=2$. (13) $495/1984$ --- partial fractions. (14) $50/101$ --- $\frac{1}{2}(\frac{1}{2k-1}-\frac{1}{2k+1})$. (15) $1/11$ --- telescopes. (16) $100/101$ --- definition of telescoping. (17) $39916799$ --- $k\cdot k!=(k+1)!-k!$. (18) $7$ --- $\sqrt{64}-1$. (19) $21/40$ --- $\frac{21}{40}$. (20) $1680/1681$ --- $\frac{1}{n^2}-\frac{1}{(n+1)^2}$. (21) $24/25$ --- $1-\frac{1}{25}$. (22) $99$ --- $100\cdot\frac{99}{100}$. (23) $30/31$ --- telescopes to $1-\frac{1}{31}$. (24) $35/36$ --- $1-\frac{1}{36}$. (25) $\log_2 10$ --- telescopes to $\log_2 10$. (26) $2$ --- $\sqrt{9}-1=2$. (27) $\frac{99}{100}$ --- $1-\frac{1}{100}$. (28) $\frac{3875}{5304}$ --- $\frac{1}{2}(1+\frac{1}{2}-\frac{1}{51}-\frac{1}{52})$. (29) $-1 + \sqrt{2026}$ --- rationalize to $\sqrt{n+1}-\sqrt{n}$; telescopes. (30) $900$ --- each digit position averages $4.5$ over $10$ values. (31) $\frac{101}{200}$ --- $\frac{(n-1)(n+1)}{n^2}$ telescopes.