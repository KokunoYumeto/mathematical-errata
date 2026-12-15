# The Stacks Project, Section31.18, Norms

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## TT-C6-SF-STACKS-0BCX-POINT

**Documented** · wrong point symbol

Lemma31.18.4, final sentence of proof

*Version*  
Official live text https://stacks.math.columbia.edu/tag/0BCX, read13December2026.

**Reading or claim**

~~~~text
The norm section \(t\) on \(Y\) is described as nonvanishing at \(x\), although the chosen base point in this proof is \(y\in Y\).
~~~~

**Correction or proposal**

~~~~text
Replace the final nonvanishing point \(x\) by \(y\).
~~~~

**Evidence**

~~~~text
The proof chooses \(y\in Y\) and a section nonvanishing on \(\pi^{-1}(y)\). Lemma31.18.3 then makes its norm nonvanishing at \(y\). No point named \(x\) is defined in that proof.
~~~~

**Scope**  
What still holds: The ampleness statement and norm lemmas are unchanged.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-0BCX-POINT

## TT-C6-SF-STACKS-0BCX-NORM-CONSTANT

**Documented** · undefined constant coefficient and missing determinant sign

Lemma31.18.7, final paragraph

*Version*  
Official live text https://stacks.math.columbia.edu/tag/0BCX, read13December2026.

**Reading or claim**

~~~~text
For the minimal polynomial \(T^m+b_1T^{m-1}+\cdots+b_m\), the proof uses the undefined coefficient \(b_0\) and writes the norm as \(b_0^{d/m}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(b_0\) by \(b_m\), infer \(b_m\in B\cap\mathfrak p\) from the polynomial relation, and use \(\operatorname{Norm}(f)=(-1)^d b_m^{d/m}\).
~~~~

**Evidence**

~~~~text
The constant coefficient in the displayed polynomial is \(b_m\). Its characteristic polynomial on the extension of degree \(d\) is the \(d/m\)-th power of the minimal polynomial. The determinant is therefore \((-1)^d b_m^{d/m}\). Already for a degree-one identity field extension and \(f=1\) in characteristic different from two, the constant coefficient is \(-1\) but the norm is \(1\).
~~~~

**Scope**  
What still holds: The norm still vanishes at the image point, so Lemma31.18.7 and the subsequent ampleness consequences retain their conclusions. The finite locally free determinant construction in Lemma31.18.6 is unaffected.

**Attribution**  
The record does not say how the finding was checked. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-809024026f5d50) · C6-SF-STACKS-0BCX-NORM-CONSTANT
