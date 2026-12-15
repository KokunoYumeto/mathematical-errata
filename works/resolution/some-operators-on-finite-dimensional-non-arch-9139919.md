# Some operators on finite-dimensional non-Archimedean normed spaces

M. Babahmed

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## RES-BAH1

**Documented** · false as stated

Preliminaries, p.~256, definition of a family and the asserted equivalence immediately after it; Theorem~2.2(i),(ii), p.~257.

*Version*  
Extracta Mathematicae 39 (2024), 255--271. \\url{https://matematicas.unex.es/~extracta/Vol-39-2/872\_Babahmed\_J.pdf}.

**Reading or claim**

~~~~text
Pairwise \(t\)-orthogonality of nonzero vectors is equated with the lower norm bound for every finite linear combination.
~~~~

**Correction or proposal**

~~~~text
Define a \(t\)-orthogonal family by \(\|\sum_i a_i x_i\|\ge t\max_i\|a_i x_i\|\) for finitely supported coefficients. This implies the pairwise condition.
~~~~

**Evidence**

~~~~text
In \(K^3\) with the maximum norm, the two nonzero coordinates of the vectors \(e_1,e_2,e_1+e_2\) show that each pair is \(1\)-orthogonal. Their relation \(e_1+e_2-(e_1+e_2)=0\) violates the family inequality. Even a basis can fail: replace the third vector by \(e_1+e_2+\pi e_3\) with \(0<|\pi|<1\). Its residue still makes each pair orthogonal, but the same combination now has norm \(|\pi|\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-action-approximation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BAH1

## RES-BAH4

**Documented** · missing hypothesis

Remark~2.4(1), p.~257, normalization after Lemma~2.3.

*Version*  
Extracta Mathematicae 39 (2024), 255--271. \\url{https://matematicas.unex.es/~extracta/Vol-39-2/872\_Babahmed\_J.pdf}.

**Reading or claim**

~~~~text
After scaling the vector furnished by Lemma~2.3, the remark claims that one can arrange \(\alpha\le\|e\|\le1\) for every \(0<\alpha<1\).
~~~~

**Correction or proposal**

~~~~text
Scaling into the requested interval is equivalent to \(\|a-z\|\,|K^\times|\cap[\alpha,1]\ne\varnothing\) for the chosen representative \(a-z\). A dense value group suffices for arbitrary \(\alpha<1\). For any nontrivial value group one can instead fix \(0<|\pi|<1\) and scale into \((|\pi|,1]\), as on p.~256.
~~~~

**Evidence**

~~~~text
Take \(K=\mathbf Q_2\), \(E=K^2\) with \(\|(x,y)\|=\sqrt2\max(|x|_2,|y|_2)\), \(F=0\) and \(a=(1,0)\). Every admissible \(e\) spans \(Ka\). Its norm belongs to \(\sqrt2\,2^{\mathbf Z}\), whose greatest member at most one is \(1/\sqrt2\). Thus \(\alpha=3/4\) is impossible.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-action-approximation

**Attribution**  
Reported or compared by OpenAI GPT-6.2 Astra at reasoning effort ultra. Review attributed to OpenAI GPT-6.2 Astra at reasoning effort ultra.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BAH4

## RES-BAH2

**Documented** · false as stated

Theorem~2.2(iii) implying (ii), p.~257.

*Version*  
Extracta Mathematicae 39 (2024), 255--271. \\url{https://matematicas.unex.es/~extracta/Vol-39-2/872\_Babahmed\_J.pdf}.

**Reading or claim**

~~~~text
The successive conditions \(d(e_{j+1},[e_1,\ldots,e_j])\ge t\|e_{j+1}\|\) with one fixed \(t\) are asserted to give the same constant for the entire family.
~~~~

**Correction or proposal**

~~~~text
For successive constants \(s_j\), iterating the two-term inequality gives the family constant \(\prod_j s_j\). To obtain \(t\), require this product to be at least \(t\). At \(t=1\) successive orthogonality does give the same family constant.
~~~~

**Evidence**

~~~~text
Put \(t=|\pi|\in(0,1)\). In the maximum norm let \(u=(1,0,0)\), \(v=(1,\pi,0)\), \(w=(0,1,\pi)\). All three vectors have norm one. The distance from \(v\) to \(Ku\) and that from \(w\) to \(Ku+Kv\) are both \(t\), since the latter span is the first coordinate plane. But \(v-u-\pi w=(0,0,-\pi^2)\) has norm \(t^2<t\).
~~~~

**Scope**  
Used in the resolution argument · lem:c3-action-approximation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BAH2

## RES-BAH3

**Documented** · gap in a proof

Theorem~2.5, proof, p.~258, repeated applications of Lemma~2.3, p.~257.

*Version*  
Extracta Mathematicae 39 (2024), 255--271. \\url{https://matematicas.unex.es/~extracta/Vol-39-2/872\_Babahmed\_J.pdf}.

**Reading or claim**

~~~~text
The basis existence proof applies Lemma~2.3 with the final target \(t\in(0,1)\) at each of its \(n-1\) steps.
~~~~

**Correction or proposal**

~~~~text
For \(n\ge2\) use the real number \(s=t^{1/(n-1)}<1\) in each application of Lemma~2.3. All preceding spans are closed under the standing finite-dimensional complete-field assumptions. The product is \(s^{n-1}=t\). The one-dimensional assertion is immediate.
~~~~

**Evidence**

~~~~text
Each successive distance bound controls the norm of the last vector and the preceding sum by a factor \(t\). Iteration guarantees \(t^{n-1}\), which is smaller than \(t\) for \(n>2\). The three-vector calculation in the preceding theorem realizes this loss.
~~~~

**Scope**  
Used in the resolution argument · lem:c3-action-approximation

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort, Anthropic Claude Opus 5.5 at effort max.

[Source](../../SOURCES.md#src-e4b6e1a477a148) · BAH3
