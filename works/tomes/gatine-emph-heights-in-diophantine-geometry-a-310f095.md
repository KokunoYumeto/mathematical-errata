# Gatine, \\emph{Heights in diophantine geometry: An introduction} \\cite{C5GatineNorthcottNotes}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

9 documented

## T3B-sf-gatine-mahler-measure

**Documented** · Misprint (multiplicative versus logarithmic Mahler normalization).

Definition~3.3 and Lemma~3.4, p.~7

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
Definition~3.3 defines multiplicative Mahler measure as the exponential of an integral, but the next formula gives \(M(T-\alpha)=\log^+|\alpha|\).
~~~~

**Correction or proposal**

~~~~text
Use \[M(T-\alpha)=\max\{1,|\alpha|\},\qquad \log M(T-\alpha)=\log^+|\alpha|.\]
~~~~

**Evidence**

~~~~text
The proof immediately below computes the logarithmic integral. With the stated multiplicative definition, exponentiating that value gives \(\max\{1,|\alpha|\}\). The source image confirms the discrepancy in the formula.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-mahler-measure

## T3B-sf-gatine-integral-unit-ideal

**Documented** · Missing hypothesis (integral coordinates must generate the unit ideal).

Example~2.4 and following coordinate claim, p.~5

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The following claim drops all finite-place contributions on the basis that the coordinates are integral.
~~~~

**Correction or proposal**

~~~~text
To drop all finite-place contributions with this coordinate representation, require the appropriate no-common-ideal condition: the integral coordinates must generate the unit ideal.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[Integral coordinates can have a finite-place contribution]\label{ce:source-gatine-integral-unit-ideal} The integral coordinates \([2:2]\) over \(\mathbb Q\) have local maximum \(|2|_2=1/2\), hence local logarithm \(-\log2\) at the prime two. Integrality alone does not make that contribution zero. \end{counterexample} \sourcecredit{The coordinate claim is in \citet[p.~5]{C5GatineNorthcottNotes}; this is the inherited root observation.}
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
No whole-source certification or new independent-proof credit is claimed. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-integral-unit-ideal

## T3B-sf-gatine-primitive-local-logarithm

**Documented** · Misprint (one in place of zero for the local logarithm).

Example~2.4, p.~5

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
For primitive integral coordinates the display prints \(\max_j\log|x_j|_p=1\).
~~~~

**Correction or proposal**

~~~~text
Replace the displayed local logarithm by \(\max_j\log|x_j|_p=0\).
~~~~

**Evidence**

~~~~text
All the local absolute values are at most one, and primitivity makes at least one equal to one. The maximum absolute value is therefore one and its logarithm is zero.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
No whole-source certification or new independent-proof credit is claimed. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-primitive-local-logarithm

## T3B-sf-gatine-logarithmic-factor

**Documented** · Misprint (the omitted logarithmic factor).

Example~2.6, p.~6

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The example ends with \(h(\alpha)=1/2\) for \(\alpha=1/\sqrt p\), after displaying \(|\alpha|_p=p^{1/2}\).
~~~~

**Correction or proposal**

~~~~text
Insert the factor \(\log p\), so the conclusion reads \(h(1/\sqrt p)=\frac12\log p\).
~~~~

**Evidence**

~~~~text
With the normalized local absolute values on p.~3 and the logarithmic-height definition on p.~5, the displayed local computation gives \[h(1/\sqrt p)=\tfrac12\log p.\] The recorded image confirms the printed value.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-logarithmic-factor

## T3B-sf-gatine-norm-degree-product

**Documented** · Misprint (the norm and inverse-degree normalization in the displayed transition).

Product-formula display, p.~4; normalizations on p.~3

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The transition to the rational places omits the field norm and uses the field-degree exponent with the wrong orientation for the stated normalized absolute values.
~~~~

**Correction or proposal**

~~~~text
Write \[\prod_{v\in\Sigma_K}|x|_v=\left(\prod_{v_0\in\Sigma_{\mathbb Q}}|N_{K/\mathbb Q}(x)|_{v_0}\right)^{1/[K:\mathbb Q]}=1.\]
~~~~

**Evidence**

~~~~text
The source\textquotesingle s normalized absolute values require the norm from \(K\) to \(\mathbb Q\) and the exponent \(1/[K:\mathbb Q]\). Inserting only the norm while retaining the printed positive field-degree exponent does not repair that transition.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
No whole-source certification or new independent-proof credit is claimed. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-norm-degree-product

## T3B-sf-gatine-inversion

**Documented** · Misprint (negation in place of inversion).

