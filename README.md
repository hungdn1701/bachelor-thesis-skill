# Bachelor Thesis Skills

[![CI](https://github.com/hungdn1701/bachelor-thesis-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/hungdn1701/bachelor-thesis-skill/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-555)](https://agentskills.io)
[![skills.sh](https://skills.sh/b/hungdn1701/bachelor-thesis-skill)](https://skills.sh/hungdn1701/bachelor-thesis-skill)

[Tiếng Việt](README.vi.md)

Three agent skills that take a bachelor thesis in engineering from an idea to submission. The student stays the author: the skills draft from real evidence, keep the use of AI on record, and review like a strict advisor. They work with Word, LaTeX, Typst and Markdown, and assume no particular school.

## Install

From your thesis folder, with Node.js 22.20 or later, the [skills CLI](https://github.com/vercel-labs/skills) installs the skills into the agents it finds, such as Claude Code, Codex, GitHub Copilot, Gemini CLI or Cursor:

```bash
npx skills add hungdn1701/bachelor-thesis-skill
```

Add `--skill <name>` for one skill or `-g` for every project, and update with `npx skills update`.

In Claude Code, install the plugin instead to get the commands too. From a terminal:

```bash
claude plugin install bachelor-thesis --marketplace hungdn1701/bachelor-thesis-skill
```

or inside Claude Code, `/plugin marketplace add hungdn1701/bachelor-thesis-skill`, then `/plugin install bachelor-thesis@bachelor-thesis-skill`. To update the plugin, refresh the marketplace, then the plugin, and restart Claude Code:

```bash
claude plugin marketplace update bachelor-thesis-skill
claude plugin update bachelor-thesis@bachelor-thesis-skill
```

You can also copy the folders in `skills/` into your agent's skills directory; each works on its own. The review script needs Python 3.9 or later. Without Python, the review reads the text only. To read a PDF, the script uses PyMuPDF if it is installed (`pip install pymupdf`), otherwise `pdftotext` from Poppler; with neither, it says it skipped the PDF.

## Use

Say what you need, or run a command. In Claude Code the commands are `/bachelor-thesis:idea` and so on; other agents have none.

| Step | Command | For example | What happens |
|---|---|---|---|
| Idea | `/idea` | "Refine my thesis idea about ..." | Sharpens your idea into a proposal. It never picks a topic for you |
| Plan | `/plan` | "Plan my thesis from this code and data." | Links each objective to an artifact, its evidence and a section, budgets the pages, and lists the gaps |
| Write | `/write` | "Write section 5.1 from `data/`." | Drafts from real evidence and logs the use of AI. `/write auto` writes a chapter and `/write all` the whole thesis, each after one clear yes |
| Review | `/review` | "Review the whole thesis." | Reads through five gates: honesty, logic, structure, format, style. It warns, never edits, and gives no verdict |
| Defense | `/defense` | "Rehearse my defense on chapter 5." | A mock committee tests your claims against your evidence |
| Final | `/final` | "What is still open before I submit?" | Lists every open item: changes no review has read, results a tool ran that you have not rerun, parts lost while revising, and what to clean before exporting the PDF |

Start at `/idea` with an idea or only an interest, and at `/plan` when the topic is assigned or the work is done.

## What stays with you

- **The topic, the results and the conclusions.** The skills invent no numbers, results, citations or approvals. A value they cannot source becomes `[MISSING: ...]`.
- **Your signature.** Before a version is merged, sent to your advisor or finalized, you read the changes and add a row to `docs/sign-off.md` yourself. The skills never sign, merge or tag for you.
- **The judgement.** Review in a new session, and review the whole thesis before sending it. The skills give warnings; whether the thesis is ready, or follows a school rule, is for your advisor and committee to say.
- **An honest record of AI use.** The skills log their work in `docs/ai-log.md` and do not help evade AI detectors. When your school or advisor asks for a declaration of AI use in the thesis, as journals do, they draft it from that log for you to complete.

## Files in your project

| File | Holds |
|---|---|
| `docs/proposal.md`, `docs/plan.md`, `docs/decisions.md` | The idea, the chain from objectives to sections, the page budget, and the reason behind each choice |
| `.thesis/` | School, thesis type, language, page limits, format basis, the registered title, the advisor, and whether a declaration of AI use is required |
| `evidence/claims.csv` | Each number in the thesis and its source |
| `docs/terms.md` | One name for each concept, shared by everyone who writes |
| `docs/figures.md` | One set of conventions for every figure: tools, text size, colors and their meaning, notation |
| `docs/ai-log.md` | Where AI contributed, with a column only you fill in |
| `docs/gate-record.md` | Each review: its commit, scope, warnings, and your decisions |
| `docs/defense-notes.md` | Rehearsal questions |
| `docs/sign-off.md` | What you have read and confirmed, one new row each time |

## Thesis types, schools and agents

A **build** thesis presents a working system; a **research** thesis answers a question. Group theses work too: each member signs their own part.

There is no default school. The skills ask for yours, then use its profile ([PTIT](skills/bachelor-thesis-writing/profiles/ptit.md) or [generic](skills/bachelor-thesis-writing/profiles/generic.md) for now), build one from your rule or template, or fall back on cautious defaults and say so. A rule from your school or advisor always wins.

The skills use the open [Agent Skills](https://agentskills.io) format and need an agent that can read and write files in your project and run commands. Claude Code has been used on a real group thesis. GitHub Copilot CLI followed the rules on fictional projects in v0.1; Antigravity CLI followed them only in part. Other agents are untried ([results](evals/RESULTS.md)).

## Feedback

Send feedback through the [issues](https://github.com/hungdn1701/bachelor-thesis-skill/issues) of this repository, where the author reads and answers every report. Use the issues rather than email or chat, so that others can find a problem and follow its fix.

- **Ask your agent** to "report a problem with the thesis skills", or run `/feedback`. It drafts the report without your thesis, asks for a few sentences in your own words, and gives you a link to submit from your own GitHub account.
- **Or open a form:** [a skill did something wrong](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=skill-behavior.yml), [an idea or a missing step](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=idea.yml), or [a school's format rules](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=school-profile.yml).

The tracker is public: leave out your thesis text, names, data and topic, and use made-up examples instead.

## About

This is a personal contribution by Hung N. Dang (Lecturer & Researcher · PTIT), made first for the students I supervise, and I am responsible for its conventions. It is not a regulation of PTIT or of any other institution; use it if it helps. The lifecycle is adapted from [agent-skills](https://github.com/addyosmani/agent-skills). To contribute a school profile or a fix, see [CONTRIBUTING.md](CONTRIBUTING.md).

Skill text and documentation are under [CC BY 4.0](LICENSE), and scripts and tests under [MIT](skills/bachelor-thesis-review/scripts/LICENSE). Neither license applies to your thesis, which need not credit this repository. To cite this repository, use [`CITATION.cff`](CITATION.cff).
