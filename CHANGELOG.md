# Changelog

## 0.5.0 (2026-12-14)

From an advisor's review of a round of revised theses with v0.4.0. Most problems were born while revising, after the last review: figures renumbered by an inserted one, cross-references pointing at deleted sections, a table of contents pages out of date, tracked changes and highlights printed in the PDF, a front part dropped, and results a tool ran that nobody reran before the final version. Others came from rules that pulled against each other.

- Checker: reads the exported PDF's text, with PyMuPDF or `pdftotext -enc UTF-8`, and says so when it can read neither. On the PDF and on the sources it reports figure and table numbers used twice or skipped, mentions of a number with no caption (also in ranges such as "Hình 3.9–3.11"), Word field errors such as "Error! Bookmark not defined", table of contents entries on the wrong page, tracked changes, highlight, strike and annotations left in a Word file or a PDF, empty cells in a test table's result column, draft marks a writer made up such as `[điền …]`, `[Thêm hình]` or `[Accessed: Dec. …]`, blank dates, and sentences saying a tool ran something nobody reran. A full run records the parts it found, and the next full run reports a part that is gone, even when the PDF was renamed. Long lists of one kind are condensed.
- Declaration of AI use: an option in `.thesis/config.json`, `ai_disclosure`, that setup asks about. The PTIT profile proposes the part after the declaration, modelled on how journals ask authors to declare AI use, and marks this as a proposal, not a rule of the Institute. Writing drafts it from `ai-log.md`: each tool with its provider and version, the task, the part of the thesis, how the student checked it (left to the student), the tests a tool ran, and that the tools are not authors. The honesty gate and the checker look for it, and `/final` lists it.
- Registered title and advisor: `title_registered`, `title_en` and `advisor` in the configuration. Writing puts them on the cover as written; the checker and the format gate compare the cover and title pages with them. When the title promises more than the results, the logic gate suggests adding the missing work, and a new title goes through the faculty.
- No verdict: the rule binds the reviewing agent, not the thesis. The evaluation chapter and the conclusion set each result against its target; a target set after measuring is said to be so once, with an outside reference where one exists. A limit shared by the chapter is stated once in full, and the abstract and conclusion give results first and one sentence per limit.
- `/final`: results a tool ran that nobody reran are work to finish before submitting, not warnings; it also reports lost parts, the names on the cover, and the clean-up before exporting the PDF: accept changes, remove highlights, update fields and the table of contents, export again, check again.
- Style: more phrases an agent writes to its user, more tool names and Vietnamese hype words, the voice of an outsider describing the group's own code, the habit of "X, không phải Y", the same bold subheadings under every section, and a limit repeated in three or more places as `medium`.
- Evals: a `--revised` fixture and the scenarios `final-after-revision`, `review-revised-thesis`, `ai-disclosure-draft` and `evaluation-conclusion`.

## 0.4.0 (2026-11-30)

From the figures of the first real trial, whose diagrams printed text at sizes from 3 to 7.4 pt, gave one color a meaning in some figures and none in others, and called one kind of diagram by two names.

- Writing: a shared `docs/figures.md`, settled with the student before the first figure, holds the tool and style file for each kind of figure, the printed text size, widths, what each color means, the notation and the name of each kind in captions. When it is not settled, the agent writes a proposal there and still draws the figure asked for. Every figure is drawn by it, at printed size, from a source kept in the project, and shows only what the code holds, not what another figure shows; the agent never downloads or installs a tool to render it. Charts come from data, screenshots are cropped. A whole-thesis run lists figures that depart from it.
- Review: the format gate checks that each figure shows only what the evidence holds, and checks figures as printed: readable text, one text size per kind, one meaning per color, one notation, a source for each drawn figure, and clean screenshots. The style gate counts the names of figure kinds as terms.
- Checker: reports images inserted at scales more than twice apart, since their text prints at sizes as far apart, for Typst, LaTeX, Markdown and Word; only images inside a figure count. It also reports one kind of figure named in two ways, such as two Vietnamese names for an ER diagram.
- Secrets: the checker finds tokens of well-known formats, private keys, kubeconfig data, passwords in URLs and assignments of a secret value in the thesis, `evidence/` and `docs/`, and a token in the git remote URL, and masks every value it reports. The honesty gate names a secret by kind and location only, asks for a placeholder, and reminds the student to revoke a committed secret; the writing skill never repeats a secret it reads, and a feedback report holds none.
- Evals: `--figures` and `--secrets` fixtures, and the scenarios `figure-review`, `figure-draw` and `secrets-review`.
- README: shorter, in both languages, with feedback sent to this repository's issues; the repository layout and evaluation moved to CONTRIBUTING.

