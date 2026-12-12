# Stacks Project · dpa

The Stacks Project Authors

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 reported

## TAG-0424ce08e05

**Reported** · tagged passage

09PI · dpa.tex · 1044-1048 · dpa-example-adjoining-even

*Version*  
2026-11-29

**Reading or claim**

~~~~text
gamma_n(T^(i))=T^(ni); gamma_n(sum_(i>0) x_i T^(i))=sum product_(n=sum e_i) x_i^(e_i) T^(i e_i).
~~~~

**Correction or proposal**

~~~~text
gamma_n(T^(i))=((ni)!/(n!(i!)^n)) T^(ni). For the sum, use sum_(sum e_i=n) product_(i>0) [((i e_i)!/(e_i!(i!)^(e_i))) x_i^(e_i) T^(i e_i)].
~~~~

**Evidence**

~~~~text
Take R=A=Z and a single even generator T in positive degree. The n=1-index basis convention gives gamma_i(T)=T^(i). The iterated-PD axiom in09PG then forces gamma_n(gamma_i(T))=((ni)!/(n!(i!)^n)) gamma_(ni)(T). At n=i=2 this is3 T^(4), whereas the printed formula is T^(4); their difference2 T^(4) is nonzero in the displayed free Z-basis. The corrected sum is obtained by applying the PD addition and even scalar rules to these individual terms. The factorial coefficients are integers; no inverse factorial in R is introduced.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 29 · [Original passage or record](https://stacks.math.columbia.edu/tag/09PI)

## TAG-836d8c56b27

**Reported** · tagged passage

09PP · dpa.tex · 1366 · dpa-lemma-uniqueness-tate-resolution

*Version*  
2026-11-29

**Reading or claim**

~~~~text
mapping $T_j$ to $f_j$.
~~~~

**Correction or proposal**

~~~~text
mapping $T_j$ to $b_j$.
~~~~

**Evidence**

~~~~text
This is a local proof typo: T_j is in degree1, f_j is in B0, and the immediately preceding construction chooses b_j in B1 with d(b_j)=f_j. Sending T_j to b_j preserves its degree and gives d phi(T_j)=f_j=phi(dT_j). The printed assignment to f_j has the wrong degree. The statement of09PP remains the cited comparison lemma.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 28 · [Original passage or record](https://stacks.math.columbia.edu/tag/09PP)

## TAG-833a7104eae

**Reported** · tagged passage

09PQ · dpa.tex · 1404 · dpa-lemma-divided-powers-on-tor

*Version*  
2026-11-29

**Reading or claim**

~~~~text
A' \otimes_R T' = B'
~~~~

**Correction or proposal**

~~~~text
A' \otimes_R T = B'
~~~~

**Evidence**

~~~~text
The lemma fixes commutative R-algebras S and T. Its independence proof changes only the PD resolution A of S to A′ and constructs a structure-preserving comparison f:A to A′. The induced map is exactly f tensor id_T:A tensor_R T to A′ tensor_R T. No new algebra T′ is introduced or supplied with a comparison. Replacing T′ by the original T gives precisely the base-change map used to identify the two computations of Tor_R(S,T). This is a narrow proof-variable correction encountered during statement comparison;the source remains unchanged.
~~~~

**Attribution**  
OpenAI GPT-6 Astra (ChatGPT Pro mode)

[Source](../../SOURCES.md#src-d77c273a32c361) · row 37 · [Original passage or record](https://stacks.math.columbia.edu/tag/09PQ)
