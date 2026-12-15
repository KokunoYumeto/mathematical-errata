# Companion to Functional Analysis

John M. Erdman

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## OA7-C7-2286-01

**Documented** · missing properness qualification under the explicit nonzero-identity convention

Proposition12.2.3, p.127, compared with Definition2.1.6, p.20, Definitions5.7.9–10, p.65, and Definition12.2.1, p.127.

*Version*  
Erdman, J. M. (2013, May23 version; copyright2012). Companion to Functional Analysis. Portland State University. · 23 May2013 version · Portland State University; copyright2012

**Reading or claim**

~~~~text
Proposition12.2.3 states that an ideal \(J\) is modular if and only if \(A/J\) is unital. The definition of modularity allows \(J=A\), while the book explicitly requires a unital algebra to have an identity different from zero.
~~~~

**Correction or proposal**

~~~~text
Under the book’s nonzero-identity convention, add that \(J\) is proper. Then a modular representative \(u\) gives the identity \(u+J\), and this class is nonzero: if \(u\in J\), the congruence \(x-xu\in J\) would force every \(x\in J\), contradicting properness. Conversely an identity in \(A/J\) has a representative \(u\) and gives both modular congruences. Alternatively, explicitly allow the zero algebra to be unital with identity zero, as the current course definition does.
~~~~

**Evidence**

~~~~text
Take \(A=\mathbb C\) and \(J=A\). The whole algebra is explicitly included among ideals in Definition5.7.9. With \(u=1\), both \(xu-x\) and \(ux-x\) belong to \(J\) for every \(x\), so Definition12.2.1 makes \(J\) modular. The quotient \(A/J=\{0\}\) has no nonzero element and is therefore not unital under Definition2.1.6. This is a clash between two stated conventions, rather than an ambiguity about the algebraic quotient calculation.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2286-01

## OA7-C7-2286-02

**Documented** · missing one-sided ideal category in the quasi-inverse criterion

Proposition12.2.9, p.127, with the standing two-sided-ideal Convention5.7.10, p.65, and left/right quasi-inverse Definition12.1.12, p.126.

*Version*  
Erdman, J. M. (2013, May23 version; copyright2012). Companion to Functional Analysis. Portland State University. · 23 May2013 version · Portland State University; copyright2012

**Reading or claim**

~~~~text
The proposition tests the existence of a left or right quasi-inverse against maximal modular ideals without specifying their side. The standing convention makes such ideals two-sided. The correct one-sided criterion requires maximal modular left ideals for a left quasi-inverse and maximal modular right ideals for a right quasi-inverse.
~~~~

**Correction or proposal**

~~~~text
Insert left (respectively right) before the maximal modular ideal in the corresponding criterion. For the left case, set \(J=\{x-xa:x\in A\}\). It is a left ideal and \(a\) is a right unit modulo \(J\). If no left quasi-inverse exists, then \(a\notin J\): an equality \(a=x-xa\) would make \(-x\) a left quasi-inverse. Thus \(J\) is proper, and extending it to a maximal modular left ideal gives the required obstruction. Conversely, if \(ba=a+b\) and \(a\) is a right unit modulo a proper left ideal \(M\), then \(b-ba=-a\in M\), so \(a\in M\); the right-unit congruence then forces \(M=A\), a contradiction. Reverse all multiplication orders for the right case.
~~~~

**Evidence**

~~~~text
Use \(A=M_2(\mathbb C)\) with its usual operator norm and \(a=\operatorname{diag}(1,0)\). Every nonzero two-sided ideal contains every matrix unit: if \(x_{ij}\ne0\) for one of its matrices, then \(E_{ki}xE_{jl}=x_{ij}E_{kl}\). Thus the only proper maximal two-sided ideal is \(\{0\}\), which is modular. Since \(a\ne1\), it is neither a right nor a left identity modulo that ideal. However no left quasi-inverse \(b\) exists: \(ba=a+b\) would imply \((1-b)(1-a)=1\), impossible because \(1-a\) annihilates the first standard basis vector. The analogous right equation is likewise impossible. Hence the printed two-sided reading gives a true test condition for an element without either required quasi-inverse.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2286-02
