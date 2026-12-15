# Greenfeld and Tao, arXiv:2309.09504v2

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

7 documented

## AIR-f155-dilate

**Documented** · normalization required

Corollary 4.10 p. 25, TeX 812–821, compared to pp. 22–23 and TeX 834

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
As a standalone claim, all nonconstant columns stay nonconstant upon restricting rows to multiples of \(p\).
~~~~

**Correction or proposal**

~~~~text
Shear first so the primary form is \(Bm\). The induction on p. 25 uses the normalized situation. The column indices at the end of the proof are \(0,\ldots,N-1\).
~~~~

**Evidence**

~~~~text
For \(p>48,p^2\mid N\), the shifted digit array \(F(n,m)=f(m+1)\) has nonconstant columns and obeys the rule by Theorem 4.6(i), but \(F(n,pm)=1\).
~~~~

**Attribution**  
Check recorded: 249 compared the formal hypotheses with the surrounding induction, proved normalized descent and checked the translated counterexample. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:dilate

## AIR-f155-digitindices

**Documented** · terminology and index conventions

Definition 4.1 p. 13, proof of Theorem 4.7 p. 21 after (4.9), proof of Corollary 4.10 p. 25, TeX 507, 698, 821

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
The inverse limit is called the ring of \(p\)-adic numbers and the two column ranges start at one.
~~~~

**Correction or proposal**

~~~~text
Read \(p\)-adic integers and index each diagonal and column test by \(0\le n<N\). The extension proof and normalized rescaling use exactly these ranges.
~~~~

**Evidence**

~~~~text
The given inverse limit contains no reciprocal of \(p\). The board in Definition 3.1 has columns \(0\) through \(N-1\), excluding \(N\).
~~~~

**Attribution**  
Check recorded: 252 flagged these passages. 249 compared all three with the definitions and recalculated both endpoints. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:digitindices

## AIR-f155-digitproduct

**Documented** · exact zero exception

Proof of Theorem 4.6(i) p. 17, final display and TeX 610–612, compared to (4.1) p. 14

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
The proof factors \(B\) out of \(f_p(An+Bm+C)\) at every cell.
~~~~

**Correction or proposal**

~~~~text
Use (4.1) only off exact zeros. Every column takes all nonzero residues already on inputs of valuation zero. Neither conclusion of (i) changes.
~~~~

**Evidence**

~~~~text
At \(A=C=0,B=2,m=0\) the left digit is \(f_p(0)=1\) and the displayed product is \(f_p(2)f_p(0)=2\).
~~~~

**Attribution**  
Check recorded: 249 checked the original convention and the product on and off the exceptional locus. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:digitproduct

## AIR-f155-shearmod

**Documented** · insufficient stated precision

Proof of Theorem 4.9 p. 25, paragraph preceding (4.23), TeX 828–834

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
Matching the affine forms modulo \(p^r\) is used to read the first digit through valuation \(r\).
~~~~

**Correction or proposal**

~~~~text
Choose \(D,E\) modulo \(p^{r+1}\) using the unit \(B^{(r)}\). This validates (4.23) and leaves the theorem intact.
~~~~

**Evidence**

~~~~text
For \(m=p^r\), the forms \(m\) and \(m+p^r\) agree modulo \(p^r\) yet have first digits \(1,2\).
~~~~

**Attribution**  
Check recorded: 249 checked the substitution and the stronger congruence. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:shearmod

## AIR-f155-digitdiff

**Documented** · missing congruence hypothesis

Remark 4.11 p. 27, first difference, TeX 881–882

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
The first difference equals \(c\) whenever both indices differ from \(Dn+E\).
~~~~

**Correction or proposal**

~~~~text
Avoid the two forbidden residues modulo \(p\). Parameter uniqueness stands.
~~~~

**Evidence**

~~~~text
At \(c=1,D=E=0,m=p\) the two values are one and the difference is zero.
~~~~

**Attribution**  
Check recorded: 249 recomputed both digits directly and checked the parameter proof by descent. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:digitdiff

## AIR-f155-digitsign

**Documented** · sign error

Remark 4.11 p. 27, last display, TeX 883–884

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
With \(h_{n,m}=(m-Dn-E)/p^{r-1}\), the digit involves \(h-h_{n,m}\).
~~~~

**Correction or proposal**

~~~~text
Read the residue of the sum whenever it is nonzero. The excluded residue is \(-h_{n,m}\). This still recovers each parameter.
~~~~

**Evidence**

~~~~text
Dividing \(m+p^{r-1}h-Dn-E\) by \(p^{r-1}\) gives \(h+h_{n,m}\).
~~~~

**Attribution**  
Check recorded: 249 checked the definition, substitution and excluded class. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f155:digitsign

## AIR-f155-singular

**Documented** · unrecorded data at zeros

Remark 4.11 pp. 26–27, TeX 880–884

*Version*  
Greenfeld and Tao, arXiv:2309.09504v2

**Reading or claim**

~~~~text
Uniqueness of the triple is said to give a one-to-one correspondence with solutions having nonconstant columns.
~~~~

**Correction or proposal**

~~~~text
Both arrays have the same triple. Record entries on the exact zero set with the one possible full line constraint. Theorem 4.6(ii) excludes exact zeros as required.
~~~~

**Evidence**

~~~~text
At \(c=1,D=E=0\), change the entire zero row from one to two. Every nonzero line has its prescribed entries still and the zero line remains allowed.
~~~~

**Attribution**

~~~~text
Check recorded: 249 checked both directions by reducing line coefficients modulo \(p^2\) in f155:arith. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-2746780359373b) · f155:singular
