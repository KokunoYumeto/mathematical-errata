# Kawakami, Takamatsu and Yoshikawa, Fedder type criteria for quasi-F-splitting I

Tatsuro Kawakami, Teppei Takamatsu, Shou Yoshikawa

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

6 documented

## T1-C6-SF-KTY-CLAIM512-INDEX

**Documented** · local formula correction

Claim 5.12, displayed recursion, printed p. 39

*Version*  
arXiv:2204.10076v3, 21 November 2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The claim writes \(g_{i+1}^{\prime}=\theta(F_*g_i^{\prime})+a_i f^{p-1}\).
~~~~

**Correction or proposal**

~~~~text
The claimed recursion must be \(g_{i+1}^{\prime}=\theta(F_*g_i^{\prime})+a_{i+1}f^{p-1}\). The subsequent induction and final expansion already use this indexing.
~~~~

**Evidence**

~~~~text
The proof constructs \(g_i^{\prime}=\theta(F_*g_{i-1}^{\prime})+a_i f^{p-1}\). Shifting this proved equality by one changes the coefficient index to \(i+1\).
~~~~

**Scope**  
What still holds: The induction and the criterion are preserved with this local index correction.

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-CLAIM512-INDEX

## T1-C6-SF-KTY-CLAIM512-MEMBERSHIP

**Documented** · local formula correction

Claim 5.12, first proof paragraph, printed p. 39

*Version*  
arXiv:2204.10076v3, 21 November 2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The first proof paragraph asserts \(g_1^{\prime}\notin\mathfrak m^{[p]}\) immediately before concluding that its Cartier image is zero.
~~~~

**Correction or proposal**

~~~~text
Replace the nonmembership sign by \(g_1^{\prime}\in\mathfrak m^{[p]}\). This is the membership already implied by the hypotheses used in that paragraph.
~~~~

**Evidence**

~~~~text
At this point the height is at least two and \(g_1^{\prime}=a_1f^{p-1}\in I_1\subseteq\mathfrak m^{[p]}\). The preceding degree condition then makes its Cartier image zero, as required.
~~~~

**Scope**  
What still holds: The corrected line supplies the stated induction base. Theorem 5.8 and the projective criterion used for the height algorithm retain their conclusions.

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-CLAIM512-MEMBERSHIP

## T1-C6-SF-KTY-MONOMIAL-SCOPE

**Documented** · local formula/scope correction

Claim6.9, p43; Definition6.4 and Lemma6.6, p42

*Version*  
arXiv2204.10076v3, 21 November2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The monomial characterization is stated for arbitrary \(\alpha\in S\), without a homogeneous-degree restriction.
~~~~

**Correction or proposal**

~~~~text
The intended application is to monomials of degree \(N\), as in Lemma6.6. State that restriction. At the first stage, a degree-\(N\) monomial in \(N\) variables survives modulo \(\mathfrak m^{[2]}\) precisely when every exponent is one. The unrestricted statement is false.
~~~~

**Evidence**

~~~~text
Take \(\alpha=1\) and \(r=1\). Definition6.4 gives \(\operatorname{ht}_f(1)=1\), because \(1\notin\mathfrak m^{[2]}\), but the characterized monomial is the product of all coordinates.
~~~~

**Scope**  
What still holds: These local corrections preserve the defining family and repair the stated local argument. The full Example6.7 height proof is not certified by this finding; the present prime-field seed has its own complete proof.

**Attribution**  
No independent second check or whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-MONOMIAL-SCOPE

## T1-C6-SF-KTY-CUBIC

**Documented** · local formula/scope correction

Example6.7, p43, height computation at the first parameter value

*Version*  
arXiv2204.10076v3, 21 November2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The displayed specialization is \(a^3+b^3+b^3\).
~~~~

**Correction or proposal**

~~~~text
Replace the last \(b^3\) by \(c^3\). The defining family and the preceding smoothness proof are unchanged.
~~~~

**Evidence**

~~~~text
In characteristic two that expression equals \(a^3\), whereas the defining equation on the same page specializes to \(a^3+b^3+c^3\).
~~~~

**Scope**  
What still holds: These local corrections preserve the defining family and repair the stated local argument. The full Example6.7 height proof is not certified by this finding; the present prime-field seed has its own complete proof.

**Attribution**  
No independent second check or whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-CUBIC

## T1-C6-SF-KTY-QUINTIC

**Documented** · local formula/scope correction

Example6.7, p44, specialization at the second parameter value

*Version*  
arXiv2204.10076v3, 21 November2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The parentheses contain \(c^2x_1x_2+b x_1^2x_2^2\).
~~~~

**Correction or proposal**

~~~~text
Delete the extra \(b\) before \(x_1^2x_2^2\). This restores the stated general equation; no change to the family is needed.
~~~~

**Evidence**

~~~~text
After multiplication by \(b+c\), the second summand has degree six, whereas the family is homogeneous of degree five. Substitution in the general definition gives \(c^2x_1x_2+x_1^2x_2^2\).
~~~~

**Scope**  
What still holds: These local corrections preserve the defining family and repair the stated local argument. The full Example6.7 height proof is not certified by this finding; the present prime-field seed has its own complete proof.

**Attribution**  
No independent second check or whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-QUINTIC

## T1-C6-SF-KTY-ODD-PARITY

**Documented** · local formula/scope correction

Lemma6.6, p42, displayed hypothesis and first proof paragraph, p43

*Version*  
arXiv2204.10076v3, 21 November2025; SHA256 1973538614225f6dc228f3ff4523ba5f55e56e1c63fd67d697a9d0183f41b94b

**Reading or claim**

~~~~text
The odd-cardinality condition omits the height value being counted; the next paragraph uses an inequality with the surviving monomial \(v\) where survival is required.
~~~~

**Correction or proposal**

~~~~text
Use \(h=\min_i\operatorname{ht}_f(M_i)\), with \(\#\{i:\operatorname{ht}_f(M_i)=h\}\) odd, and compare the iterates modulo \(\mathfrak m^{[2]}\). Their degree is \(N\), so the quotient has just the surviving degree-\(N\) monomial \(v\). The sum has zero residue at earlier stages and residue \(v\) at stage \(h\). This proves the corrected lemma.
~~~~

**Evidence**

~~~~text
Already for \(h=1\) and \(M=v\), the height is one and the iterate equals \(v\), so the printed inequality cannot characterize that height. Higher iterates may also have terms in \(\mathfrak m^{[2]}\).
~~~~

**Scope**  
What still holds: These local corrections preserve the defining family and repair the stated local argument. The full Example6.7 height proof is not certified by this finding; the present prime-field seed has its own complete proof.

**Attribution**  
No independent second check or whole-paper audit claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-KTY-ODD-PARITY
