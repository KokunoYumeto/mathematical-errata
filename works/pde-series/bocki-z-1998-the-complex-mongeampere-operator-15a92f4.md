# Błocki, Z. (1998). The complex Monge–Ampère operator in pluripotential theory (May draft lecture notes). Jagiellonian University.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## PDE9-S9_FO221_BLOCKI_01

**Documented** · Undefined function in a level set

Printed p. 54, opening local pluripolar definition.

*Version*  
06

**Reading or claim**

~~~~text
After introducing a plurisubharmonic function \(u\), the containing level set is written \(\{v=-\infty\}\).
~~~~

**Correction or proposal**

~~~~text
Replace \(v\) by \(u\) in that level set, keeping the source convention on nontrivial plurisubharmonic functions.
~~~~

**Evidence**

~~~~text
No function \(v\) has been introduced in that definition. The stated local potential is \(u\), whose minus-infinite locus is the intended set.
~~~~

**Scope**  
What still holds: The local pluripolar definition is restored by this symbol replacement.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_BLOCKI\_01

## PDE9-S9_FO221_BLOCKI_03

**Documented** · Missing upper regularization

Printed p. 55, proof of Proposition 3.1.3(ii), equality between a regularized envelope and a raw countable supremum.

*Version*  
06

**Reading or claim**

~~~~text
The proof writes \(u_E^*=\sup_j u_j\) for a sequence constrained by \(u_j\leq-1\) on \(E\).
~~~~

**Correction or proposal**

~~~~text
Write \(u_E^*=(\sup_j u_j)^*\), or state equality almost everywhere with the raw supremum. This agrees with the next sentence, which explicitly invokes almost-everywhere convergence.
~~~~

**Evidence**

~~~~text
Take \(\Omega\) to be the unit disk and \(E=\{0\}\). The admissible functions \(\max(-1,\log|z|/j)\) have envelope zero off zero and value minus one at zero, so \(u_E^*=0\) everywhere. Every selected member still has value at most minus one at zero; its raw supremum cannot equal zero there.
~~~~

**Scope**  
What still holds: The standard Choquet-selection and maximality argument remains valid with the regularization or almost-everywhere qualification.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_BLOCKI\_03

## PDE9-S9_FO221_BLOCKI_02

**Documented** · Wrong set label

Printed p. 55, proof of Proposition 3.1.3(ii), the Choquet sequence.

*Version*  
06

**Reading or claim**

~~~~text
The proof for arbitrary \(E\) says \(u_j|_K\leq-1\), although no \(K\) is specified in that part.
~~~~

**Correction or proposal**

~~~~text
Write \(u_j|_E\leq-1\). The later compact-set parts retain their own label \(K\).
~~~~

**Evidence**

~~~~text
The family defining \(u_E\) is constrained on \(E\). Replacing that constraint by an unrelated set changes the envelope and does not implement the cited selection argument.
~~~~

**Scope**  
What still holds: The relative-extremal proposition is unchanged.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_BLOCKI\_02

## PDE9-S9_FO221_BLOCKI_05

**Documented** · Wrong directional radius in the final comparison

Printed p. 68, proof of Proposition 3.3.2, the directional disk Green function.

*Version*  
06

**Reading or claim**

~~~~text
After declaring the slice \(\Delta(0,\rho)\), the displayed chain prints \(\log(|\lambda|/r)\) and \(g_{\Delta(0,r)}(0,\lambda)\), both with the earlier inscribed radius.
~~~~

**Correction or proposal**

~~~~text
Replace both occurrences of \(r\) in that chain by the directional radius \(\rho\).
~~~~

**Evidence**

~~~~text
The earlier \(r\) is any radius of an inscribed ball. It need not equal the directional radius \(\rho\). For a Euclidean ball of radius two, choosing an inscribed radius one gives \(\log(|\lambda|/2)\neq\log|\lambda|\).
~~~~

**Scope**  
What still holds: The directional Green-function proof then has the stated Minkowski-functional value.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_BLOCKI\_05
