# A note on the factorization theorem of toric birational maps after Morelli and its toroidal extension

Dan Abramovich, Kenji Matsuki and Suliman Rashid

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## RES-AM1

**Documented** · misprint

Definition 5.3, p. 22, final line. Erratum, item 3, p. 2.

*Version*  
arXiv:math/9803126v2, 11 February 2000, with Kenji Matsuki’s erratum arXiv:math/0006038v1, 5 June 2000

**Reading or claim**

~~~~text
For \(\sum r_i v_i=0\), avoiding a pair of opposite signs is identified with using only rays with \(r_i>0\) or only rays with \(r_i<0\).
~~~~

**Correction or proposal**

~~~~text
Use \(r_i\ge0\) throughout the face or \(r_i\le0\) throughout. This is the convention for the subdivision in Proposition 5.5 and the projection argument here.
~~~~

**Evidence**

~~~~text
Lift \(e_1,e_2,e_1+e_2,e_3\) to heights \(0,0,1,0\) over a positive orthant. The lifts are independent and span a simplicial cone with strictly convex projection and relation \((1,1,-1,0)\) below. Its face on the last ray projects independently and has no opposite signs. It satisfies neither strict sign condition.
~~~~

**Scope**  
Used in the resolution argument · thm:c2-j04-codefinite

**Attribution**  
Matsuki’s erratum, which credits Laurent Bonavero collectively for most miscellaneous corrections Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AM1

**External comparison**  
[Author’s errata](https://arxiv.org/pdf/math/0006038v1#page=2) · Matsuki’s item 3 corrects the common-sign condition in Definition 5.3.

## RES-AM2

**Documented** · gap in a proof

Proposition 7.8, pp. 45–48, in particular (7.8.1) and (7.8.2). Erratum, item 1, p. 1.

*Version*  
arXiv:math/9803126v2, 11 February 2000, with Kenji Matsuki’s erratum arXiv:math/0006038v1, 5 June 2000

**Reading or claim**

~~~~text
The proposed subdivisions preserve condition \((\star)\) in the induction and produce only pointing up circuits.
~~~~

**Correction or proposal**

~~~~text
This defeats the algorithm of Section 7. It does not disprove existence by a different construction. Item 2 of the erratum retains weak factorization using projection desingularization. The present proof uses the face and determinant steps of Section 5.
~~~~

**Evidence**

~~~~text
In Karu’s example subdivide the cone on \(v_1,v_2,v_3\) successively at \(v_1+v_2,v_2+v_3,v_1+v_2+v_3\). The four maximal cones point up. After the two top subdivisions the positive ray projects to \(a+b+c\), where the negatives project to \(a=v_1+v_2,\ b=v_2+v_3,\ c=v_3\). Subdivide the faces on \(a,b\) and \(a,c\). Keeping the ray on \(a\) at each step gives the projected circuit \(a+b+c,\ a,\ a+b,\ a+c\). The sum of the first two equals the sum of the last two. Since \(a,b,c\) are independent this is its unique relation up to scale. It has two positive rays.
~~~~

**Scope**  
Used in the resolution argument · thm:c2-j04-preservation

**Attribution**  
Kalle Karu as credited in Matsuki’s erratum Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-57ce984312b429) · AM2

