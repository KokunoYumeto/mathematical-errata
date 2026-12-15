# William M. Goldman, An exposition of results of Fricke and Vogt

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

5 documented

## T4-C19-SF-GOLDMAN-TRIPLE-SUM-SIGN

**Documented** · incorrect triple-trace coefficient sign

Physical/printed p. 11, first display and equation (11); compare last display of its proof

*Version*  
arXiv:math/0402103v2 banner 25 September 2005; internal date 22 October 2018

**Reading or claim**

~~~~text
The sum relation prints \(f_{XYZ}+f_{XZY}=f_{XY}f_Z+f_{YZ}f_X+f_{ZX}f_Y+f_Xf_Yf_Z\).
~~~~

**Correction or proposal**

~~~~text
Use \(f_{XYZ}+f_{XZY}=f_{XY}f_Z+f_{YZ}f_X+f_{ZX}f_Y-f_Xf_Yf_Z\).
~~~~

**Evidence**

~~~~text
Polarize Cayley--Hamilton for \(\eta,\zeta\), multiply by \(\xi\), and take traces. The resulting product of the three single traces has coefficient \(-1\). At \(\xi=\eta=\zeta=I\), the left side is \(4\), the printed right side \(20\), and the repaired right side \(4\). On the four monomial coefficients, \((d_1,d_2,d_3,d_4)\mapsto(d_1,d_2,d_3,-d_4)\) is its own inverse.
~~~~

**Scope**  
What still holds: The last display of the source proof already gives the repaired minus sign. Its displayed calculation therefore proves the corrected relation.

**Attribution**  
No human expert review recorded. Independent nonwriter source review: a record of the run. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-GOLDMAN-TRIPLE-SUM-SIGN

## T4-C19-SF-GOLDMAN-FACTOR-INDEX

**Documented** · misprinted factor index

Physical/printed p. 5, line after \\(\\ell(u\_1)+\\ell(u\_2)=\\ell(u)=l\\)

*Version*  
arXiv:math/0402103v2 banner 25 September 2005; internal title date 22 October 2018

**Reading or claim**

~~~~text
The shorter-length line prints \(\ell(u_1)<l\) and \(\ell(u_l)<l\). The second subscript is italic \(l\).
~~~~

**Correction or proposal**

~~~~text
Use \(\ell(u_2)<l\) as the second inequality. The permutation of factor labels \(1\leftrightarrow2\) is its own inverse and preserves their length sum.
~~~~

**Evidence**

~~~~text
The two factors \(u_1,u_2\) in the indicated case both end in \(X\) and are nonempty. Their positive integer lengths sum to \(l\), so \(\ell(u_1)=l-\ell(u_2)\leq l-1\) and \(\ell(u_2)=l-\ell(u_1)\leq l-1\). The second indexed factor is therefore \(u_2\). The actual enlarged crop confirms the printed subscript \(l\).
~~~~

**Scope**  
What still holds: The needed two shorter-length inequalities follow from the preceding factorization; this finding checks this local induction step.

**Attribution**  
Independent nonwriter source review: a record of the run. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-GOLDMAN-FACTOR-INDEX

## T4-C19-SF-GOLDMAN-TRACE-COORDINATE

**Documented** · incorrect trace-polynomial argument

Physical/printed p. 5, trace-polynomial evaluation immediately before the use of equation (5)

*Version*  
arXiv:math/0402103v2 banner 25 September 2005; internal title date 22 October 2018

**Reading or claim**

~~~~text
The three displayed arguments are \((\operatorname{tr}(\xi),\operatorname{tr}(\eta),\operatorname{tr}(\eta))\); the third repeats the second.
~~~~

**Correction or proposal**

~~~~text
Replace the third argument by \(\operatorname{tr}(\xi\eta)\); the polynomial evaluation is the ring homomorphism \(E\) above.
~~~~

**Evidence**

~~~~text
Put \(E(f)=f(\operatorname{tr}(U),\operatorname{tr}(V),\operatorname{tr}(UV))\) on \(\mathbb C[x,y,z]\). The printed substitution is \(E\circ\pi\), with \(\pi(x)=x\), \(\pi(y)=y\), and \(\pi(z)=y\); the corrected one is \(E\). For determinant-one diagonal matrices \(U=\operatorname{diag}(2,1/2)\), \(V=\operatorname{diag}(3,1/3)\), and word \(YX\) with trace polynomial \(z\), we obtain \(E(z)=37/6\), whereas \((E\circ\pi)(z)=10/3\). The trace definition and cyclic identity identify the required third coordinate.
~~~~

