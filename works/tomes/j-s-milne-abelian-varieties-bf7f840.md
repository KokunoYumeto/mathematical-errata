# J. S. Milne, Abelian Varieties

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T5-BV-SF-0097

**Documented** · The final object of the displayed factorization has the wrong label for the stated composite.

Printed p.36, Remark8.6, full isogeny diagram and degree formula; zero-based PDF41. Scheme-theoretic kernel/isogeny context on printed32 and multiplication Theorem7.2 on33.

*Version*  
Version 2.0, title 16 March 2008; revision log 17 March 2008 retained separately; official AV.pdf 1291594 bytes SHA256 f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef

**Reading or claim**

~~~~text
For alpha:A->B with ker(alpha) subset A[n], the display is A --alpha--> B --beta--> C with beta alpha=n and deg(alpha)deg(beta)=n^(2g). The preceding n_A has domain and target A.
~~~~

**Correction or proposal**

~~~~text
Replace the final target C by A. The full proof shows beta is a homomorphism, alpha beta=[n]_B by fpqc cancellation, surjectivity of beta and ker(beta) subset B[n], hence beta is an isogeny. Multiplicativity and Theorem7.2 retain deg(alpha)deg(beta)=n^(2dim A). The rational inverse is beta/n with both composites identity. alpha=1, alpha=[n], n=1 and nonreduced kernels are retained.
~~~~

**Evidence**

~~~~text
The inverse scheme maps (a,h)->(a,a+h) and (a,a-prime)->(a,a-prime-a) identify A x ker(alpha) with A x_B A. The two pullbacks of [n]_A agree because [n] kills the whole kernel scheme. Fpqc descent therefore gives beta:B->A with beta alpha=[n]_A.
~~~~

**Scope**  
What still holds: The isogeny factorization and numerical degree conclusion survive the local target repair. No identification of an unspecified C with A is presumed.

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode; the run; the run. Writer subsequently read all290 lines. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-24f6fa9c4e54bd) · BV-SF-0097
