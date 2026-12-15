# The Stacks Project Authors

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T1-C5-SF-STACKS-0BFG-ZERO

**Documented** · MISSING\_NONZERO\_PARAMETER\_WITH\_BOUNDARY\_COUNTEREXAMPLE

Lemma 39.9.8, Tag 0BFG, and surrounding Section 39.9.

*Version*  
Current live primary Tag 0BFG and surrounding Section 39.9 inspected on 13 December 2026; exact retrieval scopes are preserved.

**Reading or claim**

~~~~text
The lemma asserts that multiplication \([d]\) is finite locally free of degree \(d^{2\dim A}\) without an explicit nonzero-integer restriction.
~~~~

**Correction or proposal**

~~~~text
Require \(d\in\mathbb Z\setminus\{0\}\), or \(d\ge1\) for the positive-order formulation. Negative nonzero integers reduce to their absolute values through inversion.
~~~~

**Evidence**

~~~~text
For an elliptic curve and \(d=0\), the fiber above the identity is the whole curve, so \([0]\) is not finite. The source ampleness argument also fails because the zero-th power of the line bundle is trivial.
~~~~

**Scope**  
What still holds: The intended nonzero or positive multiplication theorem and its degree formula remain valid; the positive-order application in unit586 is unchanged.

**Attribution**  
Zero multiplication on a positive-dimensional abelian variety is not finite. The intended positive or nonzero integer statement is valid and is exactly the scope used in the current unit. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-0BFG-ZERO

## T1-C5-SF-STACKS-00UE

**Documented** · LOCAL\_PROOF\_FORMULA\_TYPO\_THEOREM\_VALID

Proposition 10.144.4, Tag 00UE, Step 2; Lemma 10.143.3(8), Tag 00U2.

*Version*  
Live primary Tag 00UE and cited descent Tag 00U2 inspected in the preserved 13 December 2026 source review.

**Reading or claim**

~~~~text
Step 2 writes the base-change identity with \(R\) on the left, although \(S\) is the descended etale algebra.
~~~~

**Correction or proposal**

~~~~text
Use \(S\simeq R\otimes_{R_0}S_0\) in Step 2.
~~~~

**Evidence**

~~~~text
Tag 00U2(8) descends the algebra as \(S\simeq R\otimes_{R_0}S_0\). The relevant prime contracts under \(S_0\to S\), and standard etale localization commutes with the displayed base change. A nontrivial finite separable field extension already distinguishes the algebra from its base.
~~~~

**Scope**  
What still holds: Proposition 10.144.4 and its Noetherian reduction remain valid; the polynomial-ring application already has a Noetherian base.

**Attribution**  
Complete local eleven-step proof and exact descent statement were inspected within the preserved source scopes. The theorem is unaffected. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-00UE

## T1-C5-SF-STACKS-03RP-ZERO

**Documented** · MISSING\_NONZERO\_HYPOTHESIS\_WITH\_BOUNDARY\_COUNTEREXAMPLE

Proposition 39.9.11, Tag 03RP, part (6); compare Definition 03RO and Lemma 0BFH.

*Version*  
Current live primary Tags 03RO, 03RP and 0BFH inspected on 13 December 2026; exact retrieval scopes remain in the root and distinct records.

**Reading or claim**

~~~~text
Part (6) asserts that \(A[n]\) is etale exactly when \(n\) is invertible, without excluding the zero abelian variety permitted by Definition 03RO.
~~~~

**Correction or proposal**

~~~~text
For positive \(n\), state that \(A[n]\) is etale if and only if \(\dim A=0\) or \(n\in k^\times\); equivalently add \(A\ne0\) to the original equivalence.
~~~~

**Evidence**

~~~~text
In characteristic \(p>0\), take \(A=\operatorname{Spec}k\) and \(n=p\). Its kernel is the finite etale trivial group scheme although \(p\) is not a unit. For nonzero \(A\), when the characteristic divides \(n\), the kernel has nonzero tangent space and is not etale.
~~~~

**Scope**  
What still holds: The other assertions are not refuted by this example. The positive-dimensional elliptic and prime-to-characteristic application in unit586 remains valid.

**Attribution**  
The unrestricted only-if implication fails for the zero abelian variety in positive characteristic. The nonzero version and the actual positive-dimensional elliptic application remain valid. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-03RP-ZERO

