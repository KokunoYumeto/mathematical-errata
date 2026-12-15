# Melvyn B. Nathanson, \\emph{Problems in Additive Number Theory, VI: Sizes of Sumsets of Finite Sets}; \\url{https://arxiv.org/pdf/2411.02365v5}. See also \\cite{Nathanson2025SumsetSizesV5}.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T6-C5-NATHANSON-V5-RESTRICTED-RANGE

**Documented** · Confirmed missing range restriction in the printed equality for the minimum restricted-sum cardinality; root-reviewed bounded source finding.

Theorem 2, equation (9), printed p.~5; compare the restricted-cardinality definition and the explicit \\(h&gt;k\\) observation on printed p.~2. Repair proof passage on printed pp.~5--6.

*Version*  
arXiv:2411.02365v5, revision 7 March 2025; PDF front-page date 10 March 2025. Actual PDF SHA256 \\path{a0d298249882f782af415b77e092d45b49ae86a37de8d3122671a70a42b95232}. Journal text not inspected.

**Reading or claim**

~~~~text
For every pair of positive integers \(h,k\), an ordered abelian group is asserted to satisfy \(\min\widehat{\mathcal R}_G(h,k)=hk-h^2+1\).
~~~~

**Correction or proposal**

~~~~text
For an ordered abelian group admitting a subset of cardinality \(k\), the corrected formula is \[ \min\widehat{\mathcal R}_G(h,k)= \begin{cases} h(k-h)+1,&1\le h\le k,\\ 0,&h>k. \end{cases} \] The nonempty-domain qualification only avoids taking the minimum of an empty family, for example when the group is trivial and \(k>1\). It is not an additional error finding here. The second case follows directly from the definition. For the first case, list a given set as \(a_1<\cdots<a_k\). If \(h=k\), its only restricted sum is the sum of all its elements. If \(h<k\), for \(1\le i\le k-h\) and \(0\le j\le h\), put \[ s_{i,j}=\sum_{t=i}^{i+h}a_t-a_{i+h-j}. \] Every term belongs to \(\widehat{hA}\). The order is translation invariant, so each block is strictly increasing, and consecutive blocks join at their endpoints: \[ s_{i,0}<\cdots<s_{i,h},\qquad s_{i,h}=s_{i+1,0}\quad(1\le i<k-h). \] Thus the concatenated chain has \(h(k-h)+1\) distinct terms. This is the sliding-sum argument actually present in the primary proof, in our notation; its block index requires the repaired range, with \(h=k\) treated separately. Sharpness is attained by an arithmetic progression \(A=\{0,d,\ldots,(k-1)d\}\), with \(d>0\) if \(k>1\). Its restricted sums correspond to integer sums of \(h\) distinct indices. These fill the interval from \(h(h-1)/2\) to \(h(2k-h-1)/2\). To see there are no gaps, for each \(0\le t\le h(k-h)\), write \(t=hq+r\), \(0\le r<h\), and use the offsets \(q\) repeated \(h-r\) times followed by \(q+1\) repeated \(r\) times, added to the increasing indices \(0,\ldots,h-1\). The resulting indices are strictly increasing and remain between \(0\) and \(k-1\). The endpoint case \(t=h(k-h)\) has \(r=0\). For \(k=1\), the singleton calculation supplies the same formula. This proves sharpness in the corrected range.
~~~~

**Evidence**

~~~~text
For \(G=\mathbb Z\), \(k=2\), \(h=3\), every restricted sumset is empty, hence \(\min\widehat{\mathcal R}_{\mathbb Z}(3,2)=0\), while the printed expression is \(-2\). The actual rendered p.~5 displays the unrestricted quantifier and equality; rendered p.~2 explicitly gives the empty-case observation. The exact finite control independently returns these values.
~~~~

**Scope**  
What still holds: This finding concerns only the stated range of restricted-sum identity (9). It does not challenge ordinary-sum identity (8) or the independently proved B-01178 mixed-sum theorem. No conclusion about unrelated results in the paper is asserted.

**Attribution**  
No blind-discovery, whole-paper audit, human expert review, or failure of a merely negative lower inequality is claimed. The record names 2 model readers of the run, the finder among them. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-a1281ed5952076) · C5-NATHANSON-V5-RESTRICTED-RANGE