**External comparison**  
[Author’s errata](https://arxiv.org/pdf/math/0006038v1#page=1) · Item 1 credits Kalle Karu with finding the failure of the strong factorization algorithm. The obstruction is specific to that construction.

## RES-AMR5

**Documented** · misprint

Proposition~5.9, proof, p.~32, positive centre and \\(0=\\#I^-\_1&lt;1=\\#I^+\_1\\), final \\(r\_i=1\\) subcase. Compare Definition~5.2, p.~21. Journal p.~517 and Definition~5.2, pp.~506--507.

*Version*  
arXiv:math/9803126v2, corresponding to Tohoku Math. J. 51 (1999), 489--537. \\url{https://arxiv.org/pdf/math/9803126v2}. Published article: \\url{https://doi.org/10.2748/tmj/1178224717}.

**Reading or claim**

~~~~text
Despite \(r_{\sigma_i^\prime}=1\) and \(b_{\sigma_i^\prime}=0\), the proof assigns the circuit size to the third component and one to the fourth.
~~~~

**Correction or proposal**

~~~~text
Write the two profiles as \((h_\sigma,0,0,0)\). The equality in this subcase and the local comparison survive. Matsuki separately records the failure of the strong-factorization algorithm of Section~7 in item~1 of his erratum. See also Matsuki, \url{https://arxiv.org/abs/math/0006038}.
~~~~

**Evidence**

~~~~text
Definition~5.2 sets \(c=0\) when \(b=0\) and \(d=0\) when \(c=0\). These conditions apply to both profiles in this subcase.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-j04-profile-rigidity

**Attribution**  
Recorded in the prior monograph Appendix B and the circuit calculation following the profile rigidity lemma. The prior Appendix records Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode), Google Gemini 4 Neon at extra high effort. Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-57ce984312b429) · AMR5

**External comparison**  
[Different issue](https://arxiv.org/pdf/math/0006038v1) · The local example concerns a subcase in Proposition 5.9. The three items in Matsuki’s erratum address other passages.

## RES-AMR4

**Documented** · false as stated

Proposition~5.9, proof, pp.~30--31, negative centre, \\(e\_-=1\\), \\(-1\\le r\_i&lt;0\\), displayed count of maximizing deletions. Journal pp.~515--516.

*Version*  
arXiv:math/9803126v2, corresponding to Tohoku Math. J. 51 (1999), 489--537. \\url{https://arxiv.org/pdf/math/9803126v2}. Published article: \\url{https://doi.org/10.2748/tmj/1178224717}.

**Reading or claim**

~~~~text
The count \(r_{\sigma_i^\prime}=r_\sigma-\#I^-_1+1\) includes the deletion of the new ray even when \(-1<r_i<0\).
~~~~

**Correction or proposal**

~~~~text
For \(-1<r_i<0\) the new-ray deletion has normalized weight \(|r_i|<1\). The positive coefficients equal to one are exactly the maximizers, so \(r_{\sigma_i^\prime}=r_\sigma-\#I^-_1\) in the indicated cases. When \(r_i=-1\), its weight is one and the extra summand is present.
~~~~

**Evidence**

~~~~text
Use the four standard lattice vectors in \(\mathbf Z^4\) and \((2,2,-2,-1)\), with heights \(1,0,0,0,0\). The normalized relation is \((1,1,-1,-1/2,-1/2)\). The negative centre \((2,2,-1,0)\) is primitive. Replacing the fourth column gives absolute deletion minors \(1,2,2,1,0\), compared with \(2,2,2,1,1\) before subdivision. There are two new maximizers where the displayed count gives three.
~~~~

**Scope**  
Used in the resolution argument · lem:c2-j04-profile-rigidity

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-57ce984312b429) · AMR4

**External comparison**  
[Different issue](https://arxiv.org/pdf/math/0006038v1) · The local example concerns a subcase in Proposition 5.9. The three items in Matsuki’s erratum address other passages.

## RES-AMR3

**Documented** · false as stated

Proposition~5.9, proof, pp.~30--31, negative centre, \\(r\_i=e\_-=1\\) and a single negative coefficient of absolute value one, with no other negative coefficient. Compare the minors on p.~29. Journal pp.~515--516.

*Version*  
arXiv:math/9803126v2, corresponding to Tohoku Math. J. 51 (1999), 489--537. \\url{https://arxiv.org/pdf/math/9803126v2}. Published article: \\url{https://doi.org/10.2748/tmj/1178224717}.

**Reading or claim**

~~~~text
The subcase assigns one maximizing deletion and \(b_{\sigma_i^\prime}=0\).
~~~~

**Correction or proposal**

~~~~text
Count the deletion of the new ray and the deletion corresponding to the negative coefficient. Thus \(r_{\sigma_i^\prime}=2\), \(b_{\sigma_i^\prime}=1\), and the strict drop occurs at the circuit size. More generally, with \(r_i=e_-=1\) the maximizing count is \(1+\#I^-\).
~~~~

**Evidence**

~~~~text
Take projected columns \((1,0),(0,1),(1,1)\) with heights \(1,0,0\). Their normalized relation is \((1,1,-1)\). The negative centre projects to \((1,1)\). After replacing the first ray, put the new ray first. Deleting each projected column in turn gives absolute determinants \(1,0,1\), so two faces maximize. The profile changes from \((1,1,3,3)\) to \((1,1,2,2)\).
~~~~

**Scope**  
Used in the resolution argument · lem:c2-j04-profile-rigidity

**Attribution**  
Reported or compared by OpenAI GPT-6 Astra (ChatGPT Pro mode). Review attributed to OpenAI GPT-6 Astra (ChatGPT Pro mode), OpenAI GPT-6.2 Astra at reasoning effort ultra, Google Gemini 4 Neon at extra high effort.

[Source](../../SOURCES.md#src-57ce984312b429) · AMR3

**External comparison**  
[Different issue](https://arxiv.org/pdf/math/0006038v1) · The local example concerns a subcase in Proposition 5.9. The three items in Matsuki’s erratum address other passages.
