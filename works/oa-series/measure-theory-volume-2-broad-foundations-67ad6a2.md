# Measure Theory, Volume 2: Broad Foundations

D. H. Fremlin

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

11 documented

## OA7-C6-2080-03

**Documented** · implicit restriction of a witness

212B(b), p. 9, lines 443–446. Compare second reading line 321 and volume line 577.

*Version*  
D. H. Fremlin, Measure Theory, Vol. 2, Chapter 21 at https://www1.essex.ac.uk/maths/people/fremlin/chap21.pdf. Compared indexed readings of 3,528 and 2,283 lines, and the 30,396-line indexed volume. Electronic observations only. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The witness \(H\) controls the level set on \(E\) only. The subsequent formula using \(F\cup H\) need not hold for every such witness.
~~~~

**Correction or proposal**

~~~~text
Choose \(H\cap E\) as the witness. It is measurable by (a) and gives the same restriction. Equivalently use \((F\cup(H\cap E))\cap\operatorname{dom}f\).
~~~~

**Evidence**

~~~~text
Give \(u,v\) masses one and zero, with every subset measurable. Take \(E=\{u\}\), \(f(u)=0,\ f(v)=1\) and level \(1/2\). The whole space is an admissible \(H\), and \(F=\varnothing\). The formula would include \(v\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2080-03

## OA7-C6-2080-04

**Documented** · domain of the original measure

212C(b), p. 10, line 489 against second reading line 354 and volume line 604.

*Version*  
D. H. Fremlin, Measure Theory, Vol. 2, Chapter 21 at https://www1.essex.ac.uk/maths/people/fremlin/chap21.pdf. Compared indexed readings of 3,528 and 2,283 lines, and the 30,396-line indexed volume. Electronic observations only. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The indexed computation contains \(\mu(E^{\prime\prime}\setminus E)\). Membership of the intermediate set \(E\) in the original measurable field has not been assumed.
~~~~

**Correction or proposal**

~~~~text
Partition \(E^{\prime\prime}\) into \(E^\prime\) and \(E^{\prime\prime}\setminus E^\prime\). The latter has measure zero by hypothesis. This also works for infinite outer measures.
~~~~

**Evidence**

~~~~text
Take a space with measurable atoms \(\{x\}\) and \(\{y,z\}\) of masses one and zero. For \(E^\prime=\varnothing,\ E=\{y\},\ E^{\prime\prime}=\{y,z\}\) the asserted term would be the original measure of the nonmeasurable singleton \(\{z\}\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2080-04

## OA7-C7-2200-02

**Documented** · missing component subscripts on the measure in the direct-sum calculation

214M proof(b)(i), p33, two occurrences of the measure of the component superlevel set in the middle line of the displayed integral calculation.

*Version*  
Fremlin, D. H. (2001). Measure theory, Volume2. Held Chapter21 version24 February2016; Section214 version22 May2009. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The proof defines \(F_{nki}=\{x:(x,i)\in F_{nk}\}\subseteq X_i\), but both middle summands are printed as \(2^{-n}\mu F_{nki}\), without the component subscript on the measure.
~~~~

**Correction or proposal**

~~~~text
Replace both \(\mu F_{nki}\) by \(\mu_i(F_{nki})\). Then \(\mu(F_{nk})=\sum_{i\in I}\mu_i(F_{nki})\) is exactly the defining direct-sum identity, and the next step integrates the scalar simple function on \((X_i,\Sigma_i,\mu_i)\). This is a local subscript correction; the proposition remains unchanged.
~~~~

**Evidence**

~~~~text
The global measure \(\mu\) is defined on subsets of the tagged union \(X\), whereas \(F_{nki}\) is an untagged component set. For \(I=\{0\}\), \(X_0=\{0\}\) of unit mass, \(X=\{(0,0)\}\), and \(f=1\), the choice \(n=0,k=1\) gives \(F_{010}=\{0\}\). This is not a subset of \(X\), so the printed \(\mu F_{010}\) is not defined. The component value \(\mu_0F_{010}=1\) is the summand required by214L.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2200-02

## OA7-C6-2085-02

**Documented** · bound on the wrong representative

243I(a) p. 26, proof, plain lines 3105–3108 and mathematical line 1283.

*Version*  
Author Chapter 24, Essex plain and mathematical indexed versions. No inference about print. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
After selecting a bounded \(\tilde f\) the next inequality still asks that \(|f(x)|\le n\epsilon\) for every \(x\in X\).
~~~~

**Correction or proposal**

~~~~text
Choose \(n\) using \(|\tilde f(x)|\le n\epsilon\) for all \(x\). The subsequent cells already use this version and the conclusion stands.
~~~~

**Evidence**

~~~~text
On the Lebesgue line take \(f(j)=j\) at the positive integers and zero elsewhere. Its class is zero and no finite bound holds everywhere. A function originally defined only off a null set may not even have all these values.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2085-02

## OA7-C6-2085-04

**Documented** · loss of distinction in the text layers

243I(a)–(c) p. 26, mathematical lines 1280–1282 and plain 3096–3104.

*Version*  
Author Chapter 24, Essex plain and mathematical indexed versions. No inference about print. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The two readings render both the space of functions and its image in the quotient as \(S\).
~~~~

**Correction or proposal**

~~~~text
Write \(\mathcal S\) for the actual functions and \(S=\{s^\bullet:s\in\mathcal S\}\) for the dense subspace.
~~~~

**Evidence**

~~~~text
Even a nonzero null singleton indicator goes to the zero class. A definition of \(S\) in terms of itself with different types obscures this quotient.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2085-04

## OA7-C6-2086-22

**Documented** · scope of the real-part comparison

243K, pp. 26–27, plain 3178–3193 and mathematical 1336–1346.

*Version*  
Chapter 24, mathematical and plain electronic readings. No inference about print. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The domain and target are complex, while the variables under the integral have unmarked spaces and the equalities involving real and imaginary parts do not spell out the restriction of a functional.
~~~~

**Correction or proposal**

~~~~text
Define the pairing on the complex spaces by \((T_{\mathbb C}v)(u)=\int uv\). Restrict the resulting functional to real inputs before taking its scalar real and imaginary parts. These are \(T_{\mathbb R}(\operatorname{Re}v)\) and \(T_{\mathbb R}(\operatorname{Im}v)\). Extend back by complex linearity.
~~~~

**Evidence**

~~~~text
On one point with unit mass, \(v=1\) and \(u=i\), evaluation of \(T(\operatorname{Re}v)\) gives \(i\), whereas the real part of \((Tv)(i)\) is zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2086-22

## OA7-C6-2075-02

**Documented** · implicit restriction check

275I final identification p. 53, lines 5188–5241. Compare 233D(b)–(c), p. 17 of Chapter 23.

*Version*  
D. H. Fremlin, Measure Theory II, Essex Chapter 27. Compare the capitalized Fremlin/chap27.pdf#page=53 and the NTNU 2011 copy, indexed text. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The last step gives the integral identities and leaves virtual measurability for the restricted measure implicit.
~~~~

**Correction or proposal**

~~~~text
Use 233D(b) to choose actual stage-measurable versions. The discrepancies are covered by countably many stage-measurable null sets. The set of finite convergence of those versions is measurable in the generated algebra and conull. Taking zero elsewhere gives the required representative of the almost everywhere limit. This supplies the check and retains the theorem.
~~~~

**Evidence**

~~~~text
Tests alone would not suffice. On a fair pair with the trivial algebra a nonconstant indicator and the constant one half have the same total integral, yet the indicator is not measurable there.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-02

## OA7-C6-2075-03

**Documented** · false integrability assertion for the maximal function

275Xd(iii), p. 57, Essex lines 5592–5599 and 3241 in the other reading. NTNU indexed line 20124 agrees.

*Version*  
D. H. Fremlin, Measure Theory II, Essex Chapter 27. Compare the capitalized Fremlin/chap27.pdf#page=53 and the NTNU 2011 copy, indexed text. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The exercise places the supremum of \(P_n|u|\) in \(L^1\) for arbitrary \(u\in L^1\).
~~~~

**Correction or proposal**

~~~~text
Take the supremum in \(L^0\). The finite first crossing bound 275D applied below a threshold \(t>0\), followed by increasing thresholds tending to \(t\), gives \(\Pr(\sup_n P_n|u|\ge t)\le\|u\|_1/t\). In detail, first take the union over finite time horizons at each smaller threshold. This gives finiteness almost everywhere and all the control needed for (iv). For a fixed indicator the supremum is bounded by one. The main theorem 275I is unaffected.
~~~~

**Evidence**

~~~~text
Give the positive integers masses \(2^{-k}\). Set \(u(k)=2^k/[k(k+1)]\), of integral one. At stage \(n\ge0\) distinguish \(1,\ldots,n\) and leave the tail as one atom. At \(k=n+1\) the tail integral is \(1/k\), its mass is \(2^{1-k}\) and \(P_{k-1}u(k)=2^{k-1}/k\). Hence the integral of the supremum dominates the divergent sum \(\sum_k 1/(2k)\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2075-03

## OA7-C6-2104-02

**Documented** · class superscripts

§243G(a)–(b) pp. 23–25, mathematical 1137, 1141, 1235, 1250 and plain 2857–2863, 2884, 3002–3012, 3028–3036.

*Version*  
Fremlin chapter 24, Essex author text. Compare the plain reading with the mathematical reading of the same URL at #page=26. The discrepancies refer to the electronic renderings. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The mathematical text sometimes uses a star and sometimes a small circle on a representative where its almost everywhere class is needed.
~~~~

**Correction or proposal**

~~~~text
Use the class bullet throughout, for instance \(h((\chi_F)^\bullet)\). Keep the star for the dual space.
~~~~

**Evidence**

~~~~text
The input to \(h\) is an element of \(L^1\). Values of \(h\) on equivalent indicators must agree.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2104-02

## OA7-C6-2104-03

**Documented** · direction of the limit

§243G(b)(ii) p. 24, mathematical 1154–1155 and plain 2898–2906.

*Version*  
Fremlin chapter 24, Essex author text. Compare the plain reading with the mathematical reading of the same URL at #page=26. The discrepancies refer to the electronic renderings. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The alternate rendering excludes \(\varnothing\) from the limit index.
~~~~

**Correction or proposal**

~~~~text
Use the increasing net of finite unions ordered by inclusion, including the empty union, as indicated by the upward arrow in the plain text.
~~~~

**Evidence**

~~~~text
For the empty initial family the family of finite unions consists solely of \(\varnothing\). The exclusion would give no directed index set at all.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2104-03

## OA7-C6-2104-05

**Documented** · restriction symbol in pasting

§243G(b)(v) p. 25, mathematical 1237 versus plain 3013–3016.

*Version*  
Fremlin chapter 24, Essex author text. Compare the plain reading with the mathematical reading of the same URL at #page=26. The discrepancies refer to the electronic renderings. · 2001 · Torres Fremlin; author online chapter25 · https://www1.essex.ac.uk/maths/people/fremlin/chap25.pdf

**Reading or claim**

~~~~text
The alternate vertical bar before \(F\) could be taken for a separator in a set description.
~~~~

**Correction or proposal**

~~~~text
Read \(g_F\!\upharpoonright F\) for each finite-measure \(F\). This is the restriction in the plain text.
~~~~

**Evidence**

~~~~text
Local densities agree almost everywhere on the intersections of their pieces. Zero extensions for two disjoint pieces of positive finite measure need not agree on the full space.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2104-05
