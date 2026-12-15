# Goldman, W. M. (2021). Geometric structures on manifolds (author manuscript dated December 11).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## PDE9-S9_FO221_GOLD_02

**Documented** · Reversed inequality in the monotonicity proof

Printed p. 348, proof of Lemma D.2.2.

*Version*  
06

**Reading or claim**

~~~~text
For \(m<n\), the proof prints \(f(p)-md(p,x)\leq f(p)-nd(p,x)\).
~~~~

**Correction or proposal**

~~~~text
Reverse that comparison to \(\geq\), then take suprema to get the correctly stated \(h_m\geq h_n\).
~~~~

**Evidence**

~~~~text
Take \(m=1\), \(n=2\), \(f(p)=0\), and \(d(p,x)=1\). The printed comparison is \(-1\leq-2\), which is false.
~~~~

**Scope**  
What still holds: The lemma statement and subsequent decreasing convergence remain correct.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_GOLD\_02

## PDE9-S9_FO221_GOLD_04

**Documented** · Missing absolute value in an explicit supremum

Printed p. 349, Exercise D.2.5.

*Version*  
06

**Reading or claim**

~~~~text
For the indicator of \(\{0\}\subset\mathbb R\), the displayed formula is \(h_n(x)=\max(1-nx,0)\), followed by support \([-1/n,1/n]\).
~~~~

**Correction or proposal**

~~~~text
Write \(h_n(x)=\max(1-n|x|,0)\), for \(n>0\), which has the stated support.
~~~~

**Evidence**

~~~~text
At \(x=-1\), \(n=1\), the printed expression equals two, while the defining distance supremum is zero. The printed expression also has an unbounded negative-side support.
~~~~

**Scope**  
What still holds: The supremum construction remains valid; only this example formula is wrong.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_GOLD\_04

## PDE9-S9_FO221_GOLD_03

**Documented** · Strict near-case comparison at the center

Printed p. 349, both distance cases in the proof of Proposition D.2.4.

*Version*  
06

**Reading or claim**

~~~~text
In the near case the proof prints \(f(y)-nd(y,x)<f(y)\), although \(y=x\) is allowed.
~~~~

**Correction or proposal**

~~~~text
Replace only the near-case first sign by \(\leq\): \(f(y)-nd(y,x)\leq f(y)<f(x)+\varepsilon\). Leave the far-case strict comparison unchanged under the printed hypothesis \(f(y)<M\).
~~~~

**Evidence**

~~~~text
At \(y=x\) the distance is zero, so the first comparison is equality. The actual opening of this page assumes the strict upper bound \(f(y)<M\) for every \(y\); therefore its later far-case comparison \(f(y)-nd(y,x)<M-n\delta\) is valid. The earlier allegation that the far case used only \(f\leq M\) was a reading error and is withdrawn.
~~~~

**Scope**  
What still holds: The convergence assertion and full approximation construction remain valid. The retained issue is solely the strict near-case intermediate sign at the center.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_GOLD\_03

## PDE9-S9_FO221_GOLD_05

**Documented** · Omitted whole-space open set

Printed p.347 / physical357, AppendixD.1, initial topology description.

*Version*  
06

**Reading or claim**

~~~~text
The listed nonempty open sets are only \((-\infty,a)\), with finite real \(a\).
~~~~

**Correction or proposal**

~~~~text
Include \(\mathbb R\), or describe the displayed rays as a basis.
~~~~

**Evidence**

~~~~text
The union \(\bigcup_{m\geq1}(-\infty,m)=\mathbb R\) must be open but has no finite right endpoint.
~~~~

**Scope**  
What still holds: The semicontinuity criterion is unaffected; this is a bounded topology-description omission.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_GOLD\_05

## PDE9-S9_FO221_GOLD_01

**Documented** · Missing finiteness hypothesis

Printed pp. 347–348, standing arbitrary real-valued function and Proposition D.2.1.

*Version*  
06

**Reading or claim**

~~~~text
For an arbitrary \(f:X\to\mathbb R\), the proposition declares \(h_n(x)=\sup_p(f(p)-nd(p,x))\) real-valued and Lipschitz.
~~~~

**Correction or proposal**

~~~~text
Assume the displayed supremum is finite, for example by requiring \(f\) bounded above and \(X\neq\varnothing\). The triangle-inequality proof then establishes the Lipschitz estimate.
~~~~

**Evidence**

~~~~text
On \(X=\mathbb R\) with its usual metric and \(f(p)=p^2\), the supremum is \(+\infty\) at every point for every finite \(n\). The asserted real range and Lipschitz estimate therefore fail under the printed arbitrary-function hypothesis.
~~~~

**Scope**  
What still holds: The bounded-above convergence theorem D.2.4 already has the needed hypothesis and remains valid.

**Attribution**  
The separate evidence records distinguish independent discoveries from later corroborations and preserve rejected readings. No human-expert or formal-machine certification is asserted. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FO221\_GOLD\_01
