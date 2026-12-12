# Stacks Project · more-algebra

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

11 reported

## TAG-37eed94e221

**Reported** · tagged passage

062I · more-algebra.tex · 7378 · more-algebra-lemma-H1-regular-quasi-regular

*Version*  
2026-11-29

**Reading or claim**

~~~~text
is a finite free module.
~~~~

**Correction or proposal**

~~~~text
[Delete this assertion; retain the preceding displayed isomorphism.]
~~~~

**Evidence**

~~~~text
For arbitrary M, (M/JM)^r need not be free over R/J. For R=Z[t], M=(Z/2Z)[t], f=t, the hypothesis holds and JM/J^2M=Z/2Z over Z. The proof needs only the displayed isomorphism. The lemma statement is unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 9 · [Original passage or record](https://stacks.math.columbia.edu/tag/062I)

## TAG-8cda044df0a

**Reported** · tagged passage

062I · more-algebra.tex · 7436 · more-algebra-lemma-H1-regular-quasi-regular

*Version*  
2026-11-29

**Reading or claim**

~~~~text
we conclude that $m_I \in J$
~~~~

**Correction or proposal**

~~~~text
we conclude that $m_I \in JM$
~~~~

**Evidence**

~~~~text
The coefficients m_I are elements of the module M. Membership in JM is the required and established conclusion; membership in the ring ideal J is ill-typed for a general module. The lemma statement is unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 10 · [Original passage or record](https://stacks.math.columbia.edu/tag/062I)

## TAG-6611e4c61d3

**Reported** · tagged passage

07EL · more-algebra.tex · 9938–9940 · more-algebra-theorem-regular-fs

*Version*  
2026-11-29

**Reading or claim**

~~~~text
xi-double-prime : Omega_(A/F_p) tensor_A K
~~~~

**Correction or proposal**

~~~~text
xi-double-prime : Omega_(A/F_p) tensor_A K -> J
~~~~

**Evidence**

~~~~text
The map extending xi-prime needs target J, which is used in the immediately following composite defining D-prime. Purely typographic omission; theorem unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 6 · [Original passage or record](https://stacks.math.columbia.edu/tag/07EL)

## TAG-9e807a92797

**Reported** · tagged passage

07P2 · more-algebra.tex · 11408 · more-algebra-lemma-p-basis

*Version*  
2026-11-29

**Reading or claim**

~~~~text
L(x) \cong L[z]/(z^p - x)
~~~~

**Correction or proposal**

~~~~text
L(x) \cong L[z]/(z^p - x^p)
~~~~

**Evidence**

~~~~text
Here x is explicitly outside L whereas x^p belongs to L. The printed polynomial is not in L[z]; the exponent-one minimal polynomial is z^p-x^p. The lemma statement is unaffected.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 1 · [Original passage or record](https://stacks.math.columbia.edu/tag/07P2)

## TAG-c585de3b845

**Reported** · tagged passage

0921 · more-algebra.tex · 27183–27185 · more-algebra-lemma-sequence-Koszul-complexes

*Version*  
2026-11-29

**Reading or claim**

~~~~text
A/(f_1^m, ..., f_r^m) in the n-indexed truncation triangle
~~~~

**Correction or proposal**

~~~~text
A/(f_1^n, ..., f_r^n)
~~~~

**Evidence**

~~~~text
The displayed distinguished triangle is the truncation triangle of K_n, so its degree-zero quotient uses exponent n. The later transition-map index m is separate. This is a harmless index slip; the lemma and its proof are unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 8 · [Original passage or record](https://stacks.math.columbia.edu/tag/0921)

## TAG-94ec8724ade

**Reported** · tagged passage

0A61 · more-algebra.tex · 18316 · more-algebra-remark-sign-explanation

*Version*  
2026-11-28

**Reading or claim**

~~~~text
$hom(L^\bullet, K^\bullet) \otimes L^\bullet \to M^\bullet$.
~~~~

**Correction or proposal**

~~~~text
$hom(L^\bullet, M^\bullet) \otimes L^\bullet \to M^\bullet$.
~~~~

**Evidence**

~~~~text
The composite starts at hom(L,M) tensor K tensor hom(K,L),then swaps the last two factors and evaluates hom(K,L) tensor K to L. Its remaining source is therefore hom(L,M) tensor L. Evaluation is the degreewise map g tensor l -> g(l) in M. The printed hom(L,K) instead evaluates to K, and no map K->M is among the data. Replacing only that K by M matches both the displayed original source and the claimed target;the sign calculation and all other statements remain as printed. This is a typed-arrow correction found in statement/context comparison,not an independent proof audit.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 26 · [Original passage or record](https://stacks.math.columbia.edu/tag/0A61)

## TAG-9fdbbf82eb2

**Reported** · tagged passage

0AFY · more-algebra.tex · 36538;36547;36561;36569-36570 · more-algebra-lemma-perfect-to-K-group

*Version*  
2026-11-29

**Reading or claim**

~~~~text
N^{a+3} as cokernel of N^{a+1}->M^{a+2}; sum(-1)[M^n]; cone(f) quotient K[1] and subsequent c(K[1]),c(K)
~~~~

**Correction or proposal**

~~~~text
N^{a+2} as that cokernel; sum(-1)^n[M^n]; cone(f) quotient M[1] and subsequent c(M[1]),c(M)
~~~~

**Evidence**

~~~~text
Define N^i=coker(M^{i-1}->M^i), with the endpoint conventions forced by acyclicity. The sequence through M^{a+2} then ends in N^{a+2}. The exponent n is fixed by the definition in line36512; the two-term identity complex R->R in degrees0,1 has Euler class[R]-[R]=0, whereas the printed unexponentiated sum is -2[R], nonzero for a nonzero local R by00JJ. Finally f is explicitly M->L in36557. In each degree the cone is L^i direct-sum M^{i+1}; projection to its second summand has kernel L^i and quotient M^{i+1}, giving 0->L->C(f)->M[1]->0. Substitution in the next equation yields c(L)-c(M). K was the kernel of the preceding separate surjection and is not this cone quotient. The stated Euler-class lemma is unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 32 · [Original passage or record](https://stacks.math.columbia.edu/tag/0AFY)

## TAG-90d417189d0

**Reported** · tagged passage

0D2I · more-algebra.tex · 816 · more-algebra-lemma-flat-module-over-fibre-product

*Version*  
2026-11-30

**Reading or claim**

~~~~text
$L' = (L \otimes_{B'} B) \times_{(L \otimes_{B'} A)} (L \otimes_{B'} A')$
~~~~

**Correction or proposal**

~~~~text
$L' = (L' \otimes_{B'} B) \times_{(L' \otimes_{B'} A)} (L' \otimes_{B'} A')$
~~~~

**Evidence**

~~~~text
The immediately preceding quantifier fixes a flat B'-module L'. The proof at884-885 tensors0 to B' to B direct-sum A' to A to0 with that L'. The map l' to (l' tensor1,l' tensor1) identifies L' with the kernel of the difference from (L' tensor B) direct-sum (L' tensor A') to L' tensor A. All three RHS factors therefore use L'. The displayed unprimed L is undeclared at this assertion. Replace those three instances only, keeping the surrounding equivalence and original source bytes.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 42 · [Original passage or record](https://stacks.math.columbia.edu/tag/0D2I)

## TAG-6d0bcbe2f21

**Reported** · tagged passage

0EGU · more-algebra.tex · 28993–28996 · more-algebra-lemma-consequence-Artin-Rees

*Version*  
2026-11-29

**Reading or claim**

~~~~text
fx is the class of fy+fw, and hence of the class of fy in H
~~~~

**Correction or proposal**

~~~~text
fx is the class of fz+fw, hence the image of the class of fz in H
~~~~

**Evidence**

~~~~text
In the final cokernel-annihilation argument y=z+w with z a cycle; fy need not be a cycle. For f in I^c1, fw lies in I^nL, so fy=fz+fw has the same class as the genuine cycle fz. This harmless repeated-variable typo does not affect any assertion, including the pro-isomorphism used in Paper IX.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-14dbc76345807f) · row 7 · [Original passage or record](https://stacks.math.columbia.edu/tag/0EGU)

## TAG-acd7e7e6ad2

**Reported** · tagged passage

0H82 · more-algebra.tex · 24135 · more-algebra-lemma-bounded-above-mod-I

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
is nilpotent (any product of $n$ elements in the kernel is zero).
~~~~

**Correction or proposal**

~~~~text
is nilpotent (any product of $n + 1$ elements in the kernel is zero).
~~~~

**Evidence**

~~~~text
For R'=R/I^n direct-sum N with N square zero and I^n N=0, J=I/I^n direct-sum N has J^(n+1)=0; J^n may contain I^(n-1)N. Already n=1, I=0, N=F_2 gives J nonzero and J^2=0. The nilpotence claim and lemma remain true; original source unchanged.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 2 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H82)

## TAG-d8268553f22

**Reported** · tagged passage

0H82 · more-algebra.tex · 24143-24144 · more-algebra-lemma-bounded-above-mod-I

*Version*  
Stratifications comparison

**Reading or claim**

~~~~text
in $[-\infty, 0]$. Thus the conclusion by Lemma \ref{lemma-check-tor-dimension-modulo-nilpotent}.
~~~~

**Correction or proposal**

~~~~text
in $[-\infty, 0]$. The finite-filtration argument of Lemma \ref{lemma-check-tor-dimension-modulo-nilpotent} applies without change to this interval, giving the conclusion.
~~~~

**Evidence**

~~~~text
Tag0H75 states its result for integers a,b, but this use has a=-infinity. Its actual proof only uses finite nilpotent filtrations and closure under extensions, so the identical argument works for D<=0. This is a proof-scope clarification, not a false lemma or a new hypothesis; original source unchanged.
~~~~

[Source](../../SOURCES.md#src-2d2d9b1b9b11f7) · row 3 · [Original passage or record](https://stacks.math.columbia.edu/tag/0H82)
