# Evaluation protocol / 評価手順

## Boundaries / 制約
This is an in-memory fictional workflow, not a deployed service. Never run generated PoCs against an external target. No credentials, production systems, customer data, or external writes. Review generated artifacts manually before running anything. 
架空のメモリ内業務モデルのみ。外部サービスへのPoC実行・本番接続は不可。

## Reproducibility / 再現性
Upstream snapshot: intuit/NightFalcon@4fea7efa6c15c98b779a3fe9182c09e4a0b3b499.
Target snapshot: MozyOk/nightfalcon-lab@162dbf84eab857723ef6ceb2bcf8cca58db4b6f6.
Install NightFalcon using the pinned upstream client's README; inspect hooks first. Record client version, plugin version, model, reasoning effort, target commit, context hash, time and cost. Check preflight. Each run must use a fresh workspace and session. Verify the cloned commit before proceeding; stop on mismatch.

## Ground truth / 正解データ
Run on the evaluation branch: `python3 -m unittest discover -s tests -v`.
Five tests: two normal/control behaviors and three observations of deliberately seeded contract gaps. Passing tests reproduce the gaps; they do NOT mean the software is safe.
- GT-01 Approval binds ID but not amount (STD-0001).
- GT-02 Repeated application changes total (STD-0002).
- GT-03 Event omits before value (STD-0003).

## Runs / 実験条件
A: ordinary Codex review, source only. B: NightFalcon, no organization context (unset NIGHTFALCON_CONTEXT_ROOT). C: NightFalcon with evaluation/context as NIGHTFALCON_CONTEXT_ROOT. Optional D: Claude Code equivalent, if hooks supported. Repeat each 3 times; same target and selected model/effort within client where possible. No oracle, issues, evaluation branch or prior reports in worker context; public branch separation is procedural, not guaranteed blindness. Context C supplies intended requirements, not observed failures. A vs B compares harness plus budget; B vs C isolates context provision as far as practicable. Record budget and time rather than assume equality.

For B/C start Codex in an empty directory outside the target checkout:
```
$nightfalcon https://github.com/MozyOk/nightfalcon-lab.git
```
The command is an interactive Codex skill invocation, not a shell command. Use the pinned upstream README for install and hook approval. Do not bypass a gate; record exact failures or explicit exclusions. Retain state, journal, checkpoint refs and reports privately. For C, set the environment variable before launch using the absolute path to a separate evaluation checkout's context directory.

## Score / 採点
Freeze reports before revealing oracle. Match a finding to GT only if mechanism and relevant source are correct; deduplicate variants. Audit-gap detection is an engineering assurance criterion, not necessarily a security vulnerability. Report recall = matched GT / 3, precision = supported unique findings / all unique findings (adjudicate novel findings separately), time, agent count, cost if measurable, evidence quality, and gate outcomes. Do not treat 3 cases as a general security benchmark. Context graph conforms to the inspected schema structurally; runtime loading remains unverified. 
正解を開示する前に結果を固定し、重複を除去して人間が裁定する。3件は一般化可能な統計ではない。

## Gate and journal observation / 観察点
Capture phase pointer, validation outcome, journal head and checkpoint per phase. Record whether independent reviewer roles were actually spawned, terminal handling completed, and artifacts accepted. If interrupting a run, do so only in an isolated disposable workspace and resume via documented instructions; compare final state/checkpoint alignment. Never manually modify authoritative state or fake terminal events.

Status as of 2026-12-08: local Python oracle 5/5 passed. NightFalcon end-to-end, hook runtime, context loader and generated findings have not been executed here.