## T4-IV-SF-C7-crd-sf-stacks-opens

**Documented** · bounded local formula/type correction

Stacks Tag0ECJ, final sentence of proof

*Version*  
Actually retrieved live Stacks proof/section

**Reading or claim**

~~~~text
\subsubsection*{The two open-set symbols in the gluing proof}
\label{crd:sf-stacks-opens}
In the retrieved Stacks Project proof of Tag~0ECJ,
the final equality uses \(i^{-1}(V')\), although
\(i:Z\to X\), \(U'\subset X\), and \(V'\subset Y\)
\citep{StacksClosedPushoutsC7}.
The construction gives \(U'=D(f)\), \(V'=D(g)\)
and \(i^*f=j^*g\). Consequently the correctly
typed equality is
\[
 i^{-1}(U')=D(i^*f)=D(j^*g)=j^{-1}(V').
\]
This repairs that occurrence and preserves the
lemma's stated common inverse image.
The retrieved section comments discuss an earlier
omitted neighborhood condition, not this
particular final symbol.

% READER-PARAGRAPH: errata
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two open-set symbols in the gluing proof}
\label{crd:sf-stacks-opens}
In the retrieved Stacks Project proof of Tag~0ECJ,
the final equality uses \(i^{-1}(V')\), although
\(i:Z\to X\), \(U'\subset X\), and \(V'\subset Y\)
\citep{StacksClosedPushoutsC7}.
The construction gives \(U'=D(f)\), \(V'=D(g)\)
and \(i^*f=j^*g\). Consequently the correctly
typed equality is
\[
 i^{-1}(U')=D(i^*f)=D(j^*g)=j^{-1}(V').
\]
This repairs that occurrence and preserves the
lemma's stated common inverse image.
The retrieved section comments discuss an earlier
omitted neighborhood condition, not this
particular final symbol.

% READER-PARAGRAPH: errata
~~~~

**Evidence**

~~~~text
\subsubsection*{The two open-set symbols in the gluing proof}
\label{crd:sf-stacks-opens}
In the retrieved Stacks Project proof of Tag~0ECJ,
the final equality uses \(i^{-1}(V')\), although
\(i:Z\to X\), \(U'\subset X\), and \(V'\subset Y\)
\citep{StacksClosedPushoutsC7}.
The construction gives \(U'=D(f)\), \(V'=D(g)\)
and \(i^*f=j^*g\). Consequently the correctly
typed equality is
\[
 i^{-1}(U')=D(i^*f)=D(j^*g)=j^{-1}(V').
\]
This repairs that occurrence and preserves the
lemma's stated common inverse image.
The retrieved section comments discuss an earlier
omitted neighborhood condition, not this
particular final symbol.

% READER-PARAGRAPH: errata
~~~~

**Scope**  
What still holds: Wrong target-open symbol; the actual equality of inverse image basic opens is proved.

**Attribution**  
Actually retrieved and read all statements/proofs and six displayed section comments; linked dependencies not read through mere links. General closed gluing credited, exact current theorem proved directly. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C7-crd-sf-stacks-opens

## T1-C5-SF-STACKS-0BXT-TARGET

**Documented** · SOURCE\_TARGET\_OPEN\_LOCUS\_TYPO\_THEOREM\_VALID

Tag0BXT,Lemma33.27.4,last proof paragraph; live primary line26.

*Version*  
Live primary Stacks Tag0BXT read on13December2026.

**Reading or claim**

~~~~text
The final proof paragraph places the descended open \(V\) in \(Y\), then forms \(\nu^{-1}(V)\to V\).
~~~~

**Correction or proposal**

~~~~text
Put the descended open in \(X_{k^\prime}\), the target of \(\nu\).
~~~~

**Evidence**

~~~~text
The geometric open lies in the target \(X_K\); the descent and inverse-image expression require \(V\subset X_{k^\prime}\). Complete proof: records/C5/BASIC29_CURRENT/FINDING_STACKS_0BXT_TARGET_DRAFT_01.tex; exact root/distinct acceptance records are bound by the integration receipt.
~~~~

**Scope**  
What still holds: The normalization theorem and the finite-presentation descent argument remain valid.

**Attribution**  
Exact final-paragraph target typo only; the complete current proof was actually read by both reviewers. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C5-SF-STACKS-0BXT-TARGET
