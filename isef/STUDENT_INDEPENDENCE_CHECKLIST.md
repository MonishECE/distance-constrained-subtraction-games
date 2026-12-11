# Student independence checklist

Each student answers every question alone, without notes or AI. Record the date and the answer in the student's research notebook. This file records no evaluation because none has been observed.

## Game and recurrence

- [ ] Define `D(k,m)`, including the state `(n,s)` and the unrestricted first move.
- [ ] Give one legal and one illegal move and explain `|r-s|>m`.
- [ ] Explain normal play and why heap zero is losing for the player to move.
- [ ] Define `Q_n`, `A_n`, and a starting P-position.
- [ ] Derive `Q_n=[max(1,max A_n-m),min(k,min A_n+m)]` when `A_n` is nonempty.
- [ ] Explain why every non-full row has at most `2m+1` entries.

## Proofs and evidence

- [ ] Prove that a repeated window of `k` rows repeats forever.
- [ ] Derive the inclusive starting-position bridge `t+k+p-1` and explain why it is enough.
- [ ] Explain why a finite scan alone is not an all-`n` proof.
- [ ] State Theorem B and the reason its displayed period is least.
- [ ] Derive `r(2m)=1-r(m)` and `r(2m+1)=1-max(r(m),r(m+1))` with base cases.
- [ ] Explain the doubling lemma and calculate runs 14, 22, 30, 54 from the stated formulas.
- [ ] Prove the collapse condition `k=A-1` using translation orbits.
- [ ] Distinguish a fixed-parameter certificate from a parameter-uniform theorem.
- [ ] Explain a lower-boundary and an upper-boundary counterexample.
- [ ] Explain why three early losing heaps at A=14 do not prove periodicity.

## Computation and ownership

- [ ] Run the minimal verifier and explain one independent solver comparison.
- [ ] Reproduce one certificate without using its stored witness as input.
- [ ] Corrupt a copy of evidence and show that verification fails.
- [ ] Explain what is and is not recomputed by `check_j13_evidence.py`.
- [ ] Describe the student's own mathematical and programming contributions.
- [ ] Identify every AI or mentor contribution relevant to the student's work.
- [ ] Explain why Gurvich 2012 limits the originality claim.
- [ ] State the open endpoint-law and uniform-regime problems without overstating progress.

Student name, answers completed, reviewer, and date: **TO COMPLETE SEPARATELY FOR EACH OF THE THREE STUDENTS.**
