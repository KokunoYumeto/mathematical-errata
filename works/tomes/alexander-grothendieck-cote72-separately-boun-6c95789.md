# Alexander Grothendieck, cote72; separately bounded Hua68.1 and supplied assessment

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

4 documented

## T4-IV-SF-C72-SF_QUADRATIC_INTERSECTION

**Documented** · quadratic-law subgroup and geometric versus infinitesimal nonidentity

Cote72 physical23--25,40--43; bracketed and later corrected stages distinguished

*Version*  
Complete originalPDF and supplied full transcription; cancelled/bracketed/requalified source stages retained

**Reading or claim**

~~~~text
\subsubsection*{Quadratic preservation and geometric nonidentity}
\label{qci:sf-quadratic-intersection}
Complete originals72/23--25,40--43 and their full supplied French
transcriptions were read. The early sheets impose the quadratic
condition on a commuting rank-one map, then revise the nonidentity
conditions. Physical24 inserts invertibility of $2$ in its odd case;
25 explicitly recognizes that the indicated antipodism becomes
identity in odd rank in characteristic two. These qualifications
are retained \cite{Grothendieck72QuadraticCentralizerC7}.

The later40 display writes the eigenvalue-difference parameter as
$\mu_i=2$, whereas our retained operator convention has
$\mu_i=\lambda_i-1$ and reflections with $\lambda_i=-1$ have
$\mu_i=-2$. In characteristic two these two values have the same
image under $\mathbf Z\to R$. The characteristic-two example here
therefore uses the explicitly stated operators and that coefficient
map; no unrestricted sign identification is made. The overwritten
quadratic expressions on40 are compared through the full law
\eqref{qci:eq-condition}, keeping both its mixed term and $q(w)$.

Physical42's margin already warns that the distinguished solution
can vanish in characteristic-two fibers. In the bracketed $n=1$
example on43, the factor $2$ in the unit hypothesis $2\rho$ is
deleted, leaving $\rho$ a unit while retaining a section declared
nonidentity on every fiber. Its later proposition restores the
stronger $\sigma\widetilde\rho$ unit hypothesis. These are distinct
source stages. The exact example in
\eqref{qci:eq-characteristic-two-form} has $\rho=1$ and normalized
preserving group $\mu_2$. It has no nonidentity geometric point,
although its section at $1+\epsilon$ over the dual numbers is a
nonidentity automorphism. The specialization and tensor maps in the
proof verify both assertions. They do not turn that infinitesimal
section into one nonidentity on each geometric fiber.

The earlier assessment labels the unqualified local-nonidentity
reading false \cite{PriorCharacteristicTwoCentralizerC7}. The
current treatment retains the source's corrected qualifications,
leaves the unspecified local topology unspecified, and proves the
exact subgroup and each stated test-algebra comparison. It does not
use point counting to replace a scheme equation. The current printed
proof and coefficient expansion are by GPT-6 Astra (OpenAI), ChatGPT
Pro mode; Grothendieck's construction and the earlier correction
retain their respective credits. The earlier projective-kernel theorem
is reused only through the explicit scalar and parameter maps printed
with the example.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{Quadratic preservation and geometric nonidentity}
\label{qci:sf-quadratic-intersection}
Complete originals72/23--25,40--43 and their full supplied French
transcriptions were read. The early sheets impose the quadratic
condition on a commuting rank-one map, then revise the nonidentity
conditions. Physical24 inserts invertibility of $2$ in its odd case;
25 explicitly recognizes that the indicated antipodism becomes
identity in odd rank in characteristic two. These qualifications
are retained \cite{Grothendieck72QuadraticCentralizerC7}.

The later40 display writes the eigenvalue-difference parameter as
$\mu_i=2$, whereas our retained operator convention has
$\mu_i=\lambda_i-1$ and reflections with $\lambda_i=-1$ have
$\mu_i=-2$. In characteristic two these two values have the same
image under $\mathbf Z\to R$. The characteristic-two example here
therefore uses the explicitly stated operators and that coefficient
map; no unrestricted sign identification is made. The overwritten
quadratic expressions on40 are compared through the full law
\eqref{qci:eq-condition}, keeping both its mixed term and $q(w)$.

