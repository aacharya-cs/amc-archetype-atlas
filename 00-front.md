---
title: "The AMC Archetype Atlas"
subtitle: "A Finite Catalogue of the Patterns That Actually Appear"
author: "Ayan Acharya"
date: "2026"
documentclass: book
classoption: [11pt, openany]
geometry: margin=1in
toc: true
toc-depth: 1
numbersections: true
---

# How To Use This Book {-}

## The thesis {-}

The AMC is finite.

That claim sounds like marketing, but it is close to literally true for problems 1–20. The Mathematical Association of America writes each contest against a fixed syllabus and a fixed 75-minute, 25-question budget, and those two constraints jointly force the problems into a bounded space of recurring structures.

For the **AMC 10** the syllabus is elementary algebra, plane geometry, elementary number theory, and elementary probability, with trigonometry and advanced algebra explicitly excluded. The first four chapters name **71** archetypes covering it.

The **AMC 12** keeps every one of those and adds two bodies of material: trigonometry and complex numbers. Those are the last two chapters and **14** further archetypes, bringing the book to **85**. That is nearly the whole of the difference between the two contests — the Counting and Number Theory chapters need no upgrade at all, and the Algebra and Geometry chapters need only a handful of extensions, which are marked where they occur.

The claim weakens as you move to problems 21–25, which are deliberately engineered to *combine* archetypes in unfamiliar ways, or occasionally to require a genuinely new idea. That is the point of them. But a student who owns the archetypes for their contest cold does not need problems 21–25 to qualify for the AIME: 20 correct and 5 blank is 127.5 points, comfortably above every recent cutoff.

**The thesis does not extend to olympiad.** Two chapters — Number Theory and Algebra — end with a section marked *Beyond the AMC*, carrying the standard olympiad toolkit: Wilson, primitive roots, quadratic reciprocity, lifting the exponent, Vieta jumping, rearrangement, Chebyshev, Jensen, Muirhead. They are there because a reader who finishes this book and wants to keep going should not have to start cold, and because each of them is reachable from what the chapters already prove.

They are **not archetypes**, and they are not covered by the claim above. Olympiad problems are not a bounded set of recurring shapes; that is the entire point of them. What is bounded is the *toolkit*, which is small and can be handed over in twenty pages. What is unbounded is the ingenuity needed to combine it, which cannot be handed over at all. If you take away the impression that olympiad is eighty-five more archetypes away, this book has misled you.

None of that material will appear on the AMC. **Skip it while preparing for the AMC**, and come back afterwards.

**What the coverage actually is — measured on the whole corpus.** This note used to say the finiteness claim was an argument rather than a measurement, and that the right experiment was to label past problems, count the archetypes that never fire, and count the problems that match nothing. That experiment has now been run in full, and honesty requires reporting all of it, including the parts that embarrass the book.

*Method.* Every AMC 12 paper from 2002 to 2024 — 46 papers, both the A and B forms — was parsed to text: 1,150 problems, of which 920 are numbered 1 to 20. **All 920 were classified by hand against the archetype list**, one archetype per problem, the dominant one. As a reliability check, a 60-problem random sample had been classified independently beforehand; the two passes agree on the matched/unmatched verdict for 60 of 60, and on the chapter for 59 of 60.

*Headline result.* **826 of the 920 matched a named archetype: 89.8\%, with a 95\% confidence interval of 87.8\% to 91.7\%.** Ninety-four matched nothing.

*But the headline hides the real finding, which is much stronger.* The 94 misses are not spread across the paper. They are concentrated almost entirely in the opening questions:

\begin{center}
\begin{tabular}{lcc}
\textbf{Questions} & \textbf{miss rate} & \textbf{share of all misses}\\
1--5   & 33.5\% & 82\%\\
6--20  & \textbf{2.5\%} & 18\%\\
\end{tabular}
\end{center}

Problem 1 alone misses 52\% of the time. The reason is not that the catalogue is failing; it is that problems 1--5 are warm-ups — arithmetic, careful reading, a single linear equation — and a catalogue of *techniques* is the wrong instrument for a question that uses none. **For problems 6 to 20, the archetypes cover 97.5\% of everything the AMC 12 has asked in twenty-three years.** The thesis of this book should always have been stated about problems 6--20, and from here on it is.

*The book's attention is misallocated, but not the way a smaller sample suggested.* An earlier draft of this note, based on 60 problems, reported that geometry was 41\% of the contest and concluded the book badly under-served it. **The full count says geometry is 29.5\%; that 41\% was sampling noise, and the conclusion drawn from it was wrong.** The real picture, measured on all 920:

