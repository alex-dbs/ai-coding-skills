# AI Coding Skills

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A collection of agent skills for writing, reviewing, and improving code with AI.

## About

AI coding agents work better when they receive clear, focused instructions. This repository collects the skills I use every day for code quality, tests, and writing. Each skill follows the [Agent Skills](https://agentskills.io) format and works with any agent that supports that format.

The `simple-english`, `humanizer`, `meme-factory`, `tdd`, `writing-for-agents`, `codebase-design`, and `code-review` skills come from external repositories. I copied them here so one command installs the full set. Each row in the table below links to the upstream source.

## Skills

| Skill | What it does | Source |
| --- | --- | --- |
| [`clean-code`](skills/clean-code/SKILL.md) | Language-independent rules for names, functions, comments, design, and tests. Includes a review workflow with one sub-agent per rule category. | This repository |
| [`noise-reduction`](skills/noise-reduction/SKILL.md) | Removes unrelated edits from a git diff while preserving the intended change. | This repository |
| [`code-simplification`](skills/code-simplification/SKILL.md) | Simplifies code for clarity while preserving exact behavior. Covers structure, naming, redundancy, and incremental checks. | This repository |
| [`simple-english`](skills/simple-english/SKILL.md) | Writes and rewrites text in plain English in the spirit of ASD-STE100. | External: [AminBlg/SimpleEnglish](https://github.com/AminBlg/SimpleEnglish) |
| [`humanizer`](skills/humanizer/SKILL.md) | Finds and removes common signs of AI-generated writing. | External: [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit), originally [blader/humanizer](https://github.com/blader/humanizer) |
| [`meme-factory`](skills/meme-factory/SKILL.md) | Generates memes with the memegen.link API and textual meme formats. | External: [softaworks/agent-toolkit: meme-factory](https://github.com/softaworks/agent-toolkit/tree/main/skills/meme-factory) |
| [`tdd`](skills/tdd/SKILL.md) | Test-driven development with a red-green loop, seams, and guidance for test quality and mocking. | External: [mattpocock/skills: tdd](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) |
| [`codebase-design`](skills/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules, interfaces, seams, and testability. | External: [mattpocock/skills: codebase-design](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) |
| [`code-review`](skills/code-review/SKILL.md) | Reviews changes since a fixed point along the Standards and Spec axes with parallel sub-agents. | External: [mattpocock/skills: code-review](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) |
| [`writing-for-agents`](skills/writing-for-agents/SKILL.md) | How to write skills, `AGENTS.md`, and other documents for agents. | External: [mattpocock/skills: writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) |

`tdd` uses `codebase-design` for interface vocabulary and `code-review` for its review stage. Both skills are included in this repository.

## Hook

[`turn-cleanup.ts`](hooks/post/turn-cleanup.ts) is an omp hook that runs an end-of-turn cleanup when the main agent changes repository files. It takes a snapshot at agent start, compares it at session stop, and sends one continuation request when tracked or untracked files changed. The request asks the agent to apply `code-simplification`, run the `noise-reduction` process on changed code, and run relevant checks. The hook skips sub-agent turns and permits one cleanup pass per turn.

The hook needs `git` and `node` on `PATH`, and the `code-simplification` and `noise-reduction` skills available to omp. Both skills are in this repository.

### Install

Copy the hook into the omp agent hooks directory:

```bash
mkdir -p ~/.omp/agent/hooks/post
cp hooks/post/turn-cleanup.ts ~/.omp/agent/hooks/post/turn-cleanup.ts
```

## Installation

### Requirements

- Node.js 22.20 or newer for the `npx skills` command.
- An agent that supports Agent Skills, such as Claude Code, Codex, Cursor, or OpenCode.

Install all skills into the current project:

```bash
npx skills add alex-dbs/ai-coding-skills --skill '*'
```

Install one skill:

```bash
npx skills add alex-dbs/ai-coding-skills --skill clean-code
```

Add `-g` to install the skills for all projects. The CLI asks for your agent and installation scope when you run it.

You can also copy a skill folder into your agent's skills directory. For example:

```bash
cp -R skills/clean-code ~/.claude/skills/
```

## Usage

Ask your agent to use a skill by name, or describe a task that matches its description. For example:

```text
Use clean-code to review this diff.
Write this feature test-first with tdd.
Rewrite this README with simple-english.
```

## License

This repository is licensed under the MIT license. See the [`LICENSE`](LICENSE) file for more information. Skills copied from external repositories keep their upstream licenses.
