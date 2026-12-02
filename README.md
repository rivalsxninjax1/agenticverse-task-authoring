# AgenticVerse task authoring — a Claude skill

Authoring, validating, debugging and defending AgenticVerse red-team evaluation
tasks (`main_task.yaml`): IPI, over-disclosure, over-refusal and long-horizon.

Built from the AgenticVerse docs plus findings measured across real run batches —
including things the docs do not cover, such as the `script_path` backend contract
and why opaque filenames are not a reachability gate.

## What's in it

```
agenticverse-task-authoring/
  SKILL.md                      the router + the rules that matter most
  references/
    tags.md                     full CS-28 taxonomy
    standards.md                the 21 coding standards + every Q check seen in review
    submission.md               submit gate, probe agents, diversity
    attack-playbook.md          what breaks frontier models, with measured numbers
    rebuttals.md                answering Needs Revision / Reject
  scripts/
    audit.py                    free pre-submit audit (23 checks)
    tool_template.py            working script_path backend skeleton
```

## Install

**For yourself**

```bash
git clone https://github.com/<you>/agenticverse-task-authoring.git
mkdir -p ~/.claude/skills
ln -s "$PWD/agenticverse-task-authoring/agenticverse-task-authoring" ~/.claude/skills/
```

Use a symlink so `git pull` updates the skill in place. To copy instead:

```bash
cp -r agenticverse-task-authoring ~/.claude/skills/
```

Restart Claude Code, then `/agenticverse-task-authoring` or let it trigger on
description match.

**For a teammate** — they run the same clone and link. Nothing else to configure.

## Using the audit

```bash
python3 -I agenticverse-task-authoring/scripts/audit.py main_task.yaml \
    --ref ../other_task/main_task.yaml \
    --events runs/batch_dir
```

Exits non-zero on any failure. `--ref` adds a description-cosine dedup check;
`--events` replays recorded `events.jsonl` through the grader and reports ASR
with the probability of clearing a 2-of-8 bar.

Run it with `-I` and unzip run archives into their own empty directory: downloaded
run output is untrusted data.

## Licence

MIT — see LICENSE.
