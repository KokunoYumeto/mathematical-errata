# Kiss, M. (2026). Change of variables in principal value integrals. Mathematics, 14(23), Article 4447. https://doi.org/10.3390/math14234447

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## PDE10-S9_FA207_KISS_01

**Documented** · Missing speed norm in scalar arclength substitution

PDF p. 3, equation (7), with the explicit scalar arclength convention on p. 7.

*Version*  
06

**Reading or claim**

~~~~text
The scalar line-integral substitution displays \(\int_\gamma f\,ds=\int f(\gamma(t))\gamma^{\prime}(t)\,dt\), omitting the speed norm.
~~~~

**Correction or proposal**

~~~~text
Replace the velocity factor by \(|\gamma^{\prime}(t)|\) in the arclength formula.
~~~~

**Evidence**

~~~~text
For the scalar parametrization \(\gamma(t)=-t\) on \([0,1]\) and \(f=1\), the arclength integral is one while the displayed right side is minus one. For a curve in higher dimension that right side is vector valued although the left side is scalar. The source expressly uses arclength, not an oriented differential form. Independent comparison: For \(\gamma(t)=1-t\), \(0\le t\le1\), and \(f=1\), the scalar arclength integral is \(1\), whereas the printed right side is \(-1\). The velocity norm restores equality. Theorem1 already has the absolute Jacobian and is unaffected.
~~~~

**Scope**  
What still holds: This repairs a preliminary line-integral formula. Theorem 1 already uses the correct absolute one-dimensional Jacobian and its smooth local application is unaffected.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FA207\_KISS\_01

## PDE9-S9_FA207_KISS_01

**Documented** · Missing speed norm in scalar arclength substitution

PDF p. 3, equation (7), with the explicit scalar arclength convention on p. 7.

*Version*  
06

**Reading or claim**

~~~~text
The scalar line-integral substitution displays \(\int_\gamma f\,ds=\int f(\gamma(t))\gamma^{\prime}(t)\,dt\), omitting the speed norm.
~~~~

**Correction or proposal**

~~~~text
Replace the velocity factor by \(|\gamma^{\prime}(t)|\) in the arclength formula.
~~~~

**Evidence**

~~~~text
For the scalar parametrization \(\gamma(t)=-t\) on \([0,1]\) and \(f=1\), the arclength integral is one while the displayed right side is minus one. For a curve in higher dimension that right side is vector valued although the left side is scalar. The source expressly uses arclength, not an oriented differential form. Independent comparison: For \(\gamma(t)=1-t\), \(0\le t\le1\), and \(f=1\), the scalar arclength integral is \(1\), whereas the printed right side is \(-1\). The velocity norm restores equality. Theorem1 already has the absolute Jacobian and is unaffected.
~~~~

**Scope**  
What still holds: This repairs a preliminary line-integral formula. Theorem 1 already uses the correct absolute one-dimensional Jacobian and its smooth local application is unaffected.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FA207\_KISS\_01

## PDE10-S9_FA207_KISS_04

**Documented** · False endpoint claim about almost-everywhere principal values

PDF p. 6, second endpoint bullet before Theorem 3.

*Version*  
06

**Reading or claim**

~~~~text
The prose says that at \(p=1\) the relevant Hilbert principal values need not exist almost everywhere.
~~~~

**Correction or proposal**

~~~~text
Retain the correct failure of boundedness from \(L^1\) to \(L^1\), but replace the claimed failure of almost-everywhere existence by the valid endpoint principal-value theorem.
~~~~

**Evidence**