Physical42's margin already warns that the distinguished solution
can vanish in characteristic-two fibers. In the bracketed $n=1$
example on43, the factor $2$ in the unit hypothesis $2\rho$ is
deleted, leaving $\rho$ a unit while retaining a section declared
nonidentity on every fiber. Its later proposition restores the
stronger $\sigma\widetilde\rho$ unit hypothesis. These are distinct
source stages. The exact example in
\eqref{qci:eq-characteristic-two-form} has $\rho=1$ and normalized
preserving group $\mu_2$. It has no nonidentity geometric point,
although its section at $1+\epsilon$ over the dual numbers is a
nonidentity automorphism. The specialization and tensor maps in the
proof verify both assertions. They do not turn that infinitesimal
section into one nonidentity on each geometric fiber.

The earlier assessment labels the unqualified local-nonidentity
reading false \cite{PriorCharacteristicTwoCentralizerC7}. The
current treatment retains the source's corrected qualifications,
leaves the unspecified local topology unspecified, and proves the
exact subgroup and each stated test-algebra comparison. It does not
use point counting to replace a scheme equation. The current printed
proof and coefficient expansion are by GPT-6 Astra (OpenAI), ChatGPT
Pro mode; Grothendieck's construction and the earlier correction
retain their respective credits. The earlier projective-kernel theorem
is reused only through the explicit scalar and parameter maps printed
with the example.

We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{proposition}[The exact quadratic condition in the centralizer]
\label{qci:prop-intersection}
In the model of Theorem~\ref{ucr:thm-centralizer}, let $q:E\to R$
be a quadratic form and $B_q$ its polarization. An invertible
$g=cI+t w\pi$ preserves $q$ exactly when the following identity of
quadratic polynomials, equivalently quadratic laws, holds:
\begin{equation}
 (c^2-1)q(x)+ct\pi(x)B_q(w,x)
                  +t^2\pi(x)^2q(w)=0.
 \label{qci:eq-condition}
\end{equation}
The coefficient equations define a closed subgroup of the linear
centralizer. Its inclusion, coefficient extraction, inverses and
arbitrary base changes are the restrictions of the maps already
proved there. For $c=1$ both the mixed and the $q(w)$ term remain.

Over every $\mathbf F_2$-algebra, take $n=1$, $\lambda_0=\lambda_1=1$,
$\beta_0=1$, and coordinates $(x,y,z)$ in $(s_0,a_0,a_1)$. Put
\begin{equation}
 q=y^2+z^2+xy+yz,\qquad w=s_0+a_1,\qquad \pi=x,\qquad\rho=1.
 \label{qci:eq-characteristic-two-form}
\end{equation}
Both $\tau_i$ preserve this form, $B_q(w,-)=0$ and $q(w)=1$.
The normalized preserving subgroup in $U_1$ has equation $t^2=0$
and is isomorphic to $\mu_2$ by $v=1+t$, with inverse $t=v-1$.
The full linear isometric centralizer is $\mu_2\times\mu_2$ through
$c$ and $1+t/c$.
Its normalized subgroup has only the identity on every geometric
field, but has a nonidentity section over the finite free faithfully
flat extension $\mathbf F_2[\epsilon]/\epsilon^2$.
Every geometric specialization of that section is identity.
\end{proposition}
~~~~

**Evidence**

~~~~text
We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{proposition}[The exact quadratic condition in the centralizer]
\label{qci:prop-intersection}
In the model of Theorem~\ref{ucr:thm-centralizer}, let $q:E\to R$
be a quadratic form and $B_q$ its polarization. An invertible
$g=cI+t w\pi$ preserves $q$ exactly when the following identity of
quadratic polynomials, equivalently quadratic laws, holds:
\begin{equation}
 (c^2-1)q(x)+ct\pi(x)B_q(w,x)
                  +t^2\pi(x)^2q(w)=0.
 \label{qci:eq-condition}
\end{equation}
The coefficient equations define a closed subgroup of the linear
centralizer. Its inclusion, coefficient extraction, inverses and
arbitrary base changes are the restrictions of the maps already
proved there. For $c=1$ both the mixed and the $q(w)$ term remain.

