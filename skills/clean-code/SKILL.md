---
name: clean-code
description: Language-independent clean code rules for names, functions, comments, design, and tests. Use when writing or modifying code, reviewing a diff or pull request, refactoring, or explaining a clean code rule.
---

# Clean code

Use this skill to write, review, refactor, or explain code with one language-independent set of rules. Each rule has an ID, a requirement, a reason, and a neutral pseudocode example.

## Workflow

1. **Set the task.** Know which task you are doing:
   - **Write**: create or change code.
   - **Review**: find violations in existing code.
   - **Refactor**: improve structure while preserving observable behavior.
   - **Explain**: teach one or more rules.
   Read the code in scope, its callers, relevant tests, and the project's conventions.

2. **Read the rule files in scope.** Read each file in full before applying its rules:
   - `references/names.md` (N1-N7): names.
   - `references/functions.md` (F1-F7): parameters, returns, function boundaries, dependencies.
   - `references/comments.md` (C1-C5): comments and commented-out code.
   - `references/general.md` (G1-G19): boundaries, duplication, structure, state, constants, errors, coupling.
   - `references/tests.md` (T1-T7): coverage, test isolation, boundaries, bug regressions.

   Default to reading all five rule files. Skip a file only when the task is limited to another category, such as an explanation of comments only. For a code review, read `references/reviewing.md` and follow it instead. Follow the project's conventions when they differ from an example.

3. **Apply the rules at the mechanism level.** The examples are neutral pseudocode, not any language's syntax. Apply what the rule requires, then express it with the target language's idioms:
   - a named record can be a class, struct, record, data class, interface, named tuple, or object type.
   - polymorphic dispatch can be an interface, protocol, trait, virtual method, sealed union with exhaustive matching, or dispatch table.
   - a named constant can be a module constant, enum member, or immutable configuration value.
   - a private helper can be a private member, an unexported name, or a module that is not exported.

   Do not copy the pseudocode syntax into real code.

4. **Apply each rule to the task.**
   - **Write**: apply all applicable rules to the code you add or change.
   - **Review**: read `references/reviewing.md` and follow it.
   - **Refactor**: apply the rules while preserving observable behavior. Keep tests passing.
   - **Explain**: state the rule and its reason, then show a neutral example and the equivalent in the requested language.

   Fix the cause, not the symptom. Keep behavior unchanged unless the task changes it.

5. **Handle conflicts and scope.** When rules conflict, choose in this order: correctness, clarity, then locality of change. Rules are defaults, not quotas. Keep code simpler when an abstraction, a new type, or an indirection removes no real problem. Keep changes inside the task scope and report unrelated violations you find without fixing them.

6. **Verify and report.** Run the project's relevant checks for changed behavior. For a refactor, the relevant tests must pass before and after. In the report:
   - **Write**: list the rule IDs applied to non-trivial changes.
   - **Review**: list each violation with ID, location, and fix.
   - **Refactor**: list the rule IDs applied and the checks run.
   - **Explain**: give the rule, reason, and example.

   The task is complete when every code unit in scope is checked against every applicable rule, the relevant checks passed, or you state which check did not run and why.
