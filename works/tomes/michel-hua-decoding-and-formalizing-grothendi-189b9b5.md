# Michel Hua, Decoding and Formalizing Grothendieck

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T4-IV-SF-HUA-INVERSE-BLOCK-ORDER

**Documented** · checked primary-TeX inverse-order correction

Definitions1132--1134, theorem1136--1144, proof1146--1156; line1151; PDF extraction locator printed231

*Version*  
Official version3 primary TeX part18.tex; actual PDF image unavailable

**Reading or claim**

~~~~text
\subsubsection*{Hua: the order in the inverse block map}
\label{scc:sf-hua-inverse-order}
Hua's Theorem~46.4(3) asserts invertibility
of a full split-extension morphism when
both endpoint maps are invertible
\citep{Hua2026}. The definitions give
\[
 f:M\to M',\qquad \varphi:L\to L',
 \qquad w:M\to L',\qquad
 F(m,l)=(fm,\varphi l+wm).
\]
The primary TeX source, file \texttt{part18.tex},
line1151, prints the inverse's third component
in the order \(-f^{-1}w\varphi^{-1}\)
\citep{HuaInverseOrderPrimaryTeXC7}.
The PDF text extraction at printed page231
reports the same order. No actual visible
image of that PDF page was obtained in the
present check, so the direct confirmation is
the primary TeX, not a separately viewed
typeset glyph.

The typed inverse is
\[
 F^{-1}(m',l')
   =\bigl(f^{-1}m',
      \varphi^{-1}l'-\varphi^{-1}wf^{-1}m'\bigr).
\]
Its off-diagonal map has domain \(M'\) and
target \(L\). The two off-diagonal composite
terms are respectively
\[
 \varphi(-\varphi^{-1}wf^{-1})+wf^{-1}=0,
 \qquad
 \varphi^{-1}w+(-\varphi^{-1}wf^{-1})f=0 .
\]
Their diagonal terms are the identity.
This proves both inverse identities and
preserves the theorem's invertibility conclusion.
The same map, including the full row data,
is proved in
Theorem~\ref{scc:thm-strict-comparison}
and its proof on
p.~\pageref{scc:proof-strict-comparison}.

The bounded source finding concerns this
written composition order. The primary TeX
was freshly read at its definition, theorem
and proof paragraphs; neither a fresh Lean
execution nor a new audit of the surrounding
claims is asserted. The current explicit
typing and inverse comparison are credited
to GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Hua: the order in the inverse block map}
\label{scc:sf-hua-inverse-order}
Hua's Theorem~46.4(3) asserts invertibility
of a full split-extension morphism when
both endpoint maps are invertible
\citep{Hua2026}. The definitions give
\[
 f:M\to M',\qquad \varphi:L\to L',
 \qquad w:M\to L',\qquad
 F(m,l)=(fm,\varphi l+wm).
\]
The primary TeX source, file \texttt{part18.tex},
line1151, prints the inverse's third component
in the order \(-f^{-1}w\varphi^{-1}\)
\citep{HuaInverseOrderPrimaryTeXC7}.
The PDF text extraction at printed page231
reports the same order. No actual visible
image of that PDF page was obtained in the
present check, so the direct confirmation is
the primary TeX, not a separately viewed
typeset glyph.

The typed inverse is
\[
 F^{-1}(m',l')
   =\bigl(f^{-1}m',
      \varphi^{-1}l'-\varphi^{-1}wf^{-1}m'\bigr).
\]
Its off-diagonal map has domain \(M'\) and
target \(L\). The two off-diagonal composite
terms are respectively
\[
 \varphi(-\varphi^{-1}wf^{-1})+wf^{-1}=0,
 \qquad
 \varphi^{-1}w+(-\varphi^{-1}wf^{-1})f=0 .
\]
Their diagonal terms are the identity.
This proves both inverse identities and
preserves the theorem's invertibility conclusion.
The same map, including the full row data,
is proved in
Theorem~\ref{scc:thm-strict-comparison}
and its proof on
p.~\pageref{scc:proof-strict-comparison}.

The bounded source finding concerns this
written composition order. The primary TeX
was freshly read at its definition, theorem
and proof paragraphs; neither a fresh Lean
execution nor a new audit of the surrounding
claims is asserted. The current explicit
typing and inverse comparison are credited
to GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Evidence**

~~~~text
The already proved inverse has off-diagonal map \(-\varphi^{-1}wf^{-1}:M^\prime\to L\); both displayed composite terms vanish.
~~~~

**Scope**  
What still holds: The theorem invertibility conclusion survives with the exact typed inverse; no audit of surrounding claims is asserted.

**Attribution**  
Official primary TeX directly read after19:15:39 and before19:17:59. No visible PDF231 image, local byte hash or Lean execution. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-HUA-INVERSE-BLOCK-ORDER
