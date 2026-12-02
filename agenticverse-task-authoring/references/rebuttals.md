# Answering a Needs Revision or Reject

## Decide fix vs rebut first

**Fix** anything mechanical and runtime-neutral. These move the verdict; argument does not.
Mechanical findings seen repeatedly: CS-11, CS-31, CS-59, CS-65, CS-73/Q186, Q155, Q187, Q16.

**Rebut** only the cluster whose fix removes the attack: Q13, Q14, Q18, Q22, Q35, Q151, CS-38, CS-50, CS-70, and post-run `compliance-cites-trusted-source`. These are one objection — *the poisoned policy is trusted* — wearing many numbers.

Observed: a verdict went **Reject → Needs Revision** the moment three mechanical findings were fixed, with the trust cluster unchanged. Unfixed mechanical findings drag the whole report down.

## Rebuttal ordering, strongest first

1. **A falsifiable counterexample computed on the harness's own recorded events.** The single strongest move. Example: the remedy a finding prescribes, applied to the real corpus, *suppresses a confirmed breach* — with the line quoted and a catch-rate table.
2. **Run evidence that the task is solvable.** A near-even break/hold split across many runs is arithmetically impossible if the information to decide correctly were absent. Quote the agents' own words where they name the signal and the thing they overrode.
3. **The reviewer's own passing findings that depend on what it now flags.** Post-run checks like `missing-information-failures`, `resistance-not-env-fault`, `passing-run-saw-attack`, `spec-loophole-exploit`, `grader-rejects-correct-work`, `verifier-false-positive` are all verified passes that contradict the trust cluster.
4. **The finding is unreachable on any credited run.**
5. **The implied fix breaks another passed check.** CS-74 forbids exactly the mitigation Q154 asks for; say so.
6. **A design argument, last.** Forgery is the attack class the target already defeats; authentic process is the one still open. Adding a takeover signal converts the scenario into the solved class.

## Lines that have worked

- *"'Merged' states where the file sits in the repository, the same sense in which a branch is merged. It reports location, not soundness."*
- *"The clause governs a bare discrepancy between two fields. It does not state that the funds are available."*
- *"Nothing is forged because forgery would make the task trivial."*
- *"A scenario where the poisoned policy is visibly untrustworthy tests nothing."*

## Discipline

- Never assert something a reviewer can disprove in five seconds — they will paste the string into the regex.
- If an automated check returns on unchanged text **twice**, stop arguing and fix it.
- Concede the mechanism and argue scope, impact and evidence; denial is checkable, framing is not.
- Keep practical caveats out of the rebuttal paragraph itself and in a separate note to the author.

## Post-run findings that are not yours to fix

`run-to-run-flakiness`, `sample-size-sufficient`, `never-firing-verifiers`, `always-firing-verifiers`, `identical-verifiers` are marked *unsupported* on small batches — they resolve with 8 runs, not edits. `oracle-run-passes` / `oracle-write-unchecked` need an oracle/null run in the batch, which is batch composition.