Over every $\mathbf F_2$-algebra, take $n=1$, $\lambda_0=\lambda_1=1$,
$\beta_0=1$, and coordinates $(x,y,z)$ in $(s_0,a_0,a_1)$. Put
\begin{equation}
 q=y^2+z^2+xy+yz,\qquad w=s_0+a_1,\qquad \pi=x,\qquad\rho=1.
 \label{qci:eq-characteristic-two-form}
\end{equation}
Both $\tau_i$ preserve this form, $B_q(w,-)=0$ and $q(w)=1$.
The normalized preserving subgroup in $U_1$ has equation $t^2=0$
and is isomorphic to $\mu_2$ by $v=1+t$, with inverse $t=v-1$.
The full linear isometric centralizer is $\mu_2\times\mu_2$ through
$c$ and $1+t/c$.
Its normalized subgroup has only the identity on every geometric
field, but has a nonidentity section over the finite free faithfully
flat extension $\mathbf F_2[\epsilon]/\epsilon^2$.
Every geometric specialization of that section is identity.
\end{proposition}
~~~~

**Scope**

~~~~text
What still holds: The bracketed source43 claim with only \(\rho\) a unit is false as stated at its nonidentity-on-every-geometric-fiber scope. The complete quadratic-law coefficient subgroup is proved, with the characteristic-two \(\mu_2\) and \(\mu_2\times\mu_2\) maps, infinitesimal section and geometric specializations. Earlier corrected source24/25/42 and the later stronger43 qualification remain intact.
~~~~

**Attribution**  
Individual-view clocks were not captured. Earlier25/87/88 readings are disclosed; no inherited checks72 proof, audit or program was opened. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_QUADRATIC\_INTERSECTION

## T4-IV-SF-C72-SF_GROUP

**Documented** · group construction and exact human-scope credit

Cote72 physical38, archive37

*Version*  
Complete originalPDF and supplied full transcription; cancelled/bracketed/requalified source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The one-parameter group and the original and project theorem scopes}
\label{ucr:sf-group}
The complete original72/38 (archive folio37) and its full supplied
French transcript were read. It defines
$\operatorname{Spec}\mathcal O[T]_{1+\rho T}$, the product
$t+s+\rho ts$, and the multiplicative map $t\mapsto1+\rho t$.
An insertion specifies smoothness, commutativity and relative dimension
one. The asserted isomorphism criterion is that $\rho$ be a unit
\cite{Grothendieck72GroupUrhoC7}.
The lower expression identifying $\rho$ with a parameter polynomial
has deletions and a $\lambda/\beta$ convention change. We define
$\rho=\pi(w)$ through the exact normalized basis; no cancelled
polynomial is silently restored.

Hua's Theorem68.1 was freshly read in the primary PDF extraction,
printed p.~347, with its supplied prose verification notes and the
dual-number unit test. It states the exact all-ring point law and
unit criterion used here \cite[Theorem68.1, p.~347]{Hua2026}.
Its explicit scope paragraph on p.~349 excludes the group-scheme
smoothness, projective centralizer and flag statements from that
formalized scope. No Lean execution, complete local PDF hash or
actual Hua page-image view is claimed. The smooth chart, differential
inverse and all Hopf maps are proved in the reader text.

The earlier assessment cites Sekiguchi--Oort--Suwa and MRT as well
as Hua \cite{PriorGroupUrhoC7}. Those historical external papers and
the inherited proof/audit were not freshly read in this block; the
current source credit does not enlarge their inspected scope.
Grothendieck receives credit for the group construction, Hua for
his exact point statement, and GPT-6 Astra (OpenAI), ChatGPT Pro mode,
for the complete printed scheme and inverse-map proof.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The one-parameter group and the original and project theorem scopes}
\label{ucr:sf-group}
The complete original72/38 (archive folio37) and its full supplied
French transcript were read. It defines
$\operatorname{Spec}\mathcal O[T]_{1+\rho T}$, the product
$t+s+\rho ts$, and the multiplicative map $t\mapsto1+\rho t$.
An insertion specifies smoothness, commutativity and relative dimension
one. The asserted isomorphism criterion is that $\rho$ be a unit
\cite{Grothendieck72GroupUrhoC7}.
The lower expression identifying $\rho$ with a parameter polynomial
has deletions and a $\lambda/\beta$ convention change. We define
$\rho=\pi(w)$ through the exact normalized basis; no cancelled
polynomial is silently restored.

