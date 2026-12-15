# Asayama, \\emph{Kummer-faithful fields with finitely generated absolute Galois group} \\cite{ReconAsayama}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## T3B-sf-asayama-radical-roots-unity

**Documented** · Misprint (omitted roots of unity in the radical-field definition).

Section~2, supplied lines~359--368

*Version*  
Supplied arXiv:2601.10298 TeX, \\nolinkurl{KFF20260115.tex}; SHA-256 \\nolinkurl{1eb1d4d437b567d978c0ba24700f16b8ac44621f92d9a06d8f80ac77ecbfcb36}

**Reading or claim**

~~~~text
The displayed field is \(F=K(\sqrt[\ell]{a_1},\ldots,\sqrt[\ell]{a_s})\), immediately followed by the Galois group \(\operatorname{Gal}(F/K(a,\zeta_\ell))\) and its finite Galois cosets.
~~~~

**Correction or proposal**

~~~~text
Include \(\zeta_\ell\) in the radical field, namely \(F=K(\zeta_\ell,\sqrt[\ell]{a_1},\ldots,\sqrt[\ell]{a_s})\), with the source\textquotesingle s existing notation and hypotheses.
~~~~

**Evidence**

~~~~text
The following Galois presentation requires the splitting field containing \(\zeta_\ell\); the displayed radical field has not included that element. The omission and exact following coset construction were identified in the inherited source audit.
~~~~

**Scope**

~~~~text
What still holds: The current radical constructions retain the required roots of unity explicitly; in particular the local comparison at Lemma~\ref{lem-recon-tameanchor}, p.~\pageref{lem-recon-tameanchor}, does not propagate the omission.
~~~~

**Attribution**  
GPT-6 Astra (OpenAI), ChatGPT Pro mode, the separate inherited human-credit reader, read supplied Section~2 at the recorded definitions and toral probability argument. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:asayama-radical-roots-unity
