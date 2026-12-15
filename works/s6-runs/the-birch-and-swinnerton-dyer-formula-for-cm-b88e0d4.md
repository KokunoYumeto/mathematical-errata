# The Birch and Swinnerton--Dyer Formula for CM Elliptic Curves of Analytic Rank One

Xin Wan, Zerui Xiang, and Ruichen Xu

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

16 documented

## S6A-I-SA-025

**Documented** · Exactness gap in displayed computation

AppendixC.1,p85

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
Decimal output $1.00000000000000$ proves exact analytic BSD quotient1 for $E_{163}^{(2)}$
~~~~

**Correction or proposal**

~~~~text
Give rigorous bounds for derivative, regulator and period plus a proved denominator/separation argument before concluding exact1.
~~~~

**Evidence**

~~~~text
The derivative error return is ignored and regulator/period are floating approximations; no error-bound or separation proof is printed there.
~~~~

**Attribution**  
IE16 proof obligation; no assertion that the true value differs from1. This particular large baseline is not silently substituted for the distinct rationalCM row11. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-025

## S6A-I-SA-015

**Documented** · False general invariance assertion; corrected invariant preserves proof

Lemma2.3 Step3,p7

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$Q(A/F)$ and $\#\Sha(A/F)$ are separately invariant under isogeny
~~~~

**Correction or proposal**

~~~~text
Use $Q(A/F)/\#\Sha(A/F)$; restriction of scalars and multiplicativity give $\Delta_p(E/K)=2\Delta_p(E/\mathbb Q)$.
~~~~

**Evidence**

~~~~text
Isogenous $66b1=[1,1,1,-2,-1]$ and $66b3=[1,1,1,-352,-2689]$ have $\#\Sha=1,4$ by pinned Cremona rows and Miller Theorem1.2,p2 outside Table9,p23.
~~~~

**Attribution**  
IE16 local repair. The66b pair refutes general individual isogeny invariance; no claim these curves haveCM. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-015

## S6A-I-SA-021

**Documented** · Omitted sum in statement

Proposition13.10,p68

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
A single point height equals the class-averaged right side
~~~~

**Correction or proposal**

~~~~text
Insert $\sum_{a\in\mathcal D}$ on the statement left side.
~~~~

**Evidence**

~~~~text
The proof equation(13.125) explicitly contains the sum over $\mathcal D$.
~~~~

**Attribution**  
IE16 local repair; full proof of external height identity remains separate. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-021

## S6A-I-SA-019

**Documented** · Omitted sum

Proposition13.9 consequence,p67

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
A pointwise Mellin value equals the ideal-class theta sum
~~~~

**Correction or proposal**

~~~~text
Insert $\sum_{a\in\mathcal D}$ on the consequence left side.
~~~~

**Evidence**

~~~~text
The preceding pointwise relation and equation(13.123) give the consequence only after summing over $a\in\mathcal D$.
~~~~

**Attribution**  
IE16 preserves final combination in13.6; imported Mellin/Waldspurger identities unverified in full. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-019

## S6A-I-SA-020

**Documented** · Reciprocal factor reversed

Proposition13.9 proof,p67

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$\mathcal M=D(g_f)\mathcal F$
~~~~

**Correction or proposal**

~~~~text
Use $\mathcal M=D(g_f)^{-1}\mathcal F$; $D(\iota(a)\varsigma_f)=\operatorname{Nm}(a)^{-1}$ then restores the first pointwise statement.
~~~~

**Evidence**

~~~~text
The complete displayed Fourier expansions are $\mathcal M=w\sum b_nq^n/n$ and $\mathcal F=D(g_f)w\sum b_nq^n/n$.
~~~~

**Attribution**  
IE16 bounded algebraic repair; final normalization requires imported identities separately. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-020

## S6A-I-SA-023

**Documented** · False division-field disjointness

