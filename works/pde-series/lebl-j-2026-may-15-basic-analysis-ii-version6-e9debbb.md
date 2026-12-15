# Lebl, J. (2026, May 15). Basic analysis II (Version6.3). https://www.jirka.org/ra/realanal2.pdf

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_FY231_LEBL_01

**Documented** · Endpoint overstatement in a unit-circle surjectivity proof

Printed/physical p167, final paragraph of proof of Proposition11.4.2(xiii), the second-coordinate sign case and its two half-open angle intervals.

*Version*  
06

**Reading or claim**

~~~~text
In the surjectivity proof of the unit-circle parametrization, the source asserts that for a unit vector \((a,b)\) with \(a>0\) and \(b\leq0\), one can find \(x\in[-\pi/2,0)\) with \(\cos x=a\) and \(\sin x=b\), and then choose its periodic representative in \([3\pi/2,2\pi)\).
~~~~

**Correction or proposal**

~~~~text
In the second case replace \(b\leq0\) by \(b<0\), retaining \(a>0\) and both stated half-open angle intervals. The endpoint \((1,0)\) remains covered by the preceding case. Alternatively, keep \(b\leq0\), allow \(x=0\), and choose its final representative as zero rather than \(2\pi\); the strict-case repair is shorter.
~~~~

**Evidence**

~~~~text
Take \((a,b)=(1,0)\), which satisfies \(a^2+b^2=1\), \(a>0\), and \(b\leq0\). On every point of \([-\pi/2,0)\), sine is strictly negative. It is also strictly negative throughout \([3\pi/2,2\pi)\). Thus neither asserted half-open interval represents this unit vector. The preceding nonnegative-quadrant argument already includes \((1,0)\) with angle zero, so the defect is the local overstatement of the second case, not a failure of the parametrization theorem.
~~~~

**Scope**  
What still holds: The unit-circle parametrization, period, circumference and following Section11.4.3 remain valid. The current FY231 circle-mean statement and proof are unchanged. This is a bounded proof-text endpoint correction, not a refutation of the theorem.

**Attribution**  
Both subsequently personally read all three final canonical source fields and the actual final rendered one-page source proposal. The observations and final-field confirmations are retained verbatim. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_FY231\_LEBL\_01