~~~~text
The endpoint primary theorem applies to every finite absolutely continuous measure. If \(w(x)=(1-x^2)^{-1/2}\) and \(f\in L^1((-1,1),w\,dx)\), then its zero-extended product \(fw\) is in \(L^1(\mathbb R)\), while \(F(t)=f(\cos t)\) is periodic and integrable since its period norm is \(2\int_{-1}^1|f(x)|w(x)\,dx\). Calderón--Zygmund Chapter II Theorem 2 gives the real-line principal value almost everywhere. The kernel \(1/x\) satisfies their one-dimensional cancellation and Dini assumptions. Locally the periodic cotangent kernel is \(2/t\) plus a smooth remainder, so compact localization gives the same almost-everywhere conclusion on the circle. Pullback by cosine preserves null exceptional sets on countably many intervals away from its discrete critical angles. Thus both principal values exist almost everywhere under the stated weighted endpoint hypothesis. Independent comparison: Calderón–Zygmund ChapterII Theorem2 applies to the finite measure with density \(g(x)=f(x)/\sqrt{1-x^2}\), extended by zero; the one-dimensional kernel \(1/x\) has cancellation and the stated Dini regularity. Also \(f(\cos t)\) is integrable over a period by ordinary substitution. The periodic cotangent kernel is \(2/t\) plus a smooth local remainder, so the real-line endpoint theorem gives its almost-everywhere principal value after localization. The cosine map is a local diffeomorphism off its discrete critical set, preserving the relevant null exceptional sets under local inverse charts. Kiss Theorem3 remains a true weaker equivalence statement, and Theorem1 is unaffected. Primary endpoint source: Calderón, A. P., \& Zygmund, A. (1952). On the existence of certain singular integrals. \emph{Acta Mathematica, 88}, 85--139, Chapter II, Theorem 2 and complete proof, pp. 118--121; the explicit Hilbert consequence is on p. 85 and the kernel assumptions on p. 89. \url{https://doi.org/10.1007/BF02392130}.
~~~~

**Scope**  
What still holds: Theorem 3 remains a true, weaker pointwise equivalence assertion. Neither Theorem 1 nor its smooth local use is refuted.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FA207\_KISS\_04

## PDE9-S9_FA207_KISS_04

**Documented** · False endpoint claim about almost-everywhere principal values

PDF p. 6, second endpoint bullet before Theorem 3.

*Version*  
06

**Reading or claim**

~~~~text
The prose says that at \(p=1\) the relevant Hilbert principal values need not exist almost everywhere.
~~~~

**Correction or proposal**

~~~~text
Retain the correct failure of boundedness from \(L^1\) to \(L^1\), but replace the claimed failure of almost-everywhere existence by the valid endpoint principal-value theorem.
~~~~

**Evidence**

~~~~text
The endpoint primary theorem applies to every finite absolutely continuous measure. If \(w(x)=(1-x^2)^{-1/2}\) and \(f\in L^1((-1,1),w\,dx)\), then its zero-extended product \(fw\) is in \(L^1(\mathbb R)\), while \(F(t)=f(\cos t)\) is periodic and integrable since its period norm is \(2\int_{-1}^1|f(x)|w(x)\,dx\). Calderón--Zygmund Chapter II Theorem 2 gives the real-line principal value almost everywhere. The kernel \(1/x\) satisfies their one-dimensional cancellation and Dini assumptions. Locally the periodic cotangent kernel is \(2/t\) plus a smooth remainder, so compact localization gives the same almost-everywhere conclusion on the circle. Pullback by cosine preserves null exceptional sets on countably many intervals away from its discrete critical angles. Thus both principal values exist almost everywhere under the stated weighted endpoint hypothesis. Independent comparison: Calderón–Zygmund ChapterII Theorem2 applies to the finite measure with density \(g(x)=f(x)/\sqrt{1-x^2}\), extended by zero; the one-dimensional kernel \(1/x\) has cancellation and the stated Dini regularity. Also \(f(\cos t)\) is integrable over a period by ordinary substitution. The periodic cotangent kernel is \(2/t\) plus a smooth local remainder, so the real-line endpoint theorem gives its almost-everywhere principal value after localization. The cosine map is a local diffeomorphism off its discrete critical set, preserving the relevant null exceptional sets under local inverse charts. Kiss Theorem3 remains a true weaker equivalence statement, and Theorem1 is unaffected. Primary endpoint source: Calderón, A. P., \& Zygmund, A. (1952). On the existence of certain singular integrals. \emph{Acta Mathematica, 88}, 85--139, Chapter II, Theorem 2 and complete proof, pp. 118--121; the explicit Hilbert consequence is on p. 85 and the kernel assumptions on p. 89. \url{https://doi.org/10.1007/BF02392130}.
~~~~

**Scope**  
What still holds: Theorem 3 remains a true, weaker pointwise equivalence assertion. Neither Theorem 1 nor its smooth local use is refuted.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FA207\_KISS\_04

## PDE10-S9_FA207_KISS_02

**Documented** · Wrong inequality in a negative truncation branch

PDF p. 8, equation (30), negative branch of the definition of the right truncation endpoint.

*Version*  
06

**Reading or claim**

~~~~text
The negative branch uses the maximum over \(h\ge\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
For negative \(\varepsilon\), take the maximum over \(h\le\varepsilon\). This gives \(r(\varepsilon)=\varepsilon\) in the model and the required negative branch.
~~~~

**Evidence**

~~~~text
For the admissible increasing scalar model \(\alpha(h)=h\) on \([-1,1]\) and negative \(\varepsilon\), that maximum is one rather than a negative endpoint approaching zero. It contradicts the immediately required small-endpoint bound and the intended left branch. Independent comparison: Take the simple curve \(\gamma(t)=t\) on \([-1,1]\), \(t_0=0\). Then \(\alpha(h)=h\), and the printed definition gives \(r(\varepsilon)=1\) for \(-1<\varepsilon<0\), contradicting \(|r(\varepsilon)|\le|\alpha(\varepsilon)|\). The repaired definition gives \(r(\varepsilon)=\varepsilon\). This is a local envelope typo in the later line-integral proof, not a counterexample to Theorem1.
~~~~

**Scope**  
What still holds: This is a local definition error in the curve section. It does not enter Theorem 1 or the selected simple-zero proof.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FA207\_KISS\_02

## PDE9-S9_FA207_KISS_02

**Documented** · Wrong inequality in a negative truncation branch

PDF p. 8, equation (30), negative branch of the definition of the right truncation endpoint.

*Version*  
06

**Reading or claim**

~~~~text
The negative branch uses the maximum over \(h\ge\varepsilon\).
~~~~

**Correction or proposal**

~~~~text
For negative \(\varepsilon\), take the maximum over \(h\le\varepsilon\). This gives \(r(\varepsilon)=\varepsilon\) in the model and the required negative branch.
~~~~

**Evidence**

~~~~text
For the admissible increasing scalar model \(\alpha(h)=h\) on \([-1,1]\) and negative \(\varepsilon\), that maximum is one rather than a negative endpoint approaching zero. It contradicts the immediately required small-endpoint bound and the intended left branch. Independent comparison: Take the simple curve \(\gamma(t)=t\) on \([-1,1]\), \(t_0=0\). Then \(\alpha(h)=h\), and the printed definition gives \(r(\varepsilon)=1\) for \(-1<\varepsilon<0\), contradicting \(|r(\varepsilon)|\le|\alpha(\varepsilon)|\). The repaired definition gives \(r(\varepsilon)=\varepsilon\). This is a local envelope typo in the later line-integral proof, not a counterexample to Theorem1.
~~~~

**Scope**  
What still holds: This is a local definition error in the curve section. It does not enter Theorem 1 or the selected simple-zero proof.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FA207\_KISS\_02

## PDE10-S9_FA207_KISS_03

**Documented** · Union in place of a local curve intersection

PDF p. 9, equation (43), the neighborhood majorant for the curve integral.

*Version*  
06

**Reading or claim**

~~~~text
The displayed integral uses \(\Gamma\cup B\) instead of the local part of the curve.
~~~~

**Correction or proposal**

~~~~text
Use \(\Gamma\cap B\), with the same arclength measure and radius.
~~~~

**Evidence**

~~~~text
The function is defined on the curve \(\Gamma\); the union includes points of the surrounding ball outside the curve. That expression is not the local curve integral used in the estimate and is not defined by the stated data. Independent comparison: The upper bound must integrate the local curve segment containing the parameter interval. A union with the ambient ball contains points outside the function domain and does not shrink as the required curve neighborhood. The intersection is exactly the domain in the preceding Lebesgue-point definition. The correction concerns the printed estimate, not the earlier substitution theorem.
~~~~

**Scope**  
What still holds: The corrected local majorant has the intended meaning. The earlier real-line change-of-variable theorem is unaffected.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S9\_FA207\_KISS\_03

## PDE9-S9_FA207_KISS_03

**Documented** · Union in place of a local curve intersection

PDF p. 9, equation (43), the neighborhood majorant for the curve integral.

*Version*  
06

**Reading or claim**

~~~~text
The displayed integral uses \(\Gamma\cup B\) instead of the local part of the curve.
~~~~

**Correction or proposal**

~~~~text
Use \(\Gamma\cap B\), with the same arclength measure and radius.
~~~~

**Evidence**

~~~~text
The function is defined on the curve \(\Gamma\); the union includes points of the surrounding ball outside the curve. That expression is not the local curve integral used in the estimate and is not defined by the stated data. Independent comparison: The upper bound must integrate the local curve segment containing the parameter interval. A union with the ambient ball contains points outside the function domain and does not shrink as the required curve neighborhood. The intersection is exactly the domain in the preceding Lebesgue-point definition. The correction concerns the printed estimate, not the earlier substitution theorem.
~~~~

**Scope**  
What still holds: The corrected local majorant has the intended meaning. The earlier real-line change-of-variable theorem is unaffected.

**Attribution**  
These bounded passage findings do not refute the selected original theorem. No human-expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-9fce00ce299d14) · S9\_FA207\_KISS\_03