\begin{center}
\begin{tabular}{lccc}
\textbf{Chapter} & \textbf{share of problems} & \textbf{share of archetypes} & \textbf{ratio}\\
Algebra          & 30.3\% & 18.8\% & \textbf{1.61}\\
Geometry         & 29.5\% & 21.2\% & \textbf{1.39}\\
Counting         & 21.1\% & 25.9\% & 0.81\\
Number Theory    & 13.2\% & 17.6\% & 0.75\\
Trigonometry     & \phantom{0}3.3\% & \phantom{0}9.4\% & \textbf{0.35}\\
Complex Numbers  & \phantom{0}2.7\% & \phantom{0}7.1\% & \textbf{0.38}\\
\end{tabular}
\end{center}

**Algebra and geometry are under-served; trigonometry and complex numbers are over-served by roughly a factor of three.** Together the last two chapters take 16.5\% of the archetypes to cover 6\% of the contest. They are still worth having — an AMC 12 problem you cannot start is worth the same as one you get wrong — but a reader budgeting time should know the exchange rate.

*The distribution is brutally uneven.* The single most common archetype is *Casework on a Pivot Variable*, at 9.1\% of all matched problems — roughly one question per paper. The **top 10 archetypes cover 42\%** of everything, the **top 20 cover 65\%**, and the bottom 40 cover 17\%. A student with limited time should not study this book uniformly.

*Eleven archetypes never fired as the primary technique in 920 problems:* stars and bars, blocks, hockey stick, independence, expected value, the Chinese Remainder Theorem, quadratic residues, digit telescoping, special right triangles, cyclic quadrilaterals, and product-to-sum. **This list must be read carefully, and it is the place where the method is weakest.** Each problem was given exactly one archetype — the dominant one — so a technique that is habitually a *step* rather than a *subject* is invisible to this count. Special right triangles certainly appear in AMC 12 geometry; they simply never were the point of the problem. "Never the primary archetype" is not "never needed."

*Problems 21--25, and the moment the measurement stops meaning anything.* The remaining 230 problems — the hard fifth of every paper — were classified too. **They matched at 99.6\%: 229 of 230.** Taken at face value that is the best result in the study, and it is worth understanding why it is instead the study's most damning finding.

\begin{center}
\begin{tabular}{lcl}
\textbf{Questions} & \textbf{matched} & \\
1--5   & 66.5\% & too easy to need a technique\\
6--20  & 97.5\% & \\
21--25 & \textbf{99.6\%} & \emph{the hardest problems on the paper}\\
\end{tabular}
\end{center}

**The metric rises as the problems get harder.** That is absurd as a claim about this book's usefulness, and it exposes exactly what "coverage" does and does not measure. Every AMC 12 problem 25 has a dominant recognisable technique — Vieta, roots of unity, a recursion — and the classifier duly finds it. But knowing that problem 25 "is Vieta" gets a student essentially nowhere. The difficulty at the top of the paper was never in the *recognition*; it is in the combination, the construction, and the execution. **A metric that saturates precisely where the contest gets hard is not measuring the thing that makes the contest hard.**

So the honest reading of the whole exercise is narrower than the headline suggests. **The 97.5\% establishes that a retrieval target exists for problems 6--20. It does not establish that this book is sufficient to solve them, and at 21--25 it establishes nothing at all.** Coverage is not solvability. The five-part schema in this book — trigger, theory, worked examples, isomorphs, confusables — exists precisely because recognition is where the work *starts*.

What does change at 21--25 is the *mix*, not the coverage: complex numbers more than triple their share (2.7\% to 9.2\%) and trigonometry doubles (3.3\% to 7.0\%), while algebra and geometry each fall by roughly seven points. **The two chapters this book over-serves relative to problems 1--20 are exactly the two that earn their place at the top of the paper.** A student who intends to stop at 20 may skip them; a student chasing an AIME qualification may not.

*Nine archetypes never fire anywhere in all 1,150 problems* — blocks, hockey stick, independence, expected value, the Chinese Remainder Theorem, quadratic residues, digit telescoping, special right triangles, and product-to-sum — with the same caveat as before: each problem carries one label, its dominant technique, so anything that is habitually a *step* is invisible to this count. Special right triangles are used constantly and were never once the point of a problem. This list is a fact about the labelling convention at least as much as about the contest.

*What this measurement is not.* One classifier, who is the author, who knew the hypothesis, and who was not blind to it. No second reader. "Does this problem match this archetype" is a judgement, and for perhaps one problem in ten a different reader would choose a different label. The intra-rater check above establishes only that the author is consistent with himself, which is the weakest useful form of reliability. An honest replication needs a second independent reader and a pre-registered rule for what counts as a match. Treat 89.8\% overall and 97.5\% on problems 6--20 as real but single-source numbers.

