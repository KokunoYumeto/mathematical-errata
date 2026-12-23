# Pavel Etingof, Oleg Golberg, Sebastian Hensel, Tiankai Liu, Alex Schwendner, Dmitry Vaintrob and Elena Yudovina, \\emph{Introduction to Representation Theory}, AMS, 2011; \\url{https://math.mit.edu/~etingof/representationtheorybook.pdf}.

Pavel Etingof, Oleg Golberg, Sebastian Hensel, Tiankai Liu, Alex Schwendner, Dmitry Vaintrob, Elena Yudovina

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T6-Etingof-idempotent-sign

**Documented** · Already documented author correction, confirmed at the exact cited locus. No new erratum is claimed.

Proposition9.1.1 proof, printed p.~209, from the fourth proof line; official corrections, p.~2.

*Version*  
Pinned author-hosted book file, SHA256 6ecd809a32ec277a72785868ad1adc9e4cd2ee7d361a9a84fa40af34f56464cf. Compared with the authors' corrections dated 3 June 2024, \\url{https://math.mit.edu/~etingof/repbookcor1.pdf}.

**Reading or claim**

~~~~text
The pinned proof defines \(a=x^2-x\), seeks a lift \(e=x+b\), and then uses the positive sign in the equation for \(b\) where the negative sign is required.
~~~~

**Correction or proposal**

~~~~text
For a square-zero ideal use \(b=(1-2x)(x^2-x)\), equivalently solve the correction equation with right side \(-a\). More generally this replacement changes the defect \(\delta=x^2-x\) to \(\delta^2(4\delta-3)\), so iteration lifts an idempotent through a nilpotent ideal.
~~~~

**Evidence**

~~~~text
In \(\mathbb Q[\varepsilon]/(\varepsilon^2)\), take \(x=1+\varepsilon\), so \(a=\varepsilon\). The uncorrected sign gives \(e=1+2\varepsilon\) and \(e^2-e=2\varepsilon\ne0\). The corrected sign gives \(e=1\). Both calculations were repeated with exact arithmetic.
~~~~

**Scope**  
What still holds: Proposition9.1.1 and the complete orthogonal-lifting corollary remain valid. The book's small-algebra proofs print the corrected calculation and use the theorem with its original hypotheses.

**Attribution**  
The local sign in the cited proof only. No criticism of the proposition statement, whole book, other editions, or historical priority. Check recorded: Bounded check events are recorded under this finding. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-a1281ed5952076) · Etingof-idempotent-sign
