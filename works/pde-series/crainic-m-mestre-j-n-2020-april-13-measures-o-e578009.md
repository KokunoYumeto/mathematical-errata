# Crainic, M., &amp; Mestre, J. N. (2020, April 13). Measures on differentiable stacks (arXiv:1603.01673v2; journal version2019).

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## PDE10-S10_GC235_CRAINIC_MESTRE_SQUARE_SCOPE_01

**Documented** · Nonnegative test restriction omitted from square approximation

PDF23, Proposition5.2 proof, final positivity paragraph.

*Version*  
06

**Reading or claim**

~~~~text
The final positivity paragraph asserts that for \(f\in C_c(B)\) one can choose real smooth functions \(g_n\) with \(g_n^2\to f\), because \(\sqrt f\in C_c(B)\), without explicitly restricting \(f\) to be nonnegative.
~~~~

**Correction or proposal**

~~~~text
Begin that sentence with \(0\leq f\in C_c(B)\), retaining the real square approximation and its common compact carrier. In the preceding cutoff estimate, choose the available cutoff \(\phi_K\) nonnegative everywhere and equal to one on \(K\). These explicit choices establish the intended positivity and continuity without changing Proposition 5.2 or the measure-representation result.
~~~~

**Evidence**

~~~~text
On the allowed one-point space \(B=\{\ast\}\), take \(f(\ast)=-1\). Then \(f\in C_c(B)\), but every real square \(g_n(\ast)^2\) is nonnegative, so it cannot converge to \(f(\ast)\). The real square root used by the argument is likewise unavailable. The paragraph is proving positivity of the extended functional, so only nonnegative \(f\) are needed. For such an \(f\), use the preceding density construction to approximate \(\sqrt f\) by real smooth \(g_n\) with a common compact carrier. Uniform convergence implies boundedness of \(\|g_n\|_\infty\), and
\[
 \|g_n^2-f\|_\infty
 \leq \|g_n-\sqrt f\|_\infty
        \bigl(\|g_n\|_\infty+\|\sqrt f\|_\infty\bigr)
 \longrightarrow0.
\]
Continuity of the extension then gives
\(\widetilde\mu(f)=\lim_n\mu(g_n^2)\geq0\).
~~~~

**Scope**  
What still holds: The intended source theorem and the current mathematical units remain valid after this bounded repair. No global invalidity or priority claim is made.

**Attribution**  
Two Demailly p37 observations corroborate existing FT226 rows and create no new finding or event. No human expert or formal-machine certification is claimed. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-db814d0daa6edc) · S10\_GC235\_CRAINIC\_MESTRE\_SQUARE\_SCOPE\_01
