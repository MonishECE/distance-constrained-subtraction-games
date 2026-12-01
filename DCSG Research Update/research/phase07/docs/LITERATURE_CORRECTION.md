# Source comparison: Gurvich (2012)

**Status: directly checked against a full web transcription.** The team must
check the original report copy before making a final research citation.

The report is *On repetition-free subtraction games and vile-dopey integers*
by Vladimir Gurvich, RUTCOR Research Report RRR 1-2012 (January 2012).

The report first studies the rule that prohibits the same removal twice.
That is the distance rule with `m=0`. It later states the generalized rule
`|r-s| > m` and gives computer observations for `m=1` through `m=4`.

The report explicitly lists, for `m=1`:

- `k=58`: period 204, losing residues `0,86,145`;
- `k=59`: period 206, losing residues `0,86,146`;
- `k=57`: a proposed period 361 and several residues.

The first two patterns match the corresponding cases in Theorem B.
They cannot be reported as newly observed patterns.

The repository's independent tests also give a counterexample to the listed
`k=57` candidate pattern. At heap `n=419`, the move `29` reaches the losing
state `(390,29)`. Thus the starting heap is winning.
The earlier report labels its generalized patterns as observations without
accurate proofs. The counterexample does not disprove its main theorem.

## Contribution distinction

1. The game model and the two printed patterns are prior work.
2. The project contains exact finite-window proofs for 21 parameters.
3. It reports a much larger certified hierarchy.
4. The originality of the specific proofs and universal run structure is
   not yet established by a complete literature search.
5. The general endpoint formula remains open.

## Research source

Full report transcription:
https://paperzz.com/doc/7785513/on-the-repetition-free-subtraction-games-and-vile-dopey

Source location: Section 9, “Further generalizations and computer
experiments,” and its `m=1` examples. This URL is a transcription, not a
verified publisher-hosted PDF.

The team must write its own citations. Do not copy an AI-generated reference
into a Regeneron ISEF submission.
