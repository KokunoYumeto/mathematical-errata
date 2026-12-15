# The Stacks Project Authors; prior source comments by Johan

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV-SF-STACKS-023N-C7-INDEX

**Documented** · previously noted human index correction with bounded coefficient verification

Proposition35.3.9 repeated-index sentence; comments4144/7529

*Version*  
Actually read current Tag023N proof and retained human comments

**Reading or claim**

~~~~text
\subsubsection*{A repeated index in the module-descent proof}
\label{ntc:sf-descent-index}
The current proof of Stacks Project Proposition~35.3.9,
Tag~023N, has one occurrence of \(y_i\) after expanding
\(\varphi(x_i\otimes1)=\sum_j a_{ij}\otimes y_j\).
The next equation and Johan's comments numbered 4144
and 7529 already use \(y_j\) \citep{StacksDescent023NC7}.
We record only this index repair. With the source's
ring section \(\sigma:A\to R\), the actual contraction is
\[
 \rho(x_i)=(\sigma\otimes I)\varphi(x_i\otimes1)
           =\sum_j\sigma(a_{ij})y_j.
\]
The cocycle identity, contracted on its first factor,
gives \(\varphi(\rho(x_i)\otimes1)=1\otimes\rho(x_i)\),
so this element lies in the descended module. Contraction
on the middle factor gives
\(n=\sum_i a_i\rho(x_i)\), the required reconstruction.
The earlier human correction is retained. The bounded
coefficient verification here is source-exposed work by
GPT-6 Astra (OpenAI), ChatGPT Pro mode; it is not a new
independent proof of the whole descent proposition.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{A repeated index in the module-descent proof}
\label{ntc:sf-descent-index}
The current proof of Stacks Project Proposition~35.3.9,
Tag~023N, has one occurrence of \(y_i\) after expanding
\(\varphi(x_i\otimes1)=\sum_j a_{ij}\otimes y_j\).
The next equation and Johan's comments numbered 4144
and 7529 already use \(y_j\) \citep{StacksDescent023NC7}.
We record only this index repair. With the source's
ring section \(\sigma:A\to R\), the actual contraction is
\[
 \rho(x_i)=(\sigma\otimes I)\varphi(x_i\otimes1)
           =\sum_j\sigma(a_{ij})y_j.
\]
The cocycle identity, contracted on its first factor,
gives \(\varphi(\rho(x_i)\otimes1)=1\otimes\rho(x_i)\),
so this element lies in the descended module. Contraction
on the middle factor gives
\(n=\sum_i a_i\rho(x_i)\), the required reconstruction.
The earlier human correction is retained. The bounded
coefficient verification here is source-exposed work by
GPT-6 Astra (OpenAI), ChatGPT Pro mode; it is not a new
independent proof of the whole descent proposition.
~~~~

**Evidence**

~~~~text
\subsubsection*{A repeated index in the module-descent proof}
\label{ntc:sf-descent-index}
The current proof of Stacks Project Proposition~35.3.9,
Tag~023N, has one occurrence of \(y_i\) after expanding
\(\varphi(x_i\otimes1)=\sum_j a_{ij}\otimes y_j\).
The next equation and Johan's comments numbered 4144
and 7529 already use \(y_j\) \citep{StacksDescent023NC7}.
We record only this index repair. With the source's
ring section \(\sigma:A\to R\), the actual contraction is
\[
 \rho(x_i)=(\sigma\otimes I)\varphi(x_i\otimes1)
           =\sum_j\sigma(a_{ij})y_j.
\]
The cocycle identity, contracted on its first factor,
gives \(\varphi(\rho(x_i)\otimes1)=1\otimes\rho(x_i)\),
so this element lies in the descended module. Contraction
on the middle factor gives
\(n=\sum_i a_i\rho(x_i)\), the required reconstruction.
The earlier human correction is retained. The bounded
coefficient verification here is source-exposed work by
GPT-6 Astra (OpenAI), ChatGPT Pro mode; it is not a new
independent proof of the whole descent proposition.
~~~~

**Scope**  
What still holds: The imported effective-descent proposition retains its stated scope; the corrected contraction and reconstruction are the displayed formulas.

**Attribution**  
Effective descent imported, not claimed independently re-proved. Check events recorded: targeted proof check. The record names one model reader of the run. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-STACKS-023N-C7-INDEX
