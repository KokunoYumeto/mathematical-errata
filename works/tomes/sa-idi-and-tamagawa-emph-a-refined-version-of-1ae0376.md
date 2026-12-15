# Sa\\"idi and Tamagawa, \\emph{A refined version of Grothendieck\\textquotesingle s anabelian conjecture for hyperbolic curves over finite fields} \\cite{SaidiTamagawa2018}

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

2 documented

## T3B-sf-saidi-tamagawa-density

**Documented** · Misprint (the density threshold in the inspected first arXiv version).

Introduction, p.~3; Definition~2.6, p.~13; Remark~2.8(i), p.~14

*Version*  
arXiv:1708.08773v1, 28 August 2017; no assertion about an uninspected final publication

**Reading or claim**

~~~~text
Remark~2.8(i) excludes density one for an \(A\)-large set of primes.
~~~~

**Correction or proposal**

~~~~text
The introduction of the same version excludes density zero, which is the intended threshold. The full current explanation and dependency comparison are at \ref{rem-charp-density}.
~~~~

**Evidence**

~~~~text
The already printed counterexample at \ref{rem-charp-density}, p.~\pageref{rem-charp-density}, takes \(\Sigma\) to be all primes. Its complementary Tate target is trivial, so the nontrivial arithmetic Galois group maps noninjectively to it. Thus \(\Sigma\) is \(A\)-large and has density one.
~~~~

**Scope**  
What still holds: The point-separation arguments use Definition~2.6, Remark~2.8(ii), and Proposition~2.12 and do not use the density-one exclusion.

**Attribution**

~~~~text
GPT-6 Astra (OpenAI), ChatGPT Pro mode, the inherited \texttt{reconstruction\_finish} reader, compared the actual v1 introduction, definition, and remark line by line. A separate effort setting is not recorded. Check recorded: CHARP-CURRENT-rem-charp-density;. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:saidi-tamagawa-density

## T3B-sf-saidi-tamagawa-complementary-field

**Documented** · Misprint in the supplied proof (the included/complementary character index).

Proposition~2.5 proof, lines~1690--1800; determinant at~1710--1726 and fixed field/bound at~1787--1800

*Version*  
Supplied arXiv:1708.08773 TeX; SHA-256 \\nolinkurl{21ebe066a9c5716c382c7681284d4ce8243df348953234db86d78003b41fb5c5}

**Reading or claim**

~~~~text
After \((\rho^{\det})^2=\chi_\Sigma^{2a}\), the proof defines \(F_0=\bar k^{\ker((\rho^{\det})^2)}\) and calls it proper by \(k\)-largeness of \(\Sigma\).
~~~~

**Correction or proposal**

~~~~text
The fixed-field step must use the complementary character for the complementary denominator bound. This is a local index qualification; no complete replacement proof of Proposition~2.5 or statement about an uninspected published PDF is claimed.
~~~~

**Evidence**

~~~~text
The recorded source comparison identifies the included character as faithful here, so the displayed fixed field is \(\bar k\). The next denominator bound is on \((q^{2a\ell^n}-1)_{\Sigma'}\), and requires the complementary-character kernel.
~~~~

**Scope**

~~~~text
What still holds: The current support argument, Lemma~\ref{lem-charp-support}, p.~\pageref{lem-charp-support}, uses Proposition~2.12 and its own complementary Jacobian kernel. The later Lemma~2.7 route uses its determinant argument directly. Neither imports the defective fixed-field step.
~~~~

**Attribution**  
The record calls this a proposed source-reading qualification, not a theorem refutation or new independent proof. A separate effort setting is not recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-b177ec7b6f52ee) · sf:saidi-tamagawa-complementary-field
