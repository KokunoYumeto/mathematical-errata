# Real Analysis: Modern Techniques and Their Applications, second edition

Gerald B. Folland

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## OA7-C6-2042-09

**Documented** · endpoint and product notation in electronic readings

Exercise 50 p. 69, domain and subtraction hint, G 2180–2181, W 4300–4308, D 3956–3961.

*Version*  
Real Analysis, second edition, 1999. I compared the GitHub Pages PDF index (G), wiige.top PDF index (W), and DjVu transcription (D). No claim about a printed glyph. · 1999 · John Wiley &amp; Sons · ISBN 0-471-31716-0

**Reading or claim**

~~~~text
The displayed height variable ranges over \([0,\infty]\), but the product uses the real Borel factor in G and D and the hint subtracts the height from an extended positive function. W renders the subscript as \(m\).
~~~~

**Correction or proposal**

~~~~text
Use \(0\le y<\infty\) and the product \(\mathcal M\otimes\mathcal B(\mathbb R)\) restricted to nonnegative heights. Alternatively put zero mass at the extra endpoint and test the order relation directly. Sections have length \(f(x)\) for either inequality, so Tonelli yields the conclusion.
~~~~

**Evidence**

~~~~text
If \(f\equiv+\infty\) on a singleton, the non-strict relation includes the infinite height. That point is outside the real factor, and the subtraction gives the undefined expression \(\infty-\infty\).
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2042-09

## OA7-C6-2048-01

**Documented** · symbol in electronic transcription

Proposition 2.34(a), p. 65. G 2087 versus G 2091 and W 4037, 4048.

*Version*  
Real Analysis, second edition, 1999. Electronic text comparison only, GitHub Pages rendering (G) and wiige.top rendering (W). · 1999 · John Wiley &amp; Sons · ISBN 0-471-31716-0

**Reading or claim**

~~~~text
G puts \(E\) in \(\mathcal M\times\mathcal N\) in the statement. The proof and W use the product sigma-algebra.
~~~~

**Correction or proposal**

~~~~text
Read \(E\in\mathcal M\otimes\mathcal N\), as in the conclusion of the proof. This is the same distinction as in Exercise 49(a) on p. 69.
~~~~

**Evidence**

~~~~text
A Cartesian product of collections consists of ordered pairs. Even interpreting these as rectangles misses, for example, the diagonal on two discrete points. That set has measurable sections and is covered by the proof.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2048-01

## OA7-C6-2042-04

**Documented** · variable and measure in electronic transcriptions

Theorem 2.37(b) p. 67. GitHub Pages indexed statement and DjVu lines 3850–3853 against wiige.top indexed lines 4140–4148.

*Version*  
Second edition, 1999. Comparison of electronic texts, not a claim about a printed glyph. · 1999 · John Wiley &amp; Sons · ISBN 0-471-31716-0

**Reading or claim**

~~~~text
Two transcriptions have \(h(x)=\int f^y\,d\nu\), whereas the third uses \(h(y)=\int f^y\,d\mu\).
~~~~

**Correction or proposal**

~~~~text
Use \(h(y)=\int_X f(x,y)\,d\mu(x)\), as in (2.38) and the third transcription.
~~~~

**Evidence**

~~~~text
Fixing \(y\) gives a function on the first space. If the two spaces are disjoint, integrating that function against a measure on the second one is not defined.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C6-2042-04

## OA7-C7-2202-01

**Documented** · known author-corrected ball-index slip, re-observed in the supplied edition

Theorem 5.9(a), printed p.161, final nested-ball inclusion in the proof; author first-five-printings errata p.3, entry for p.161 line -14.

*Version*  
Folland, G. B. (1999). Real Analysis: Modern Techniques and Their Applications (2nd ed.). Wiley. Held scan retains a first-five-printings erratum. · 1999 · John Wiley &amp; Sons · ISBN 0-471-31716-0

**Reading or claim**

~~~~text
The held proof displays \(\overline{B(r_N,x_N)}\subseteq U_N\cap B(r_1,x_1)\) for every positive integer \(N\). At \(N=1\), closure of the first ball need not be contained in that open ball. Folland already corrects the comparison index from one to zero in the author errata; this record claims no new discovery.
~~~~

**Correction or proposal**

~~~~text
Replace \(B(r_1,x_1)\) by \(B(r_0,x_0)\), exactly as the author errata specifies. The construction then gives \(\overline{B(r_N,x_N)}\subseteq U_N\cap B(r_0,x_0)\subseteq U_N\cap W\) for every \(N\geq1\). This is a proof-line index correction, not a failure of Baire’s theorem.
~~~~

**Evidence**

~~~~text
Use \(X=\mathbb R\), \(U_n=W=\mathbb R\), all centers zero, \(r_0=1/2\), \(r_1=1/4\), and \(r_n=2^{-n-2}\) for \(n\geq2\). These satisfy the nested-closure construction and the required radius bounds. At \(N=1\), \(\overline{B(r_1,0)}=[-1/4,1/4]\) is not a subset of \(B(r_1,0)=(-1/4,1/4)\). The actual p.161 image and the author errata p.3 were personally viewed. The old errata PDF has broken text encoding, so its correction was verified visually.
~~~~

**Attribution**  
The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-333b8b348ef11c) · C7-2202-01
