# Research Skills

**English** · [简体中文](README.zh-CN.md) · [Installation](docs/installation.md) · [Releases](https://github.com/mercedes-cykt/Research-Skills/releases) · [MIT](LICENSE)

A personal collection of [Agent Skills](https://agentskills.io/specification) for research, maintained by [mercedes-cykt](https://github.com/mercedes-cykt). Each skill lives in its own directory. Install only the ones you need.

## Skill catalog

| Skill | What it does | Version |
| --- | --- | --- |
| [research-handoff](skills/research-handoff/SKILL.md) | Capture the last verified result, why a decision changed, and what to check next when you switch chats, devices, or AI tools. | [1.0.0](https://github.com/mercedes-cykt/Research-Skills/releases/tag/v1.0.0) |
| [literature-review](skills/literature-review/SKILL.md) | Check specific papers against figures, tables and supplements. Draft a structured note and identify what the evidence can support. | 0.1.0 preview |
| [literature-manager](skills/literature-manager/SKILL.md) | Search a Markdown library, file notes on request, reconcile topic and reading indexes, and synthesize evidence across papers. | 0.1.0 preview |

## Try the literature workflow

Copy either or both skill folders from `skills/` following the [folder installation instructions](docs/installation.md). The preview skills are separate from the v1.0.0 handoff release. They work without a database. The optional read-only index checker uses Python 3.10+ and the standard library.

> Read the paper and check whether its figures support the conclusion. Keep the draft in this chat.

> Now add it to my library. Link it under both relevant topics, then tell me whether it changes my existing synthesis.

The review supplies evidence. The manager checks the paper's identity, files a single note, and records the reading date. It updates an existing synthesis only when you ask. [See a worked example in Chinese](examples/literature-workflow.md).

## Try a handoff

Suppose a batch job exits successfully, but the result table contains only 118 of 120 expected records. A useful handoff keeps both facts, identifies the missing evidence, and gives the next session a concrete check to run before anyone repeats the job. [Read the worked example](examples/research-handoff.md).

1. **Choose a format.** Get the [skill ZIP](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.zip) for a compatible client, the [portable bundle](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff-v1.0.0-portable.zip) to take offline, or the [single Markdown file](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.md) for a text-only chat.
2. **In the original conversation**, ask the assistant to save a handoff while the source material is still visible.

   > Use research-handoff to prepare an English handoff for another device. Include the decisions we changed, the last verified result, and the first check to run. Give me a prompt for the new chat.

3. **In the next conversation**, provide the generated `HANDOFF.md` and paste the resume prompt. The receiving assistant can read the document without installing this skill.

The instructions are written in Chinese. The skill follows the language of your request. It can create a quick checkpoint, update an existing handoff, prepare a detailed transfer, or resume work. If file access is unavailable, it returns copyable Markdown.

## Working with research data

The skill uses the conversation and authorized materials available to the assistant. It cannot recover missing chat history or grant access to a remote system. Review unpublished results, identifying paths, and permissions before sharing a handoff. Keep project-specific handoffs outside this public repository.

## Maintaining the collection

Add one directory per skill under `skills/`. Keep its name consistent with the `name` in `SKILL.md` and use relative links for supporting files. Update both catalogs, add a synthetic example, and record changes in the [changelog](CHANGELOG.md). Release tags identify snapshots of the collection. The catalog tracks each skill's own version.

[MIT License](LICENSE) · Copyright © 2026 mercedes-cykt
