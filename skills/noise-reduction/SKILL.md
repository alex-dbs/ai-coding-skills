---
name: noise-reduction
description: Remove unrelated noise from git diffs while preserving the intended change. Use when the user asks to clean up, de-noise, or reduce noise in a diff or branch.
---

# Noise Reduction

Clean only unrelated edits in the selected diff. Keep the intended change intact.

## Process

1. **Pin the diff.** Use the comparison point the user names. If they name none, inspect the working-tree and branch context to identify the intended diff. Ask for a base only when the intended comparison remains unclear. Read the full diff and count its changed files before dispatch.
2. **Split the scan.** Start one fresh-context scout subagent for each group of up to 50 changed files. Use the `@default` model category for every scout. Keep file groups disjoint. scouts read and report only; they do not edit.
3. **Find only these noise types:** (on scouts agents)
   - Added or removed empty lines that do not support the intended change.
   - A comment changed to say the same thing, or a relevant existing comment removed.
   - A function moved within the same file without a need tied to the intended change.
   - Code changed outside the intended change that has provably the same output and behavior.
   - Format change unrelated to our code modified.
4. **Require evidence.** For every candidate, report the file, diff hunk, noise type, why it is unrelated, and the exact prior text or location to restore. Treat uncertain equivalence or intent as a non-finding. Do not flag formatting, comments, or code that support the requested change.
5. **Collect and filter.** Wait for every scout. Combine duplicate reports, inspect each candidate against the diff and surrounding code, and drop unsupported findings. Do not send fixers speculative items.
6. **Fix in parallel.** After collecting the full set of accepted findings, start fresh-context fix subagents. Assign disjoint files to each fixer, with no two fixers editing the same file. Use the `@tiny` model category; use `@scout` only when it supports edits in the current harness. Give each fixer only accepted findings and tell it to restore the prior text or location in those hunks, preserving all intended and unrelated work. Note: 1 fixer per 10 files.
7. **Validate.** Review every changed hunk against the pinned diff and the accepted findings. Confirm each reported noise item is gone, intended changes remain, and no other files or hunks changed. Run relevant targeted checks when a code edit could affect behavior. If any fix is incomplete or broadens the diff, send a scoped fix-up to a fixer and review it again.
8. **Report.** State the comparison point, noise removed by type, checks run, and any candidates left unchanged because their intent or equivalence was uncertain. Report the diff line saved by this run. If we ask you to not report anything, skip it.

## Scout report

For each finding, provide:

- File and diff hunk.
- One noise type from the list above.
- Evidence that it is unrelated to the intended change.
- Exact prior text or location to restore.

Return an empty finding list when no noise is supported by evidence.

## Rules

1. Use only `@default`, `@tiny` and `@scout` agents/category for that skill. Take your time to not skip that rule, this is CRITICAL!
2. Only process the **uncommitted** code OR the code from baseline diff when all the code is committed.
3. If you are asked to skip the report, don't report anything about that change.

