# Demailly, J.-P. (2012, June 21). Complex analytic and differential geometry. Université de Grenoble.

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## PDE10-S10_GA233_DEMAILLY_TYPE_01

**Documented** · Auxiliary-form letter mismatch in a type assertion

Printed/physical29, proof of Theorem3.29, type sentence immediately after the star-shaped-domain display.

*Version*  
06

**Reading or claim**

~~~~text
The proof assigns type \((p,0)\) in \(z\) and \((q,0)\) in \(w\) to \(u_1\) in the sentence immediately before the displayed derivative identities.
~~~~

**Correction or proposal**

~~~~text
Replace that single occurrence of \(u_1\) by \(v_1\). Keep the later homotopy primitive \(u_1\), its degree \(q-1\), and the identity \(d_wu_1=v_1\) unchanged. The distributional regularity theorem is unaffected.
~~~~

**Evidence**

~~~~text
The form defined just above is \(v_1(z,w)\), and it has the stated bidegrees. The following identities also involve \(v_1\). The symbol \(u_1\) is introduced only later, by the homotopy construction for \(q\geq1\), and has \(w\)-degree \(q-1\), with \(d_wu_1=v_1\). Thus the earlier type sentence cannot refer to this later primitive. Reading it as a statement about \(v_1\) makes the sequence of definitions and the derivative identities consistent.
~~~~

**Scope**  
What still holds: The source theorem and the current mathematical unit remain valid after the bounded repair. No global invalidity or priority claim is made.

**Attribution**  
The first four observations agree. The unrelated existing Demailly p27 support-variable finding is excluded. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GA233\_DEMAILLY\_TYPE\_01

## PDE10-S10_GC235_DEMAILLY_CONVOLUTION_SET_01

**Documented** · Sum set used instead of the convolution difference set

Printed/physical36, Proposition4.21 proof, convolution-approximation estimate.

*Version*  
06

**Reading or claim**

~~~~text
For \(K^{\prime}=\operatorname{supp}\psi\), the printed estimate is
\[
 \|(f-g)*(\psi\mu_j)\|_{L^1(A)}
 \leq \|f-g\|_{L^1(A+K^{\prime})}\,\mu_j(K^{\prime}).
\]
The cutoff support is not assumed symmetric.
~~~~

**Correction or proposal**

~~~~text
Replace \(A+K^{\prime}\) by \(A-K^{\prime}\), or by a fixed compact set containing that difference. Approximate \(f\) by smooth functions on this compact set. The mass bound and the corrected estimate then prove the intended local \(L^1\) convergence and preserve Proposition 4.21.
~~~~

**Evidence**

~~~~text
With ordinary convolution,
\[
 ((f-g)*(\psi\mu_j))(x)
 =\int (f-g)(x-y)\psi(y)\,d\mu_j(y).
\]
For \(x\in A\) and \(y\in K^{\prime}\), the argument belongs to \(A-K^{\prime}\). Tonelli and \(0\leq\psi\leq1\) therefore give
\[
 \begin{split}
 \|(f-g)*(\psi\mu_j)\|_{L^1(A)}
 &\leq\int_{K^{\prime}}\int_{A-y}|f-g|(z)\,dz\,d\mu_j(y)\\
 &\leq\|f-g\|_{L^1(A-K^{\prime})}\,\mu_j(K^{\prime}).
 \end{split}
\]
The printed plus set can give a false bound. Take \(b=3e_1\), \(A=\overline B(0,1/8)\), a cutoff equal to one near \(b\) with support \(K^{\prime}\subset\overline B(b,1/4)\), and \(\mu_j=\delta_b\). Let \(g=0\) and choose \(f\in C_c^\infty(B(-b,1/2))\) nonnegative and equal to one on \(A-b\). The left side is \(|A|>0\), while \(f\) vanishes on \(A+K^{\prime}\), making the printed right side zero. A constant sequence of translated Newton potentials supplies these Laplacian measures within the proof's subharmonic setting.
~~~~

**Scope**  
What still holds: The intended source theorem and the current mathematical units remain valid after this bounded repair. No global invalidity or priority claim is made.

**Attribution**  
Two Demailly p37 observations corroborate existing FT226 rows and create no new finding or event. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GC235\_DEMAILLY\_CONVOLUTION\_SET\_01
