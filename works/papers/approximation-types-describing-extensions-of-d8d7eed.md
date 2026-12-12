# Approximation types describing extensions of valuations to rational function fields

F.-V. Kuhlmann

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-E18

**Reported** · source qualification

Lemma 3.15, p. 23

*Version*  
Preprint

**Reading or claim**

~~~~text
**Exact defect:** the lemma takes an arbitrary polynomial f whose value is not fixed by an algebraic immediate approximation type and an arbitrary root a. Its proof finds another root a_i realizing the type, then asserts an automorphism of the algebraic closure over K carrying a to a_i. Roots in different irreducible factors need not be conjugate.
~~~~

**Evidence**

~~~~text
**Concrete counterexample:** take K=Q with v_3 and the Newton family a_0=1, a_(n+1)=(a_n+7/a_n)/2 from section m08. Its limit theta in Q_3 satisfies theta^2=7 and is not rational. The associated immediate approximation type has empty intersection in Q. Set f(X)=X(X^2-7). Each a_n is a 3-adic unit, so v_3(f(a_n))=v_3(a_n^2-7)=2^n, which is not eventually constant. Yet the permitted root a=0 lies in Q, so K(a)=Q and no extension of the valuation can make a realize this type. For example all a_n are 1 modulo 3 while v_3(0-a_n)=0, below every displayed positive approximation radius.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 18 · lines 156–158
