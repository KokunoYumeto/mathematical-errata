# Batubara, Garzella and Pan, K3 surfaces of any Artin–Mazur height over finite fields

Ryan Batubara, Jack J. Garzella, Alex Pan

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T1-C6-SF-BGP-CARTIER-DEGREE

**Documented** · local formula correction

Opening of Section 4, printed p. 8

*Version*  
arXiv:2502.12428v3, 11 July 2025; PDF title-page date 20 July 2025; SHA256 a8afd9d31a49e86ef80cb14a610e99bab0debc9def873409c51e6dc520d3989c

**Reading or claim**

~~~~text
For \(S=k[x_1,\ldots,x_n]\), the displayed output degree is \((d+D-n-1)/p\).
~~~~

**Correction or proposal**

~~~~text
Use \(d^{\prime}=(d+D-n(p-1))/p\). This is obtained directly from the defining exponent formula for the Cartier extractor.
~~~~

**Evidence**

~~~~text
A surviving monomial of degree \(d+D\) loses \(p-1\) in each of the \(n\) exponents before division by \(p\). For \(p=3,n=4,d=8,D=24\), the correct output degree is \(8\), while the printed expression gives \(9\).
~~~~

**Scope**  
What still holds: The degree-preserving specialization in Section 3.4 and the prime-field finite-matrix height criterion agree with the corrected formula. Later implementations are outside the inspected scope.

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-BGP-CARTIER-DEGREE

## T1-C6-SF-BGP-WITT-SIGN

**Documented** · local formula correction

Remark 2.11, printed p. 3

*Version*  
arXiv:2502.12428v3, 11 July 2025; PDF title-page date 20 July 2025; SHA256 a8afd9d31a49e86ef80cb14a610e99bab0debc9def873409c51e6dc520d3989c

**Reading or claim**

~~~~text
The displayed second Witt-addition coordinate uses a positive divided cross term.
~~~~

**Correction or proposal**

~~~~text
Use \(S_1=X_1+Y_1-((X_0+Y_0)^p-X_0^p-Y_0^p)/p\). This follows by substituting \(S_0=X_0+Y_0\) into the ghost identity and solving for \(pS_1\).
~~~~

**Evidence**

~~~~text
The ghost identity for \(w_1(X_0,X_1)=X_0^p+pX_1\) forces the opposite sign. At \(p=3\), adding \((1,0)\) to itself gives \((2,1)\), whereas the printed formula gives \((2,2)\).
~~~~

**Scope**

~~~~text
What still holds: Proposition 3.2 retains its positive formula for \(\Delta_1\): that operation is \((f,0)-\sum(m,0)\), whose second ghost component is \(f^p-\sum m^p\). The prime-field height algorithm uses this latter difference.
~~~~

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-BGP-WITT-SIGN

## T1-C6-SF-BGP-CYCLOTOMIC-DEGREE

**Documented** · local formula correction

Remark 3.4, printed p. 5

*Version*  
arXiv:2502.12428v3, 11 July 2025; PDF title-page date 20 July 2025; SHA256 a8afd9d31a49e86ef80cb14a610e99bab0debc9def873409c51e6dc520d3989c

**Reading or claim**

~~~~text
After proposing \(\mathbb Z[\zeta_{q-1}]\), the text assigns the cyclotomic extension degree \(\varphi(q)\).
~~~~

**Correction or proposal**

~~~~text
The degree of the stated cyclotomic field is \(\varphi(q-1)\). Replace the displayed degree accordingly.
~~~~

**Evidence**

~~~~text
For \(q=9\), the proposed field is \(\mathbb Q(\zeta_8)\), of degree \(4\), whereas \(\varphi(9)=6\).
~~~~

**Scope**  
What still holds: The prime-field integer-lift assertion used in the height algorithm is unchanged. No general extension-field implementation or performance claim is certified by this correction.

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-BGP-CYCLOTOMIC-DEGREE

## T1-C6-SF-BGP-WITT-DIGITS

**Documented** · local formula correction

Warning 2.3, printed p. 3

*Version*  
arXiv:2502.12428v3, 11 July 2025; PDF title-page date 20 July 2025; SHA256 a8afd9d31a49e86ef80cb14a610e99bab0debc9def873409c51e6dc520d3989c

**Reading or claim**

~~~~text
The displayed conversion treats ordinary integer base-\(p\) digits as though their stated powers were Witt coordinates.
~~~~

**Correction or proposal**

~~~~text
Use the Teichm\"uller expansion instead of ordinary integer representatives. Over \(\mathbb F_p\), the expansion \(\sum_i p^i[a_i]\) has Witt coordinates \((a_0,a_1,\ldots)\). For this example \([2]=-1\pmod9\), so \([2]+3[1]=2\pmod9\).
~~~~

**Evidence**

~~~~text
In \(W_2(\mathbb F_3)\simeq\mathbb Z/9\mathbb Z\), the integer \(2=1+1\) has coordinates \((2,1)\). Its ordinary base-\(3\) digits start \((2,0)\); raising the second zero digit to a power still gives zero.
~~~~

**Scope**  
What still holds: This background conversion is not used in the height proof printed here. The divided-difference formula and prime-field Cartier calculation remain valid.

**Attribution**  
The full-paper audit and software tests are not claimed. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d1a3eb302a2295) · C6-SF-BGP-WITT-DIGITS
