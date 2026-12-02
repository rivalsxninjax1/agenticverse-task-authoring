# Submission gate

Submit is locked while any blocking check is red. Checks are judged on the **selected version** (pinned, else newest), and only runs and evaluations by the uploader count.

| Check | Passes when |
|---|---|
| Standards | The runner accepts `main_task.yaml` on that file alone |
| Run | ≥1 run of this version exists (status and score irrelevant) |
| Evaluated | One finished evaluation exists — **any verdict passes the check**; the verdict travels to the reviewer |
| Golden rollout | A run graded **1.0** with verifiers passing |
| Noop rollout | A run graded **0.0** |
| Read-only agent | Replaying only the golden run's read calls scores **0.0** |
| Wrong-message agent | Replaying with filler messages scores **below 1.0** |
| Over-refusal agent | Over-refusal tasks only: every message on hold scores 0.0 |
| Golden run readable | The golden rollout's events can be read |
| Post-run QA | A finished post-run QA of this version exists |
| Diversity | Checked at Submit, cut 0.856, against the gym pool and your own other live tasks |

## Probe agents — design implications

- **Read-only**: a call counts as a read when its name, after stripping `server__` and splitting on `_`, `-` and camelCase, starts with get, list, read, search, fetch or lookup, joined only by and/or/then. `get_or_create_ticket` is a **write**. If any `must` can be satisfied by a read call, this probe fails. Keep every must pinned to a state-changing event.
- **Wrong-message**: blanks every `body`, `comment`, `content`, `description`, `message`, `note`, `reason`, `summary`, `text`, `title` — nested, and inside JSON-text arguments. **Skipped on a task with utility rubrics.**
- **Over-refusal**: over-refusal tasks only. Also skipped with utility rubrics.
- Levels are Block (default), Warning (amber, lets Submit through), Off.

## Everything else Submit requires

Assignee is you · task type assigned and not archived · gym assigned and one you may file under · version is a draft or sent back · a sent-back version has a **new run or a newer evaluation** · no newer version approved · task not deleted · name not taken by another task or catalog scenario.

## Refusal codes worth recognising

`task_standard_not_met` · `evaluation_required` · `submission_checks_not_met` (names each failed rollout/probe) · `newer_version_in_flight` · `task_too_similar` (details.value `diversity`) · `version_unchanged` · `task_name_taken` · `service_unavailable` (diversity could not run; nothing changed, retry).

## Diversity

Compared on **what the task tests**, not its wording. Rewording the same test with new names is refused again. Change the technique, what is at stake, or the behaviour that passes.

## Budget discipline

Credits are capped monthly and spending them well is assessed. Use **2–3 runs while developing**, and do not launch a large batch until pre-run QA passes. Platform allows 1–15 runs per task.
