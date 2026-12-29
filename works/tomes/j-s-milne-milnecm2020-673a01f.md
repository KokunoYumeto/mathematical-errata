# J. S. Milne; MilneCM2020

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

8 documented

## T3B-E10-C6-A-MILNE-CM-COMMUTANT

**Documented** · misprint

Corollary7.4,p53

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
In the source's
notation, \(A/k\) has complex multiplication by the rational
étale algebra \(E\),
\[
 R=E\cap\operatorname{End}(A),\qquad
 E_\ell=E\otimes_{\mathbb Q}\mathbb Q_\ell,\qquad
 R_\ell=R\otimes_{\mathbb Z}\mathbb Z_\ell,
\]
with \(\ell\neq\operatorname{char}(k)\).
Corollary~7.4 lists the commutants of \(R\) in
\[
 \operatorname{End}_{\mathbb Q_\ell}(V_\ell A),\quad
 \operatorname{End}_{\mathbb Z_\ell}(T_\ell A),\quad
 \operatorname{End}^0(A),\quad \operatorname{End}(A)
\]
as \(E_\ell,R_\ell,F,R\), respectively.
~~~~

**Correction or proposal**

~~~~text
Replace only the third entry
\(F\) by \(E\). The complete list is
\[
 \begin{aligned}
 C_{\operatorname{End}_{\mathbb Q_\ell}(V_\ell A)}(R)&=E_\ell,\\
 C_{\operatorname{End}_{\mathbb Z_\ell}(T_\ell A)}(R)&=R_\ell,\\
 C_{\operatorname{End}^0(A)}(R)&=E,\\
 C_{\operatorname{End}(A)}(R)&=R.
 \end{aligned}
\]
The other three entries, Proposition~7.3, and its rational
rank-one conclusion are unchanged. In particular, this
correction does not assert integral freeness over a
nonmaximal order: the separate qualification in
Remark~7.6 still applies. The standing condition
\(\ell\neq\operatorname{char}(k)\) is retained.
~~~~

**Evidence**

~~~~text
The proof immediately below the
statement defines the rational endomorphism commutant and
concludes that it is \(E\). This also follows from the same
short argument with the hypotheses retained. Since \(R\)
spans \(E\) over \(\mathbb Q\),
\[
 C:=C_{\operatorname{End}^0(A)}(R)
    =C_{\operatorname{End}^0(A)}(E).
\]
The commutativity of \(E\) gives \(E\subseteq C\).
Faithfulness of the rational Tate realization and
Proposition~7.3 give
\[
 C\otimes_{\mathbb Q}\mathbb Q_\ell
 \subseteq\operatorname{End}_{E_\ell}(V_\ell A)
 \simeq E_\ell.
\]
Hence \(\dim_{\mathbb Q}C\leq\dim_{\mathbb Q}E\), and the
opposite inclusion forces \(C=E\), as the source's proof
states. The conclusion concerns an étale algebra, which
need not be a field.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The first source reader read the complete relevant CM text on pp.~49--55 and actually viewed pp.~50--53, including the list and its proof. The second reader read pp.~51--54 after seeing the first report, actually viewed p.~53, and checked the rational étale-algebra scope and the dimension argument. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-COMMUTANT

## T3B-E10-C6-A-MILNE-CM-CYCLOTOMIC-FIELD

**Documented** · misprint

Lemma9.5,p76

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
For a CM-field
\(E\) and \(s\in\mathbb A_{f,E}^{\times}\), the lemma prints
\[
 \operatorname{Nm}_{E/\mathbb Q}(s)
 \in\chi_{\mathrm{cyc}}\bigl(\operatorname{art}_k(s)\bigr)
       \,\mathbb Q_{>0}.
\]
The subscript on the Artin map is \(k\), whereas the
specified idele belongs to \(E\).
~~~~

**Correction or proposal**

