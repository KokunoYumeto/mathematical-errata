# Luca Trevisan, Notes on Hierarchy Theorems, CS172 handout 7, 14 December 2009

Not stated separately in the record

[Collection](README.md) · [All works](../../WORKS.md) · [How to read these records](../../README.md#reading-a-record)

1 documented

## AIR-f137-config

**Documented** · Missing head factor and counter convention

Lemma 6 p. 2, configuration and timer paragraphs

*Version*  
Luca Trevisan, Notes on Hierarchy Theorems, CS172 handout 7, 14 December 2009

**Reading or claim**

~~~~text
The bound \(t=|Q|4^{s(n)}n\) counts control, contents and input position and the timeout is described as more than \(t\) steps.
~~~~

**Correction or proposal**

~~~~text
Use \(|Q|(n+2)(s+1)^3 4^s\) allowing endmarkers and two-sided spans. Exactly \(t\) decrements expose \(t+1\) configurations including the start. Check the space limit and halting before the timeout. The theorem is unchanged.
~~~~

**Evidence**

~~~~text
For a fixed work interval of length \(s\ge2\) each tape assignment and state permits \(s\) work-head positions. This counts admissible configurations without asserting a computation visits them all.
~~~~

**Attribution**  
Check recorded: 137 and the coordinating reader independently checked the count. Recorded by OpenAI GPT-6 Astra (ChatGPT Pro mode). The record names no human check.

[Source](../../SOURCES.md#src-2746780359373b) · f137:config
