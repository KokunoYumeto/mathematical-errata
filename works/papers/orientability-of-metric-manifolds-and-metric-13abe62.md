# Orientability of metric manifolds and metric spaces with curvature bounds

Nicola Cavallucci, Denis Marti, Andrea Mondino and Raquel Perales

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## ART-E17

**Reported** · source qualification

Definition 4.6, p. 22 and equation (4.1)

*Version*  
arXiv:2610.03968v1

**Reading or claim**

~~~~text
Definition4.6 calls any collection with T=sum(phi_i#[[theta_i]]) and additive masses a parametrization, without requiring disjoint image charts. Equation(4.1) then sets theta=sum(theta_i composed with phi_i inverse), and claims ||T||=|theta|lambda_E H^k on E. This signed formula fails for allowed overlapping charts with opposite coordinate orientations.
~~~~

**Evidence**

~~~~text
Take X=R, K1=K2=[0,1], phi1(t)=t, phi2(t)=1−t, theta1=1_[0,1], theta2=−1_[0,1]. For any test (f,pi), phi2#[[theta2]](f,pi)=integral_0^1 (−1)f(1−t)(−pi'(1−t))dt=integral_0^1 f(x)pi'(x)dx, the same positive interval current as phi1#[[theta1]]. Thus T=2[[0,1]] and its mass is2 times Lebesgue measure on[0,1]; the two chart masses add exactly, satisfying Definition4.6. But the displayed theta is1−1=0 almost everywhere on(0,1), and lambda_E=1, so the claimed mass formula would give zero.

The repair is to use pairwise disjoint image charts, or incorporate the relative orientation signs before adding signed coefficients. The absolute multiplicity is well defined after this correction. This is a defect in the general signed parametrization formula and the formulation of Lemma4.10 using it, not a counterexample to the orientation correspondence of Section6: construction(6.1) explicitly uses pairwise disjoint compact charts and degree signs, so its mass calculation has the required convention.
~~~~

[Source](../../SOURCES.md#src-94999b180ae371) · Finding 17 · lines 144–148 · [Original passage or record](https://arxiv.org/abs/2610.03968v1)
