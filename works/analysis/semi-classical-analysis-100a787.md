# Semi-classical Analysis

Guillemin and Sternberg

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 reported

## AN04-SOURCE-REPAIR-GS-DIVERGENCE

**Reported** · mathematical qualification

PDF/printed page 469, §14.6.2, nonstationary proof

*Version*  
January 13, 2010

**Reading or claim**

~~~~text
The displayed transposed amplitude omits the divergence term for the vector field X=grad(psi).
~~~~

**Correction or proposal**

~~~~text
The complete compact real nonstationary estimate follows by transposing the whole vector field, with its divergence, and iterating. The source theorem survives this proof repair.
~~~~

**Evidence**

~~~~text
For psi=x^2/2 on (1,2), a nonzero nonnegative smooth compact amplitude, the displayed i X(a/|dpsi|^2) integrates to -i integral a/x^2, whereas the left side of the asserted identity tends to zero as the frequency tends to zero. The correct amplitude is i div(a grad(psi)/|dpsi|^2). The Fourier integral of a/x^2 is entire in the frequency and nonzero at zero; it cannot vanish on any real tail. Hence the missing term also causes failures for arbitrarily large frequencies.
~~~~

[Source](../../SOURCES.md#src-07c48e230f0ca3) · AN04-SOURCE-REPAIR-GS-DIVERGENCE
