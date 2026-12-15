# Barr and Wells, Toposes, Triples and Theories, authors’ edition 1.3, April 5, 2019

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## AIR-f312-bwreflect

**Documented** · Incorrect transformation and variables

§1.9, Exercise REFL(c), p. 54, PDF p. 68

*Version*  
Barr and Wells, Toposes, Triples and Theories, authors’ edition 1.3, April 5, 2019

**Reading or claim**

~~~~text
The proposed test for membership up to isomorphism in a reflective subcategory uses a counit \(ILD'\to D'\) and compares \(\operatorname{Hom}(D',D)\) with \(\operatorname{Hom}(ILD',D)\).
~~~~

**Correction or proposal**

~~~~text
Precomposition by each unit \(A\to ILA\) must give a bijection \(\operatorname{Hom}(ILA,C)\to\operatorname{Hom}(A,C)\). This holds by adjunction for objects in the image. At \(A=C\) it gives a retraction of the unit. The other composite is the identity by uniqueness of the factorization to \(ILC\). The orthogonal reflection argument is unaffected.
~~~~

**Evidence**

~~~~text
The object \(C\) under test never occurs. The counit \(LI\to\operatorname{Id}\) acts on the smaller category. In the reflection of groups into abelian groups the counit is invertible on every abelian group, yet the nonabelian group \(S_3\) cannot lie in the image.
~~~~

**Attribution**  
Check recorded: Checked on the printed page and by the group test in code/reflective.py. The 312 reader independently rechecked the printed typo, necessity and sufficiency. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f312:bwreflect