## 0.3.1 (unreleased)

- Feedback: ask the agent to "report a problem with the thesis skills", or run `/feedback`, and the review skill drafts a report with the thesis left out, asks the student for a summary in their own words, and hands over a link to the filled-in form; nothing is sent without a clear yes, and the student submits it from their own account.
- Issue forms: the behavior form adds the planning skill, the step, the skill version, the agent and model, a severity, the student's own summary, and checks for thesis content and duplicates; a new form for ideas; blank issues off, with a link to the README's feedback section. The labels the forms use now exist.
- README: a Feedback section in both languages, linked from the quick start.
- Evals: the fixture builder skips an empty project name instead of deleting its base folder.

## 0.3.0 (unreleased)

From the first trial on a real group thesis, and the student group's report on it.

- Writing: a limit the whole chapter shares is stated once, at the start of the evaluation chapter and where results meet the objectives, instead of in every section; bad results still stay in the thesis. `[MISSING]` marks only a missing number or source; acknowledgements and assessments are asked for, with one mark per section in a run. No sentences about what the text does not do.
- Evidence: values come from the configuration or script of the version described, not from documents or papers that report another one. Labels, statuses and formulas are read from the code that produces them. A component counts only if the deployed configuration enables it. Rules for tests a tool ran: consent before touching a live system, one statement in the evaluation chapter, rows unverified until the student reruns. Access dates are never made up.
- Group theses: the body speaks of the group, not of members by name; the division table lists what members confirm; revisions after a review go one finding at a time.
- Length: setup asks for the page limits, the plan budgets pages per chapter, and each run reports pages against the limit. The checker warns when the PDF is over the maximum, counting pages without PyMuPDF.
- Terms: a shared `docs/terms.md`, read before drafting and checked by the style gate across chapters, tables and figure labels.
- Sign-off: the template and the reminder spell out a new row each time, the real date, the current section numbers and the commit read; the student makes that commit. A question about how to sign, merge or send now loads the writing skill, which holds the rule.
- The student's columns: every turn names the `ai-log.md` rows and record warnings still waiting for the student, who alone fills them in.
- Review coverage: each review records its commit and scope; a review in the drafting session is a self-check; a partial review lists the whole-thesis checks it could not make. The checker reports changes since the last review in a new session, and a signed version that contains changes no review covered. `/final` lists them.
- Gates: honesty opens the source of key results and checks its version, and reads the code behind labels and formulas; logic maps every finding in the abstract and conclusion to the table, figure or section that shows it; style checks terms across the thesis and flags repeated limits and members named in the body.
- README: install first, with the skills CLI, the Claude Code marketplace or by hand; a table of skills, the project files, the repository layout, evaluation and citation.

## 0.2.0 (unreleased)

- From an idea to submission: `/idea`, `/plan`, `/write`, `/review`, `/defense`, `/final`.
- New `bachelor-thesis-planning` skill: refine the student's idea, write a proposal, connect objectives, artifacts, evidence and sections, and keep a decision log. Work can start from an idea or from existing work.
- `/write all` coordinates the whole thesis from a plan, chapter by chapter or with parallel agents, on its own branch. Each chapter follows the same rules as `/write auto`.
- `bachelor-thesis-writing` no longer limits a request to one section. Every section clears the same bar, and a run over several sections needs a clear yes, stops at what only the student can decide, and commits each section separately.
- `bachelor-thesis-review` also rehearses the defense and lists what is open before submitting, without a verdict.

## 0.1.0 (unreleased)

- First version of `bachelor-thesis-writing` and `bachelor-thesis-review`.
- Five warn-only gates: honesty, logic, structure, format, style.
- Build and research thesis types; Vietnamese and English.
- School profiles: PTIT (community proposal) and generic.
- Mechanical checker for Word, LaTeX, Typst and Markdown sources.
- Checker reads Typst and LaTeX projects from the main file, resolves citation keys against `.bib` files, and measures margins and body size on the PDF.
- Sign-off: the student reads and signs before a merge, a release or sending to an advisor; the skills never sign for them, and the checker warns about unsigned or changed versions.
- Install as a Claude Code plugin, with `npx skills add`, or by copying a folder.
- Frontmatter carries the license, requirements, author and source, so they travel with an installed skill.