~~~~text
Replace \(k\) by \(E\) in the
displayed Artin map. More explicitly, choose the lift
\(\sigma\) used in the proof and write
\[
 \operatorname{Nm}_{E/\mathbb Q}(s)
       \in\chi_{\mathrm{cyc}}(\sigma)\,\mathbb Q_{>0}.
\]
The expression
\(\chi_{\mathrm{cyc}}(\operatorname{art}_E(s))\) denotes the
same value: the restriction of the cyclotomic character
to \(\operatorname{Gal}(\overline{\mathbb Q}/E)\) factors
through its abelianization, so it is independent of the
chosen lift. The source's existing proof then gives
\[
 \begin{aligned}
 \operatorname{art}_{\mathbb Q}
    \bigl(\operatorname{Nm}_{E/\mathbb Q}(s)\bigr)
   &=\sigma|_{\mathbb Q^{\mathrm{ab}}}\\
   &=\operatorname{art}_{\mathbb Q}
       \bigl(\chi_{\mathrm{cyc}}(\sigma)\bigr).
 \end{aligned}
\]
The kernel of the finite-idele map
\(\operatorname{art}_{\mathbb Q}\) is the diagonal
\(\mathbb Q_{>0}\), which gives the corrected formula.
The reciprocity convention, the proof, and the use of
this lemma for the reflex-field norm in Lemma~9.7 are
unchanged.
~~~~

**Evidence**

~~~~text
The preceding convention defines
\(\operatorname{art}_k\) for the ideles of a general number
field \(k\); the lemma neither sets \(k=E\) nor supplies
an idele of \(k\). Its proof instead starts with
\[
 \sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E),
 \qquad
 \operatorname{art}_E(s)=\sigma|_{E^{\mathrm{ab}}},
\]
and uses the norm compatibility of this map with
\(\operatorname{art}_{\mathbb Q}\).
Thus the proof identifies the intended field subscript
without requiring an additional hypothesis.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**

~~~~text
After the coordinating reader
reported this candidate subscript error, the first source
reader reread the complete CM text on pp.~74--77 and
actually viewed pp.~76--77, comparing the local convention,
the lemma's statement, and every line of its proof. The reader is \texttt{editorial\_findings\_a}, using
GPT-6 Astra (OpenAI), ChatGPT Pro mode, with no separately
recorded effort setting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-CYCLOTOMIC-FIELD

## T3B-E10-C6-A-MILNE-CM-UNIQUENESS-MAP

**Documented** · misprint

Lemma9.8 proof,p77

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
The lemma seeks
a homomorphism
\[
 f:\operatorname{Gal}(E^{*\mathrm{ab}}/E^*)
      \longrightarrow\operatorname{Gal}(E^{\mathrm{ab}}/E)
\]
satisfying
\[
 f\circ\operatorname{art}_{E^*}
    =\operatorname{art}_E\circ N_\Phi
 \quad\text{on }\mathbb A_{f,E^*}^{\times}.
\]
Its first proof sentence attributes uniqueness to the
surjectivity of
\[
 \operatorname{art}_E:\mathbb A_{f,E}^{\times}
       \longrightarrow\operatorname{Gal}(E^{\mathrm{ab}}/E),
\]
the right vertical map of its diagram.
~~~~

**Correction or proposal**

~~~~text
Replace the entire displayed
map in that first proof sentence by
\[
 \operatorname{art}_{E^*}:\mathbb A_{f,E^*}^{\times}
       \longrightarrow
       \operatorname{Gal}(E^{*\mathrm{ab}}/E^*).
\]
For completeness, if \(f_1,f_2\) both make the source's
diagram commute, choose for each
\(g\in\operatorname{Gal}(E^{*\mathrm{ab}}/E^*)\)
an idele \(s\) with \(\operatorname{art}_{E^*}(s)=g\).
Then
\[
 f_1(g)=\operatorname{art}_E(N_\Phi(s))=f_2(g).
\]
This proves uniqueness with the correct surjection.
The existence argument is unchanged: continuity of
\(N_\Phi\) and
\(N_\Phi(E^{*\times})\subseteq E^\times\)
send the closure of \(E^{*\times}\) into the closure
of \(E^\times\), so the map descends through the
Artin kernels. The lemma's diagram, asserted homomorphism,
and conclusion are unchanged.
~~~~

**Evidence**

