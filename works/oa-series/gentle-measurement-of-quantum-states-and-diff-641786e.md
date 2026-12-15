# Gentle Measurement of Quantum States and Differential Privacy

Scott Aaronson and Guy N. Rothblum

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

3 documented

## OA7-C6-2117-06

**Documented** · electronic rendering only

Corollary 68, p. 77, statement and choice of the parameter in the proof.

*Version*  
ECCC TR19-060, indexed report and arXiv:1904.08747v1, including its TeX rendering. · ECCC TR19-060, arXiv:1904.08747v1, 2019

**Reading or claim**

~~~~text
The ECCC mathematical extraction puts the register dimension inside the radical.
~~~~

**Correction or proposal**

~~~~text
The TeX rendering at lines 1785–1786 has \(\delta=(\sqrt{2}\,d)^{-n}\). This agrees with Theorem 67 and the ensuing bound. No error in the original corollary is asserted.
~~~~

**Evidence**

~~~~text
For \(n=3,d=4\), that would give \(\delta=1/\sqrt{512}\) instead of \(1/\sqrt{32768}\). In the first reading, mixing the projector on \((|000\rangle+|111\rangle)/\sqrt2\) with the identity gives partial transpose with eigenvalue \((1-\delta)/64-\delta/2<0\) on \((|100\rangle-|011\rangle)/\sqrt2\). Separable mixtures have positive partial transpose since transposition preserves positivity in a single factor.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2117-06

## OA7-C6-2117-04

**Documented** · ambient affine hull

Theorem 66, p. 76, proof after Theorem 65.

*Version*  
ECCC TR19-060, indexed report and arXiv:1904.08747v1, including its TeX rendering. · ECCC TR19-060, arXiv:1904.08747v1, 2019

**Reading or claim**

~~~~text
The constant-probability argument invokes positive density and constancy everywhere.
~~~~

**Correction or proposal**

~~~~text
Work in the trace-one affine hyperplane. A proper affine level hyperplane there has measure zero. Constancy on the positive-measure subset therefore implies constancy on every state, as required.
~~~~

**Evidence**

~~~~text
Trace is constantly one on the state space but not on the whole real space of Hermitian matrices. That set of states has ambient Lebesgue measure zero.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2117-04

## OA7-C6-2117-05

**Documented** · implicit nonnegativity

Theorem 67, p. 77, compared with Gurvits and Barnum, Corollary 3 p. 6.

*Version*  
ECCC TR19-060, indexed report and arXiv:1904.08747v1, including its TeX rendering. · ECCC TR19-060, arXiv:1904.08747v1, 2019

**Reading or claim**

~~~~text
The mixing coefficient has only an upper bound in the displayed range.
~~~~

**Correction or proposal**

~~~~text
Use \(0\le\delta\le2^{-n/2}/d^n\). With \(D=d^n\), its Hilbert–Schmidt distance to \(I/D\) is at most \(\delta\), since \(\operatorname{Tr}(\rho^2)-1/D\le1\). This suffices by Gurvits and Barnum for \(n\ge2\). For one register separability is automatic.
~~~~

**Evidence**

~~~~text
For two qubits choose a rank-one projector and \(\delta=-1\). The mixture has eigenvalue \(2/4-1=-1/2\) on its range, and is not a state.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2117-05