Hua's Theorem68.1 was freshly read in the primary PDF extraction,
printed p.~347, with its supplied prose verification notes and the
dual-number unit test. It states the exact all-ring point law and
unit criterion used here \cite[Theorem68.1, p.~347]{Hua2026}.
Its explicit scope paragraph on p.~349 excludes the group-scheme
smoothness, projective centralizer and flag statements from that
formalized scope. No Lean execution, complete local PDF hash or
actual Hua page-image view is claimed. The smooth chart, differential
inverse and all Hopf maps are proved in the reader text.

The earlier assessment cites Sekiguchi--Oort--Suwa and MRT as well
as Hua \cite{PriorGroupUrhoC7}. Those historical external papers and
the inherited proof/audit were not freshly read in this block; the
current source credit does not enlarge their inspected scope.
Grothendieck receives credit for the group construction, Hua for
his exact point statement, and GPT-6 Astra (OpenAI), ChatGPT Pro mode,
for the complete printed scheme and inverse-map proof.

\begin{theorem}[The group $U_\rho$ over an arbitrary base]
\label{ucr:thm-group}
For a commutative ring $R$ and $\rho\in R$, the affine scheme
\[
 U_\rho=\operatorname{Spec}R[t,(1+\rho t)^{-1}]
\]
is a smooth commutative group scheme of relative dimension one.
For every $R$-algebra $S$ its points are exactly the elements $t\in S$
for which $1+\rho t$ is a unit. Its product, identity and inverse are
\begin{equation}
 t*s=t+s+\rho ts,\qquad 0,\qquad
 t^{-1}_{*}=-\frac{t}{1+\rho t}.
 \label{ucr:eq-law}
\end{equation}
The natural homomorphism $j_\rho:U_\rho\to\mathbf G_m$ is
$t\mapsto1+\rho t$. When $\rho=0$, the coordinate $t$ gives
$U_0\simeq\mathbf G_a$. When $\rho$ is a unit, $j_\rho$ is an
isomorphism with inverse $v\mapsto(v-1)/\rho$.
Surjectivity of $j_\rho(S)$ for every $R$-algebra $S$ is equivalent
to $\rho\in R^\times$. All these maps commute with arbitrary base
change, and the same construction glues for a global scalar on a scheme.
\end{theorem}
~~~~

**Evidence**

~~~~text
\begin{theorem}[The group $U_\rho$ over an arbitrary base]
\label{ucr:thm-group}
For a commutative ring $R$ and $\rho\in R$, the affine scheme
\[
 U_\rho=\operatorname{Spec}R[t,(1+\rho t)^{-1}]
\]
is a smooth commutative group scheme of relative dimension one.
For every $R$-algebra $S$ its points are exactly the elements $t\in S$
for which $1+\rho t$ is a unit. Its product, identity and inverse are
\begin{equation}
 t*s=t+s+\rho ts,\qquad 0,\qquad
 t^{-1}_{*}=-\frac{t}{1+\rho t}.
 \label{ucr:eq-law}
\end{equation}
The natural homomorphism $j_\rho:U_\rho\to\mathbf G_m$ is
$t\mapsto1+\rho t$. When $\rho=0$, the coordinate $t$ gives
$U_0\simeq\mathbf G_a$. When $\rho$ is a unit, $j_\rho$ is an
isomorphism with inverse $v\mapsto(v-1)/\rho$.
Surjectivity of $j_\rho(S)$ for every $R$-algebra $S$ is equivalent
to $\rho\in R^\times$. All these maps commute with arbitrary base
change, and the same construction glues for a global scalar on a scheme.
\end{theorem}
~~~~

**Scope**  
What still holds: The group theorem proves the full arbitrary-base affine scheme, Hopf maps, smooth chart and differential/lifting maps, universal unit criterion and both special-fiber comparisons. The exact all-ring point statement is credited to the actually read Hua68.1 scope; the complete scheme refinement has current authorship.

