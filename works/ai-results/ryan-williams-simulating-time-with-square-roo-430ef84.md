# Ryan Williams, Simulating Time With Square-Root Space, arXiv:2502.17779v1

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## AIR-f137-haltReject

**Documented** · Incorrect many-one reduction

Proof of Corollary 1.3, p. 16, main.tex 478–483

*Version*  
Ryan Williams, Simulating Time With Square-Root Space, arXiv:2502.17779v1

**Reading or claim**

~~~~text
A decider is sent directly to the predicate that it halts within the unary space limit.
~~~~

**Correction or proposal**

~~~~text
Loop on rejection and halt on acceptance. Choose the integer unary bound at least the code length also for short inputs. Decreasing \(\epsilon\) to \(\min(\epsilon,1/2)\) covers linear output time.
~~~~

**Evidence**

~~~~text
A machine rejecting immediately halts and yields a yes-instance for every sufficiently long input.
~~~~

**Attribution**  
Check recorded: 137 and the coordinating reader checked the target and the rejector. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:haltReject

## AIR-f137-hierarchyUse

**Documented** · Insufficient statement for the application

Theorem 4.1 and proof of Corollary 1.2, p. 16, main.tex 463–476

*Version*  
Ryan Williams, Simulating Time With Square-Root Space, arXiv:2502.17779v1

**Reading or claim**

~~~~text
The displayed hierarchy result with both bounds at least \(n\) is invoked for a smaller bound \(s'=o(s)\).
~~~~

**Correction or proposal**

~~~~text
Use the stronger hierarchy allowing a sublinear smaller budget, as in Trevisan Theorem 2. First decrease \(\epsilon\) to \(\min(\epsilon,1/2)\) so the allowed time is at least linear. The corollary survives.
~~~~

**Evidence**

~~~~text
At \(s(n)=n\), no \(s'\ge n\) is \(o(s)\).
~~~~

**Attribution**  
Check recorded: 137 and the coordinating reader checked the source and example. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:hierarchyUse

## AIR-f137-complete

**Documented** · Scope of the consequence

p. 1 immediately before Corollary 1.3, main.tex 124

*Version*  
Ryan Williams, Simulating Time With Square-Root Space, arXiv:2502.17779v1

**Reading or claim**

~~~~text
An unqualified quadratic conclusion is stated for arbitrary complete problems for linear space.
~~~~

**Correction or proposal**

~~~~text
Read the consequence as excluding every fixed truly subquadratic exponent, for reductions computable in linear time with linear output length on this model.
~~~~

**Evidence**

~~~~text
A reduction of length \(n^2\) can already cost quadratic time. A bound excluding time \(n^{2-\epsilon}\) for each fixed \(\epsilon>0\) does not by itself exclude \(n^2/\log n\).
~~~~

**Attribution**  
Check recorded: 137 and the coordinating reader checked the statement and scaling. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:complete