Proposition15.4 proof,pp72--73

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$K\cap\mathbb Q(E[p])=\mathbb Q$ for inert $p\ge3$
~~~~

**Correction or proposal**

~~~~text
Use only $K\cap\mathbb Q(\mu_p)=\mathbb Q$: its unique quadratic subfield is ramified at$p$, whereas$K$ is not. This gives restricted determinant surjectivity.
~~~~

**Evidence**

~~~~text
Faithful CM scalars identify $\mathcal O/p\mathcal O=\mathbb F_{p^2}$; every element outside $G_K$ conjugates scalars nontrivially and cannot act trivially, so $K\subseteq\mathbb Q(E[p])$.
~~~~

**Attribution**  
IE16 repairs the determinant step; does not certify every other global irreducibility/use hypothesis. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-023

## S6A-I-SA-016

**Documented** · Incompatible finite group claim

Remark6.2,p34

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$X_8(\mathbb Q)\cong\mathbb Z\oplus\mathbb Z/2$ and $\operatorname{Sel}_2(X_8/\mathbb Q)\cong\mathbb Z/2$
~~~~

**Correction or proposal**

~~~~text
Replace the printed order-two Selmer claim by a group containing the order-four global Kummer image.
~~~~

**Evidence**

~~~~text
$X_8:y^2=x^3+8$ has $T=(-2,0)$ and $P=(1,3)$, $2P=(-7/4,-13/8)$. Lutz--Nagell makes $P$ nontorsion; Kummer injection forces at least4 Selmer elements.
~~~~

**Attribution**  
IE16 bounded contradiction; intended BSD value not refuted. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-016

## S6A-I-SA-024

**Documented** · Wrong printed Weierstrass equation

Table9 first model,p73

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$1728.n4:y^2+y=x^3+2$ has conductor $2^6 3^3$
~~~~

**Correction or proposal**

~~~~text
Use $y^2=x^3+2$, consistent with the same representative in Table3.
~~~~

**Evidence**

~~~~text
Exact invariants give $\Delta=-27(1+4\cdot2)^2=-2187=-3^7$, hence good reduction at2.
~~~~

**Attribution**  
IE16 bounded coefficient correction; no floating identification. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-024

## S6A-I-SA-022

**Documented** · Extraneous single epsilon equality

Theorem13.1 proof,p69

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$\epsilon(\Pi,\psi)\epsilon(\Pi^\vee,\psi^{-1})=\epsilon(\Pi,\psi)=1$
~~~~

**Correction or proposal**

~~~~text
Delete the intervening single-factor equality; retain product1 and deduce square1.
~~~~

**Evidence**

~~~~text
The functional equation gives the product1; self-duality and trivial central character give $\epsilon^2=1$, allowing either sign. A Steinberg local sign can be $-1$.
~~~~

**Attribution**  
IE16 exact displayed repair; final local-unit conclusion preserved. Both originalp69 actually viewed. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-022

## S6A-I-SA-018

**Documented** · Mismatched deRham realizations

\\S8.1.3,p39

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
$\omega^\vee=b_\rho d_0$ in ramified character case
~~~~

**Correction or proposal**

~~~~text
Write $\omega^\vee=b_\rho d_\rho$ with $\Theta_\rho(d_\rho)=d_0$.
~~~~

**Evidence**

~~~~text
$d_\rho\in D_{\rm dR}(V)$ whereas $d_0$ is its image under $\Theta_\rho$ in the untwisted realization.
~~~~

**Attribution**  
IE16 local repair only. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-018

## S6A-I-SA-017

**Documented** · Opposite Tate twist

\\S8.1.3,pp38--39

*Version*  
arXiv2611.29641v1;22November2026;PDF24November2026

**Reading or claim**

~~~~text
Untwisting $V=U(1)\rho^{-1}$ uses $L(1)$ and $te_1$
~~~~

**Correction or proposal**

~~~~text
Use $L(-1)$ and $te_{-1}$.
~~~~