**Attribution**  
Individual-view clocks were not captured. Earlier25/87/88 readings are disclosed; no inherited checks72 proof, audit or program was opened. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_GROUP

## T4-IV-SF-C72-SF_CENTRALIZER

**Documented** · full linear/projective centralizers and typed dual operation

Cote72 physical39, archive38

*Version*  
Complete originalPDF and supplied full transcription; cancelled/bracketed/requalified source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The linear commutant, projective descent and dual operation}
\label{ucr:sf-centralizer}
The full original72/39 (archive folio38) and its full transcription
state the maps from $U_\rho$ and from $\mathbf G_m\times U_\rho$,
then call both isomorphisms \cite{Grothendieck72CentralizersC7}.
Hua's Theorem68.1 supplies the exact all-ring linear commutant and
unit-group statement \cite[Theorem68.1, p.~347]{Hua2026}.
The current theorem prints its full coefficient inverse and proves
the projective passage in rank at least three by a rank-one minor
over the original ring, then fppf-local matrix lifts and parameter
descent. Its integral rank-two witness explains the exact rank scope.
No claim that all projective sections lift to global matrices is used.

The source changes the word ``contragredient'' to ``transpose'' for
the dual operation. For $N=w\pi$, the exact transpose is
$N^\vee(\psi)=\psi(w)\pi$; the contragredient uses the inverse
parameter $-t/(1+\rho t)$. The explicit evaluation and inverse
identities in the reader paragraph relate those two actions.
The same tensor symbol is written twice on39, but the typed domain
of the second action is the dual module; the evaluation map, rather
than an untyped equality, determines its tensor order.

The earlier assessment already separates the linear point statement
from the projective descent \cite{PriorFullCentralizersC7}. Its
reported Hu/MRT sources and inherited proof were not freshly read.
Grothendieck's announced construction and Hua's exact linear result
are credited above. The full printed proof and projective extension
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The linear commutant, projective descent and dual operation}
\label{ucr:sf-centralizer}
The full original72/39 (archive folio38) and its full transcription
state the maps from $U_\rho$ and from $\mathbf G_m\times U_\rho$,
then call both isomorphisms \cite{Grothendieck72CentralizersC7}.
Hua's Theorem68.1 supplies the exact all-ring linear commutant and
unit-group statement \cite[Theorem68.1, p.~347]{Hua2026}.
The current theorem prints its full coefficient inverse and proves
the projective passage in rank at least three by a rank-one minor
over the original ring, then fppf-local matrix lifts and parameter
descent. Its integral rank-two witness explains the exact rank scope.
No claim that all projective sections lift to global matrices is used.

The source changes the word ``contragredient'' to ``transpose'' for
the dual operation. For $N=w\pi$, the exact transpose is
$N^\vee(\psi)=\psi(w)\pi$; the contragredient uses the inverse
parameter $-t/(1+\rho t)$. The explicit evaluation and inverse
identities in the reader paragraph relate those two actions.
The same tensor symbol is written twice on39, but the typed domain
of the second action is the dual module; the evaluation map, rather
than an untyped equality, determines its tensor order.

The earlier assessment already separates the linear point statement
from the projective descent \cite{PriorFullCentralizersC7}. Its
reported Hu/MRT sources and inherited proof were not freshly read.
Grothendieck's announced construction and Hua's exact linear result
are credited above. The full printed proof and projective extension
are by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{theorem}[Linear and projective centralizers]
\label{ucr:thm-centralizer}
For every $n\geq0$, the common fixed module is $Rw$, and every
endomorphism commuting with all $\tau_i$ is uniquely
\begin{equation}
 g=cI+tN.
 \label{ucr:eq-commutant}
\end{equation}
Composition in these coordinates is
$(c,t)(d,s)=(cd,cs+dt+\rho ts)$, and
\[
 \det g=c^{n+1}(c+\rho t).
\]
The invertible locus has $c,c+\rho t\in R^\times$, and its canonical
group isomorphism is
\begin{equation}
 \mathbf G_m\times U_\rho\xrightarrow{\sim}
 \operatorname{Aut}(E,(\tau_i)),\qquad
 (c,u)\longmapsto c(I+uN).
 \label{ucr:eq-linear-centralizer}