So the goal of this book is not cleverness. It is **retrieval**. When the student reads a problem, the correct internal event is not "let me think creatively" but "this is stars and bars with a disguise on." Creativity is what you spend once retrieval has failed, and it should be a scarce, deliberate expenditure — not the default mode.

## The archetype schema {-}

Every entry in this book has exactly five parts, and they exist for specific reasons.

**Trigger.** The surface features that should fire the recognition. This is the most important field in the book and the one most training material omits. Students do not fail because they don't know stars-and-bars; they fail because they don't notice they are looking at a stars-and-bars problem. Triggers are written as perceptual cues, not definitions.

**Theory.** The minimal correct statement of the underlying mathematics, plus *why it is true*. Never a formula alone. A formula without its derivation is a fact the student will misapply under time pressure, because misapplication is exactly what happens when you know the "what" and not the "when."

**Canonical.** One fully worked problem that is the purest instance of the archetype — the one to memorize as the reference implementation.

**Isomorphs.** A deep bank of problems with the same skeleton and different skin — twenty-five or more per archetype, graded from direct applications up to deliberately hard variants that bury the trigger, combine constraints, or set a trap where the archetype does *not* apply. Working these is what converts "I followed the solution" into "I can retrieve this." Answers are at the end of each chapter, not adjacent to the problems, deliberately.

**Confusable with.** The nearest neighbouring archetype and the discriminating feature. Most wrong answers on the AMC are not computational errors. They are *retrieval errors* — pulling the adjacent archetype. Permutations where combinations belong. Independence where conditional dependence lives. This field is where the real score lives.

## Order of study {-}

Study the chapters in this order. It is a dependency order, not a textbook order.

1. **Counting & Probability.** First, because it has the least overlap with school mathematics — which means it is where the student's advantage over the field is cheapest to buy — and because it requires almost no prerequisite machinery. A bright ten-year-old can start on the first archetype today.
2. **Number Theory.** Second, same argument, slightly more machinery.
3. **Algebra.** Third. School has taught some of this, badly and slowly. The job here is mostly retraining habits, not building from zero.
4. **Geometry.** Last. Highest variance, longest dependency chain, and the chapter most dependent on having a calm relationship with algebra.

The final two chapters, **Trigonometry** and **Complex Numbers**, are for the AMC 12 only. Neither appears on the AMC 10 — both are explicitly outside its syllabus — and an AMC 10 student should skip them entirely and lose nothing. They sit last because they depend on everything before them: the law of sines is proved from the inscribed angle theorem in the Geometry chapter, and complex multiplication turns out to *be* the angle-addition formulas from the Trigonometry chapter. A student moving up from the AMC 10 will find that the Counting and Number Theory chapters need no upgrade at all; the older contest's genuinely new material is almost entirely contained in these two.

Within a chapter, go in order. The sequence is dependency-respecting.

## The meta-skills {-}

Three things that are not archetypes but score more points than any single archetype.

**Skip discipline.** The scoring is 6 points correct, 1.5 points blank, 0 points wrong. A blank is worth 25% of a correct answer. This means: if you can eliminate nothing and are guessing among five choices, your expected value is 1.2 points — *less than leaving it blank*. Guessing is only correct after eliminating at least two choices (expected value 2.0 with three left). Train this explicitly. Most students lose 10–15 points per contest to undisciplined guessing, which is more than most students gain from any month of content study.

**Answer-choice exploitation.** This is a multiple-choice contest and pretending otherwise is a moral posture, not a strategy. Parity, magnitude, units, and extremal checks routinely kill three choices in ten seconds. A geometry problem whose answer choices are all of the form $a + b\sqrt{3}$ has told you the 30-60-90 triangle is in there.

**The two-minute rule.** 75 minutes over 25 problems is three minutes each, but the real allocation is steeply non-uniform: problems 1–10 should consume about 60 seconds each, buying time for 15–20. If a problem in the first half has consumed two minutes, you have misidentified the archetype. Restart the identification rather than pushing harder on the wrong retrieval.

## A note on where this book sits {-}

This is a recognition trainer, not a first course. It assumes the student can execute algebra without anxiety. If they cannot, that is the prerequisite, and this book will feel like a list of names for things they cannot do. The natural on-ramp is the AMC 8 — same archetype spine, gentler difficulty, and it builds the contest temperament that the AMC 10 silently assumes.

Solutions to isomorphs appear at the end of each chapter. Resist.

\newpage