**Evidence**

~~~~text
Tensoring explicitly gives $V\otimes L(-1)\otimes L(\rho)=U$; the subsequent definition of $d_0$ already uses $te_{-1}$.
~~~~

**Attribution**  
IE16 local basis normalization; imported regulator proof remains separate. The record points to check records of the run that this catalogue does not reproduce. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-017

## S6A-I-SA-034

**Documented** · coefficient-space notation

p11 (3.24)

*Version*  
arXiv2611.29641v1

**Reading or claim**

~~~~text
Target printed \(Q\otimes_{\mathcal O_L}V\).
~~~~

**Correction or proposal**

~~~~text
Use \(Q\otimes_{\mathcal O_L}L\).
~~~~

**Evidence**

~~~~text
The preceding lattice definition and (3.25) have \(Q\otimes_{\mathcal O_L}L\); the source representation is not the scalar field.
~~~~

**Attribution**  
Same IE16 cluster; local correction only. Check recorded: Both model readers actual p11 and source definitions. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-034

## S6A-I-SA-035

**Documented** · torsion object and coefficient projection

p12 local Kummer condition

*Version*  
arXiv2611.29641v1

**Reading or claim**

~~~~text
Kummer torsion printed \(A[p^\nu]\) and scalar extension omitted.
~~~~

**Correction or proposal**

~~~~text
Use \(E[p^\nu]\) and \(U_v^+(T)=(E(K_v)^{\wedge}_p\otimes_{R_p,\sigma}\mathcal O_L)[-1]\).
~~~~

**Evidence**

~~~~text
The curve is \(E\), and (2.3) chooses \(T=T_pE\otimes_{R_p,\sigma}\mathcal O_L\).
~~~~

**Attribution**  
Same IE16 cluster; flat extension carries the same Kummer map. Check recorded: Both model readers actual p12 and p5 coefficients. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-035

## S6A-I-SA-036

**Documented** · misplaced parenthesis

p15 Lemma3.11

*Version*  
arXiv2611.29641v1

**Reading or claim**

~~~~text
Torsion group printed \(E(K_p[p^\infty])\).
~~~~

**Correction or proposal**

~~~~text
Use \(E(K_p)[p^\infty]\).
~~~~

**Evidence**

~~~~text
The local group of points is formed before its torsion subgroup.
~~~~

**Attribution**  
Same IE16 cluster; notation only. Check recorded: Both model readers actual p15. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-036

## S6A-I-SA-037

**Documented** · local/global lattice mismatch

p16 before (3.37)

*Version*  
arXiv2611.29641v1

**Reading or claim**

~~~~text
First term printed global \(H^1_+(K,T)\).
~~~~

**Correction or proposal**

~~~~text
Use local saturated \(H^1_+(K_p,T)_{\rm tf}\); exact sequence \(0\to A_+\to A/A_-\to A/(A_++A_-)\to0\).
~~~~

**Evidence**

~~~~text
For \(A=\mathcal O_L^2\), local summands give zero quotient, while replacing first summand by \(\varpi_L\mathcal O_Le_1\) adds a nonzero index.
~~~~

**Attribution**  
Same IE16 cluster; separates the local index from the global localization index. Check recorded: Both model readers actual p16; exact quotient proof. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-037

## S6A-I-SA-038

**Documented** · local/global notation

p18 after (3.43)

*Version*  
arXiv2611.29641v1

**Reading or claim**

~~~~text
Conjugate local group has global \(K\) on the right.
~~~~

**Correction or proposal**

~~~~text
Use \(H^1_+(K_p,T^\dagger)\simeq H^1_+(K_p,T)^c\).
~~~~

**Evidence**

~~~~text
Conjugation transports the local decomposition over \(K_p\).
~~~~

**Attribution**  
Same IE16 cluster; adjacent global equality remains global. Check recorded: Both model readers actual p18. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-cc65527329b3e8) · I-SA-038