\end{equation}
For $n\geq1$ the projective centralizer in the fppf sheaf
$\operatorname{PGL}(E)=\operatorname{GL}(E)/\mathbf G_m$ is
canonically $U_\rho$, by $u\mapsto[I+uN]$.
All coefficient extraction, inverse maps and group maps commute with
marked-model isomorphisms and arbitrary scalar extension.
\end{theorem}
~~~~

**Evidence**

~~~~text
We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{theorem}[Linear and projective centralizers]
\label{ucr:thm-centralizer}
For every $n\geq0$, the common fixed module is $Rw$, and every
endomorphism commuting with all $\tau_i$ is uniquely
\begin{equation}
 g=cI+tN.
 \label{ucr:eq-commutant}
\end{equation}
Composition in these coordinates is
$(c,t)(d,s)=(cd,cs+dt+\rho ts)$, and
\[
 \det g=c^{n+1}(c+\rho t).
\]
The invertible locus has $c,c+\rho t\in R^\times$, and its canonical
group isomorphism is
\begin{equation}
 \mathbf G_m\times U_\rho\xrightarrow{\sim}
 \operatorname{Aut}(E,(\tau_i)),\qquad
 (c,u)\longmapsto c(I+uN).
 \label{ucr:eq-linear-centralizer}
\end{equation}
For $n\geq1$ the projective centralizer in the fppf sheaf
$\operatorname{PGL}(E)=\operatorname{GL}(E)/\mathbf G_m$ is
canonically $U_\rho$, by $u\mapsto[I+uN]$.
All coefficient extraction, inverse maps and group maps commute with
marked-model isomorphisms and arbitrary scalar extension.
\end{theorem}
~~~~

**Scope**

~~~~text
What still holds: The centralizer theorem proves the full linear coefficient classification for \(n\geq0\), and the projective fppf centralizer for \(n\geq1\), with the exact rank-two boundary witness. All inverse coefficient maps, unit conditions, dual transpose/contragredient maps and base changes are printed; no global matrix lift is assumed.
~~~~

**Attribution**  
Individual-view clocks were not captured. Earlier25/87/88 readings are disclosed; no inherited checks72 proof, audit or program was opened. Check events recorded: independent re-proof; targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_CENTRALIZER

## T4-IV-SF-C72-SF_DIVISOR_TORSOR

**Documented** · full two-section divisor and specified-section comparison

Cote72 physical39--40,87--89; full relative divisor retained

*Version*  
Complete originalPDF and supplied full transcription; cancelled/bracketed/requalified source stages retained

**Reading or claim**

~~~~text
\subsubsection*{The two sections retain their full divisor structure}
\label{std:sf-divisor-torsor}
Complete originals72/39--40,87--89 and their supplied transcriptions
were read. The first pair states the start torsor; the later sheets
recover the flag from its first point. Physical89 writes the group
as acting identically on the divisor defined by the two sections,
and explicitly calls it their product of relative divisors
\cite{Grothendieck72StartsDivisorC7}. Thus the doubled structure when
the sections coincide is part of the actual source, not a later
replacement of its reduced notation.

The existing flag theorem is reused through
\eqref{std:eq-normalization}: the earlier $\pi$-normalized vector
and the present $\phi_0$-normalized vector differ by the stated unit,
and the two rational parameters are inverse on their precise open
loci. The current proof gives the full divisor algebra and every
inverse projective-stabilizer map. It also distinguishes, by an
explicit reduction map and matrix witness, the stabilizer of the
specified section from that of reduced support over a nonreduced
base. Over a field the specified section is a reduced point.

The earlier $C,D$ swaps on87 and overwritten final $D|C$ and omitted
$h_0$ on88 were already recorded with their exact maps on
p.~\pageref{pin:sf-flag-pencils}; they are not counted again as new
findings here. Physical89 ends with an unfinished new combinatorial
paragraph. Its broader unmarked-category scholium is not selected
as an additional theorem in this block.
Hua's exact normalized-start point statement is credited
\cite[Theorem68.1, p.~347]{Hua2026}, and the earlier assessment is
preserved \cite{PriorStartsDoubledDivisorC7}. The complete divisor,
projective descent and inverse-normalization proof is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the already proved flag classification
retains its original proof event.
~~~~