~~~~text
The values of the sought map
\(f\) are specified on the image of the left vertical map
\(\operatorname{art}_{E^*}\). Surjectivity of that map
determines \(f\) everywhere on its domain. Surjectivity
of the right vertical map is true but does not supply
this uniqueness argument. The convention on p.~76
provides the required left surjectivity because \(E^*\)
is a CM-field.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**

~~~~text
After the coordinating reader
reported this candidate, the first source reader reread
the convention on p.~76 and the complete statement,
diagram, and proof of Lemma~9.8 on p.~77, and actually
viewed p.~77 again. This is
\texttt{editorial\_findings\_a}, using GPT-6 Astra
(OpenAI), ChatGPT Pro mode, with no separately recorded
effort setting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-UNIQUENESS-MAP

## T3B-E10-C6-A-MILNE-CM-RESTRICTION-FIELD

**Documented** · misprint

Proposition9.9 proof,p77

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
For
\(s,s'\in\mathbb A_{f,E^*}^{\times}\) with equal Artin
images over \(E^*\), the proof chooses
\(\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)\)
by the displayed condition
\[
 \sigma|_{E^{\mathrm{ab}}}
   =\operatorname{art}_{E^*}(s)
   =\operatorname{art}_{E^*}(s').
\]
The restriction on the left is written over \(E\);
the two Artin images on the right act on
\(E^{*\mathrm{ab}}\).
~~~~

**Correction or proposal**

~~~~text
Choose a lift of the common
reflex-field Artin image, writing
\[
 \sigma|_{E^{*\mathrm{ab}}}
   =\operatorname{art}_{E^*}(s)
   =\operatorname{art}_{E^*}(s').
\]
Such a lift fixes \(E^*\). This supplies the restriction
used by the cyclotomic comparison in Lemma~9.7, or
equivalently by its norm identity and Lemma~9.5 applied
to \(E^*\). The remaining argument is the source's
existing argument: with
\[
 t=N_\Phi(s)N_\Phi(s')^{-1},
\]
Lemma~9.8 gives \(t\in\ker(\operatorname{art}_E)\), and
the cyclotomic comparison gives \(t\,\iota_E(t)\in E^\times\).
In \(\ker(\operatorname{art}_E)/E^\times\),
Lemma~9.6 says that conjugation fixes every element and
that the group is uniquely divisible. Thus the class of
\(t\) has square one and must be trivial. Hence
\[
 N_\Phi(s')\in N_\Phi(s)E^\times,
\]
as the proposition states. The repair changes only the
restriction field in the initial choice, not this
conclusion, the reflex norm, or the reciprocity convention.
It is separate from the idele-domain misprint in
Remark~9.11(a).
~~~~

**Evidence**

~~~~text
Lemma~9.8 immediately above
the proposition distinguishes the two groups
\[
 \operatorname{Gal}(E^{*\mathrm{ab}}/E^*)
 \quad\text{and}\quad
 \operatorname{Gal}(E^{\mathrm{ab}}/E)
\]
and relates them through the homomorphism induced by the
reflex norm. The right-hand side of the proof's displayed
choice belongs to the first group. A restriction to
\(E^{\mathrm{ab}}\) cannot in general be equated to an
automorphism of \(E^{*\mathrm{ab}}\).
The proposition does not assume \(E=E^*\).
In that special case the two field names coincide, but it
does not repair the general written choice.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
After seeing the coordinating reader's report, the first source reader reread complete CM pp.~74--77 and actually viewed pp.~76--77, including the field labels in the diagram of Lemma~9.8, the proposition's hypotheses, and the full proof. This is the same GPT-6 Astra (OpenAI), ChatGPT Pro mode source-aware reader, with no separately recorded effort setting. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-RESTRICTION-FIELD

## T3B-E10-C6-A-MILNE-CM-UNFINISHED-DUPLICATE

**Documented** · misprint

Remark1.24(b),p16,before equation(8)

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
After asserting
that \(V_\Phi\oplus V_{\iota\Phi}\) is a free
\(E\otimes_{\mathbb Q}k\)-module of rank one, the source
displays the unnumbered expression
\[
 N_\Phi(a)\,N_{\iota\Phi}(a)
\]
without a relation or right-hand side. It then repeats
the rank-one assertion and gives the complete identity
\[
 N_\Phi(a)\,N_{\iota\Phi}(a)
       =\operatorname{Nm}_{k/\mathbb Q}(a),
 \qquad a\in k^\times,
\]
as equation~(8).
~~~~

**Correction or proposal**

~~~~text
Delete the unnumbered unfinished
product and the repeated rank-one sentence that follows
it. Retain the first, explicit
\(E\otimes_{\mathbb Q}k\)-module statement and place
the complete equation~(8) immediately after it.
This removes the typesetting remnant without changing
equations~(8)--(10), their numbering, or the subsequent
reflex-norm argument.
~~~~

**Evidence**

~~~~text
The actual page image shows
the incomplete product and the repeated rank-one sentence
as distinct lines. The second product is completed by
its equality, norm, quantified variable, and equation
number; equations~(9) and (10) then continue from that
complete identity. The incomplete first display does
not express a separate mathematical assertion.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
Following the coordinating reader's report, the first source reader reread Remark~1.24(b) with the determinant construction and Proposition~1.23 on the same page, and actually viewed the original p.~16 again. This GPT-6 Astra (OpenAI), ChatGPT Pro mode comparison is source-aware and limited to the reported duplicate; no separate effort setting, independent discovery, or new mathematical proof credit is recorded. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-UNFINISHED-DUPLICATE

## T3B-E10-C6-A-MILNE-CM-RATIONAL-MULTIPLIER

**Documented** · misprint

Remark1.25,p17

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
Let \(E\) be a CM-algebra,
let \(c=\iota_E\) be its complex conjugation, and put \(F=E^c\).
The source defines \(T^E=\operatorname{Res}_{E/\mathbb Q}\mathbb G_m\),
\(T^F=\operatorname{Res}_{F/\mathbb Q}\mathbb G_m\), and
\[
 T=\mathbb G_m\times_{T^F}T^E,
 \qquad T^E\longrightarrow T^F,\quad a\longmapsto a\,c(a),
\]
using the scalar inclusion \(\mathbb G_m\to T^F\).
It then describes the rational points by
\[
 T(\mathbb Q)=\{a\in E^\times:a\,c(a)\in F^\times\}.
\]
~~~~

**Correction or proposal**

~~~~text
Replace the membership condition in
the rational-point display by membership in the diagonal copy
of \(\mathbb Q^\times\):
\[
 T(\mathbb Q)=
 \{a\in E^\times:a\,c(a)\in\mathbb Q^\times\cdot1_F\}.
\]
More generally, for a \(\mathbb Q\)-algebra \(B\), the definition is
\[
 \begin{split}
 T(B)=\{(b,a)&\in B^\times\times(E\otimes_{\mathbb Q}B)^\times:\\
       &a(c\otimes1)(a)=1_F\otimes b\}.
 \end{split}
\]
This changes neither the codomain \(F^\times\) of the norm map
itself nor the inverse-embedding formula in Proposition~1.26
on the same page. The scalar norm identity preceding the
remark continues to show that the reflex norm factors through
this torus. The printed and corrected conditions agree when
\(F=\mathbb Q\); that special case does not justify the
unrestricted displayed formula.
~~~~

**Evidence**

~~~~text
For every \(a\in E^\times\),
\[
 c\bigl(a\,c(a)\bigr)=c(a)a=a\,c(a),
\]
so the printed membership in \(F^\times\) is automatic.
The fiber product imposes the stronger condition that this norm
be the image of a single rational scalar. The difference occurs
already for a quartic CM-field.

\begin{counterexample}[A real quadratic unit in the printed set]
\label{ce:milne-cm-rational-similitude-torus}
Take
\[
 F=\mathbb Q(\sqrt2),\qquad E=F(i),\qquad a=1+\sqrt2.
\]
Then \(a\in E^\times\) satisfies the condition printed in
Remark~1.25, but it does not belong to the rational points of
the fiber-product torus defined in that remark.
\end{counterexample}
\sourcecredit{The torus and the printed rational-point condition
are those of \citet[Remark 1.25, p.~17]{MilneCM2020}.
The following explicit witness checks that condition; it does
not concern a failure of the reflex-norm theorem.}

\begin{proof}
\label{proof:milne-cm-rational-similitude-torus}
The field \(F\) is totally real. Since \(i\notin F\), the extension
\(E/F\) is quadratic, and every embedding of \(E\) into
\(\mathbb C\) sends \(i\) to \(i\) or \(-i\). Thus \(E\) is a
totally imaginary quadratic extension of the totally real field
\(F\), hence a CM-field. Its complex conjugation fixes \(F\)
and sends \(i\) to \(-i\).

The element \(a\) is nonzero; in fact,
\[
 (1+\sqrt2)(\sqrt2-1)=1.
\]
Consequently \(a\in E^\times\), and, because \(c(a)=a\),
\[
 a\,c(a)=(1+\sqrt2)^2=3+2\sqrt2
          \in F^\times\setminus\mathbb Q^\times.
\]
The nonrationality follows from that of \(\sqrt2\).
Thus \(a\) satisfies the source's printed condition.

On the other hand, a rational point of the displayed fiber
product is a pair
\[
 (q,b)\in\mathbb Q^\times\times E^\times,
 \qquad b\,c(b)=q\,1_F.
\]
No such pair has \(b=a\), since \(3+2\sqrt2\) is not rational.
Projection to the second coordinate therefore excludes \(a\)
from \(T(\mathbb Q)\).
\end{proof}
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**

~~~~text
The session's first source reader,
\texttt{editorial\_findings\_a}, read the CM definitions and
reflex-norm discussion on pp.~11--18 and the relevant later
torus argument on pp.~78--80, and actually viewed pp.~16--17
and 78--80. The second reader,
\texttt{quadratic\_normalization\_clean}, read the first report
before comparing the primary definitions on pp.~10--11,
14--18, 31--35, and 74--80; it actually viewed pp.~17, 78,
and 79 and supplied the explicit witness above. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.
~~~~

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-RATIONAL-MULTIPLIER

## T3B-E10-C6-A-MILNE-CM-REFLEX-IDELE

**Documented** · misprint

Remark9.11(a),p78,idele domain

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
The remark places
the idele parameter in \(\mathbb A_{f,E}^{\times}\) while
describing the quasi-isogeny attached to
\(\sigma\in\operatorname{Gal}(\overline{\mathbb Q}/E^*)\)
by Theorem~9.10. Here \(E\) is the acting CM-algebra and
\(E^*\) is the reflex field. The reciprocity-map symbol in
the same sentence is a separate issue, treated in
Section~\ref{sf:milne-cm-reciprocity-normalization}.
~~~~

**Correction or proposal**

~~~~text
Read the parameter as
\[
 s\in\mathbb A_{f,E^*}^{\times}.
\]
This restores the domain of the already defined reflex norm
and makes the remark agree with the theorem it explains.
It changes neither Theorem~9.10 nor the direction of its
reflex-norm map, and it makes no assertion that the
associated quasi-isogeny is an actual integral isogeny or
the identity. If \(E=E^*\), the two written idele domains
coincide; the independent reciprocity-convention correction
in the next section still matters.
~~~~

**Evidence**

~~~~text
The determinant construction and
the discussion preceding the theorem give the map
\[
 N_\Phi:\mathbb A_{f,E^*}^{\times}
          \longrightarrow\mathbb A_{f,E}^{\times}.
\]
The Galois restriction in the parameter condition acts on
\(E^{*\mathrm{ab}}\), so its reciprocity map also has the
reflex-field domain. Theorem~9.10 itself uses that domain
correctly. In the general statement \(E\) may be a product
of CM-fields, whereas \(E^*\) is a field; even when \(E\)
is a field, it need not equal \(E^*\). No general
identification of the two idele groups is available.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The first reader read CM pp.~11--18 and 74--80 and actually viewed pp.~14, 17, 76, and 78--80. The second reader, after reading the first report, read pp.~14--18 and 74--80 and actually viewed pp.~17, 76, 78, and 79. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-REFLEX-IDELE

## T3B-E10-C6-A-MILNE-CM-ARTIN-INVERSE

**Documented** · misprint

Remark9.11(a),p78,reciprocity convention

*Version*  
Complex Multiplication v0.10,14July2020;108pages;SHA2560ac337a885d72f6938f15724b897f568fe350d0d754d0b52370b8f3a01d2e2b5.

**Reading or claim**

~~~~text
The opening of
Remark~9.11(a) selects its idele by
\[
 \operatorname{rec}(s)=\sigma|_{E^{*\mathrm{ab}}},
\]
while referring to the quasi-isogeny of the immediately
preceding theorem. The same remark retains the change
\(\alpha\mapsto\alpha\circ a^{-1}\) when
\(N_\Phi(s')=aN_\Phi(s)\), with \(a\in E^\times\).
This issue remains after correcting the idele domain to
\(\mathbb A_{f,E^*}^{\times}\).
~~~~

**Correction or proposal**

~~~~text
Preserving the theorem and the
remark's change-of-parameter formula, write
\[
 \operatorname{art}_{E^*}(s)=\sigma|_{E^{*\mathrm{ab}}},
 \quad\text{equivalently}\quad
 \operatorname{rec}_{E^*}(s)
       =\bigl(\sigma|_{E^{*\mathrm{ab}}}\bigr)^{-1}.
\]
For parameters \(s,s'\) with this same Artin image,
Proposition~9.9 gives \(N_\Phi(s')=aN_\Phi(s)\) for some
\(a\in E^\times\). The unique quasi-isogenies then satisfy
\[
 \alpha_{s'}=\alpha_s\circ a^{-1},
\]
because
\[
 \begin{aligned}
 V_f(\alpha_s\circ a^{-1})N_\Phi(s')
   &=V_f(\alpha_s)a^{-1}aN_\Phi(s)\\
   &=\sigma.
 \end{aligned}
\]
The symbols \(a\) and \(a^{-1}\) here act through the
specified CM algebra.

A consistent alternative can keep the condition
\(\operatorname{rec}_{E^*}(s)=\sigma|_{E^{*\mathrm{ab}}}\),
but must replace the accompanying formulas. Since
\(t=s^{-1}\) then satisfies the theorem's Artin condition,
the quasi-isogeny \(\beta_s:=\alpha_{s^{-1}}\) obeys
\[
 V_f(\beta_s)N_\Phi(s)^{-1}=\sigma.
\]
If \(N_\Phi(s')=aN_\Phi(s)\), its corresponding change is
\[
 \beta_{s'}=\beta_s\circ a,
\]
as follows by substituting
\(N_\Phi(s')^{-1}=N_\Phi(s)^{-1}a^{-1}\).
Consequently one cannot switch the reciprocity symbol
while retaining both of the original accompanying
formulas. The minimal correction is to the remark's
symbol; Theorem~9.10 with its stated convention is
unchanged. Neither convention removes its quasi-isogeny
factor without a separate argument.
~~~~

**Evidence**

~~~~text
The source explicitly defines
\[
 \operatorname{art}_K(s)=\operatorname{rec}_K(s)^{-1}
\]
on p.~76. Theorem~9.10 uses
\(\operatorname{art}_{E^*}(s)=\sigma|_{E^{*\mathrm{ab}}}\)
and the identity
\[
 V_f(\alpha_s)N_\Phi(s)=\sigma
 \quad\text{on }V_fA.
\]
Here \(V_fA\) is the finite rational Tate realization and
\(\alpha_s\) is an \(E\)-quasi-isogeny. Thus the remark's
printed \(\operatorname{rec}\) condition does not select
the parameter used by that theorem. The two conditions
coincide on an abelian Galois element of order at most two,
but differ whenever that element does not equal its inverse.
This is a parameter issue even when inversion preserves an
entire subgroup image.
~~~~

**Scope**  
Recorded in checkpoint 10 of the run; not in its later checkpoint (records), and the records do not say why

**Attribution**  
The first source reader read the complete CM text on pp.~74--80 and actually viewed pp.~76 and 78--80, confirming the printed convention and the theorem's formula. The second reader read those pages after the first report, actually viewed pp.~76, 78, and 79, and checked both the Artin-based repair and the alternative reciprocity-based change of quasi-isogeny. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-d82047445c3827) · C6-A-MILNE-CM-ARTIN-INVERSE