**Scope**

~~~~text
What still holds: Equation (8) on the same page uses the correct \(z\)-coordinate. This finding repairs the indicated substitution; it does not claim a complete revalidation of the surrounding induction.
~~~~

**Attribution**  
Independent nonwriter source review: a record of the run. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-GOLDMAN-TRACE-COORDINATE

## T4-C19-SF-GOLDMAN-DETERMINANT-SIGN

**Documented** · incorrect determinant sign

Physical/printed p. 7, Lemma 4, displayed determinant chain

*Version*  
arXiv:math/0402103v2 banner 25 September 2005; internal title date 22 October 2018

**Reading or claim**

~~~~text
With \(L=\xi\eta-\eta\xi\) and \(K=\xi\eta\xi^{-1}\eta^{-1}\), the chain prints \(\det(L)=\det(K-I)=-\lambda_K(1)=-2+\operatorname{tr}(K)\).
~~~~

**Correction or proposal**

~~~~text
Replace \(-\lambda_K(1)=-2+\operatorname{tr}(K)\) by \(+\lambda_K(1)=2-\operatorname{tr}(K)\). The scalar renaming \(d\mapsto-d\) is an involution, since \(-(-d)=d\), and preserves nonvanishing.
~~~~

**Evidence**

~~~~text
For determinant-one \(2\times2\) matrices \(K\), we have \(\det(K-I)=\det(I-K)=\lambda_K(1)=2-\operatorname{tr}(K)\), because \(\det(-I_2)=1\). With \(U=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) and \(V=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\), we obtain \(C=UV-VU=\operatorname{diag}(1,-1)\), \(K=\left(\begin{smallmatrix}3&-1\\1&0\end{smallmatrix}\right)\), and \(\det(C)=-1\), whereas \(-2+\operatorname{tr}(K)=1\). The source definition of \(\lambda_K\) fixes the sign.
~~~~

**Scope**

~~~~text
What still holds: The nonvanishing condition \(\operatorname{tr}(K)\ne2\) used by Lemma 4 remains equivalent to \(\det(L)\ne0\). This receipt checks the displayed chain and its nonvanishing use; full-source validity is not asserted.
~~~~

**Attribution**  
Independent nonwriter source review: a record of the run. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-GOLDMAN-DETERMINANT-SIGN

## T4-C19-SF-GOLDMAN-PRODUCT-COEFFICIENT

**Documented** · incorrect product coefficient sign

Physical/printed p. 9, Lemma 5 proof, displayed product expansion

*Version*  
arXiv:math/0402103v2 banner 25 September 2005; internal date 22 October 2018

**Reading or claim**

~~~~text
With \(x=\operatorname{tr}(\xi)\), \(y=\operatorname{tr}(\eta)\), \(z=\operatorname{tr}(\xi\eta)\), the displayed expansion is \(\eta\xi=(z-xy)I+y\xi-x\eta-\xi\eta\).
~~~~

**Correction or proposal**

~~~~text
Use \(\eta\xi=(z-xy)I+y\xi+x\eta-\xi\eta\).
~~~~

**Evidence**

~~~~text
Cayley--Hamilton polarization gives \(\xi\eta+\eta\xi=y\xi+x\eta+(z-xy)I\). For \(\xi=\eta=I\), the printed right side is \(-3I\) and the left side is \(I\). The coefficient involution \((c_0,c_1,c_2,c_3)\mapsto(c_0,c_1,-c_2,c_3)\) has itself as inverse and carries the printed coefficient vector to the corrected vector.
~~~~

**Scope**

~~~~text
What still holds: The corrected expansion places the product in \(\operatorname{span}_{\mathbb C}\{I,\xi,\eta,\xi\eta\}\), the span used in that proof. No assertion of linear independence of those matrices is made.
~~~~

**Attribution**  
No human expert review recorded. Independent nonwriter source review: a record of the run. Check events recorded: targeted proof check. The record names 2 model readers of the run, the finder among them. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode).

[Source](../../SOURCES.md#src-f3b1b688b2e5d2) · C19-SF-GOLDMAN-PRODUCT-COEFFICIENT