**Correction or proposal**

~~~~text
\subsubsection*{The two sections retain their full divisor structure}
\label{std:sf-divisor-torsor}
Complete originals72/39--40,87--89 and their supplied transcriptions
were read. The first pair states the start torsor; the later sheets
recover the flag from its first point. Physical89 writes the group
as acting identically on the divisor defined by the two sections,
and explicitly calls it their product of relative divisors
\cite{Grothendieck72StartsDivisorC7}. Thus the doubled structure when
the sections coincide is part of the actual source, not a later
replacement of its reduced notation.

The existing flag theorem is reused through
\eqref{std:eq-normalization}: the earlier $\pi$-normalized vector
and the present $\phi_0$-normalized vector differ by the stated unit,
and the two rational parameters are inverse on their precise open
loci. The current proof gives the full divisor algebra and every
inverse projective-stabilizer map. It also distinguishes, by an
explicit reduction map and matrix witness, the stabilizer of the
specified section from that of reduced support over a nonreduced
base. Over a field the specified section is a reduced point.

The earlier $C,D$ swaps on87 and overwritten final $D|C$ and omitted
$h_0$ on88 were already recorded with their exact maps on
p.~\pageref{pin:sf-flag-pencils}; they are not counted again as new
findings here. Physical89 ends with an unfinished new combinatorial
paragraph. Its broader unmarked-category scholium is not selected
as an additional theorem in this block.
Hua's exact normalized-start point statement is credited
\cite[Theorem68.1, p.~347]{Hua2026}, and the earlier assessment is
preserved \cite{PriorStartsDoubledDivisorC7}. The complete divisor,
projective descent and inverse-normalization proof is by GPT-6 Astra
(OpenAI), ChatGPT Pro mode; the already proved flag classification
retains its original proof event.

We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{theorem}[Starts and the automorphisms fixing the two-section divisor]
\label{std:thm-divisor-torsor}
Put $W=\bigcap_{i=1}^n\ker\phi_i$. Then $W=Rs_0\oplus Rw$.
In $D=\mathbf P_{\rm lines}(W)$ write $[x:y]$ for the line of
$xs_0+yw$, and put
\[
 c=\mathbf P(Rw),\qquad d=\mathbf P(R(w-\rho s_0)).
\]
Their sum as effective Cartier divisors is
\begin{equation}
 Z=c+d:\quad x(x+\rho y)=0.
 \label{std:eq-divisor}
\end{equation}
It lies in the chart $y\ne0$ and has algebra
$R[z]/(z(z+\rho))$, with $z=x/y$, finite free of rank two over $R$.
There are canonical inverse scheme maps
\begin{equation}
 U_\rho\xrightarrow{\sim}D\setminus Z,
 \qquad t\longmapsto[1:t],\qquad t=y/x.
 \label{std:eq-open-torsor}
\end{equation}
The corresponding vectors $s_0+tw$ are exactly the starts satisfying
$\phi_0(s)=1$, $\phi_i(s)=0$ for $i>0$, and the complete orbit-basis
condition. Through the precise maps of
Theorem~\ref{pin:thm-flag-pencils}, the nondegenerate flags form the
same $U_\rho$-torsor.

The subgroup of $\operatorname{PGL}(W)$ whose restriction to the
scheme $Z$ is the identity is also canonically $U_\rho$, by
\begin{equation}
 t\longmapsto
 \left[\begin{pmatrix}1&0\\t&1+\rho t\end{pmatrix}\right].
 \label{std:eq-divisor-stabilizer}
\end{equation}
This is the restriction to $W$ of $I+tN$ in the full projective
centralizer. All inverse maps, actions, marked arrows and scalar
extensions commute. At $\rho=0$ the group is $\mathbf G_a$; the
stabilizer of the specified section $c$ instead has matrices
$\left[\begin{smallmatrix}1&0\\t&a\end{smallmatrix}\right]$,
$a\in R^\times$, and product $(t,a)(s,b)=(t+as,ab)$.
Its restriction to the doubled section acts on $z$ by $a^{-1}z$.
Thus its pointwise-identity subgroup on that doubled scheme is
exactly $a=1$.
\end{theorem}
~~~~