Proposition~3.2, proof, p.~7

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The proof replaces \(\alpha\) by \(-\alpha\) while invoking the preceding power rule for exponent \(-1\).
~~~~

**Correction or proposal**

~~~~text
Replace \(-\alpha\) in this step by \(\alpha^{-1}\), under the proposition\textquotesingle s nonzero hypothesis.
~~~~

**Evidence**

~~~~text
Inversion negates every local logarithm and preserves height, giving the lower inequality from the upper one. Negation alone does not negate those logarithms.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-inversion

## T3B-sf-gatine-nonarchimedean-sign

**Documented** · Misprint (the missing nonarchimedean minus sign).

Proposition~3.7, p.~8

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The displayed nonarchimedean formula has a positive sign before \(\frac{[K:\mathbb Q]}d\log|a_d|_v\).
~~~~

**Correction or proposal**

~~~~text
The corrected identity, in the source\textquotesingle s notation, is \[\sum_{\sigma\in G}\log^+|\sigma\alpha|_v=-\frac{[K:\mathbb Q]}d\log|a_d|_v.\] Its sign agrees with the nonarchimedean Gauss-norm identity.
~~~~

**Evidence**

~~~~text
\begin{counterexample}[The nonarchimedean sign at two]\label{ce:source-gatine-nonarchimedean-sign} Take \(K=\mathbb Q\), \(\alpha=1/2\), its primitive minimal polynomial \(2T-1\), and the place \(v=2\). The left side is \(\log2\), while the printed positive-sign right side is \(-\log2\). \end{counterexample} \sourcecredit{The formula being tested is \citet[Proposition~3.7, p.~8]{C5GatineNorthcottNotes}; the rational finite-place control is the inherited source check.}
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. No independent certification of every normalization elsewhere in the notes is claimed. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-nonarchimedean-sign

## T3B-sf-gatine-excluded-conjugate-point

**Documented** · Misprint (the conjugation in the excluded point).

The harmonic-function argument in the Mahler proof, p.~8

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The printed function is \(g(z)=\log|1-\alpha\overline z|\), but its displayed domain excludes \(1/\alpha\).
~~~~

**Correction or proposal**

~~~~text
Exclude \(1/\overline\alpha\), rather than \(1/\alpha\), when \(\alpha\ne0\). The valid identity \(|1-\alpha\overline z|=|z-\alpha|\) on the unit circle remains. For \(|\alpha|<1\) the excluded point lies outside the closed unit disk, so the local mean-value argument is unaffected.
~~~~

**Evidence**

~~~~text
The zero of \(1-\alpha\overline z\), for \(\alpha\ne0\), is \(z=1/\overline\alpha\). An actual detail view confirmed that the function itself contains the bar on \(z\), which text extraction had lost. The earlier allegation that the two boundary functions differ is therefore withdrawn.
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. The final addendum explicitly preserves the withdrawal of the extraction-only harmonic-function allegation. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-excluded-conjugate-point

## T3B-sf-gatine-unit-circle-factor

**Documented** · Misprint (the scalar factor in the unit-circle identity).

The unit-circle case of the Mahler-measure proof, p.~8

*Version*  
Undated author-hosted PDF; SHA-256 \\nolinkurl{b74ba5556ada0afd0d8849380b3b759c9c3dff7347b71e0534ea0f49214a0afa}. The hosting-directory date is not a verified publication year

**Reading or claim**

~~~~text
The proof prints \(|e^{i\theta}-1|=\frac12|\sin(\theta/2)|\).
~~~~

**Correction or proposal**

~~~~text
The identity is \[|e^{i\theta}-1|=2|\sin(\theta/2)|.\] The later standard integral \(-\pi\log2\) is consistent with the factor \(2\).
~~~~

**Evidence**

~~~~text
\begin{counterexample}[The printed unit-circle factor]\label{ce:source-gatine-unit-circle-factor} At \(\theta=\pi\), the left side is \(2\), whereas the printed right side is \(1/2\). \end{counterexample} \sourcecredit{The formula being tested is in \citet[p.~8]{C5GatineNorthcottNotes}; the evaluation is the inherited source check.}
~~~~

**Scope**

~~~~text
What still holds: The current coefficient argument uses only the elementary calculation in Gatine\textquotesingle s Theorem~3.10 under the separately fixed absolute-height/Mahler convention; see Lemma~\ref{lem:alp-height-box}, p.~\pageref{lem:alp-height-box}, and its proof on p.~\pageref{lem:alp-height-box:proof}. It does not import the uncorrected preceding formula.
~~~~

**Attribution**  
This is a local source-aware check, not certification of the notes or an independent height theorem. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:gatine-unit-circle-factor