**Evidence**

~~~~text
We retain the exact model and inverse basis maps of
Theorem~\ref{pin:thm-rigid-model}. Thus
\[
 E=Rs_0\oplus\bigoplus_{i=0}^nRa_i,\qquad a_{-1}=s_0,
 \qquad \tau_i=I+a_i\phi_i,
\]
where $\phi_i(a_{i-1})=1$, $\phi_i(a_i)=\mu_i=\lambda_i-1$,
$\phi_i(a_{i+1})=\beta_i$ when $i<n$, and all other entries vanish.
The $\lambda_i$ are units. Put $\beta_n=0$, $w_{n+1}=0$, $w_n=1$,
and define the remaining coefficients by
\begin{equation}
 w_{i-1}=-\mu_iw_i-\beta_iw_{i+1},\qquad
 w=\sum_{j=-1}^n w_j a_j,\qquad
 \rho=w_{-1},\qquad \pi\Bigl(\sum x_ja_j\Bigr)=x_{-1}.
 \label{ucr:eq-fixed-vector}
\end{equation}
Write $N=w\pi$. In particular $N^2=\rho N$.

\begin{theorem}[Starts and the automorphisms fixing the two-section divisor]
\label{std:thm-divisor-torsor}
Put $W=\bigcap_{i=1}^n\ker\phi_i$. Then $W=Rs_0\oplus Rw$.
In $D=\mathbf P_{\rm lines}(W)$ write $[x:y]$ for the line of
$xs_0+yw$, and put
\[
 c=\mathbf P(Rw),\qquad d=\mathbf P(R(w-\rho s_0)).
\]
Their sum as effective Cartier divisors is
\begin{equation}
 Z=c+d:\quad x(x+\rho y)=0.
 \label{std:eq-divisor}
\end{equation}
It lies in the chart $y\ne0$ and has algebra
$R[z]/(z(z+\rho))$, with $z=x/y$, finite free of rank two over $R$.
There are canonical inverse scheme maps
\begin{equation}
 U_\rho\xrightarrow{\sim}D\setminus Z,
 \qquad t\longmapsto[1:t],\qquad t=y/x.
 \label{std:eq-open-torsor}
\end{equation}
The corresponding vectors $s_0+tw$ are exactly the starts satisfying
$\phi_0(s)=1$, $\phi_i(s)=0$ for $i>0$, and the complete orbit-basis
condition. Through the precise maps of
Theorem~\ref{pin:thm-flag-pencils}, the nondegenerate flags form the
same $U_\rho$-torsor.

The subgroup of $\operatorname{PGL}(W)$ whose restriction to the
scheme $Z$ is the identity is also canonically $U_\rho$, by
\begin{equation}
 t\longmapsto
 \left[\begin{pmatrix}1&0\\t&1+\rho t\end{pmatrix}\right].
 \label{std:eq-divisor-stabilizer}
\end{equation}
This is the restriction to $W$ of $I+tN$ in the full projective
centralizer. All inverse maps, actions, marked arrows and scalar
extensions commute. At $\rho=0$ the group is $\mathbf G_a$; the
stabilizer of the specified section $c$ instead has matrices
$\left[\begin{smallmatrix}1&0\\t&a\end{smallmatrix}\right]$,
$a\in R^\times$, and product $(t,a)(s,b)=(t+as,ab)$.
Its restriction to the doubled section acts on $z$ by $a^{-1}z$.
Thus its pointwise-identity subgroup on that doubled scheme is
exactly $a=1$.
\end{theorem}
~~~~

**Scope**  
What still holds: The start theorem proves the full finite locally free two-section divisor, inverse open-torsor maps and its pointwise projective stabilizer. The flag classification is exactly reused via the two inverse normalization maps. A specified section and its reduced support over a nonreduced base are compared by the explicit reduction and matrix witness.

**Attribution**  
Individual-view clocks were not captured. Earlier25/87/88 readings are disclosed; no inherited checks72 proof, audit or program was opened. Check events recorded: independent re-proof; targeted proof check; used and rechecked in this run. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · IV-SF-C72-SF\_DIVISOR\_TORSOR
