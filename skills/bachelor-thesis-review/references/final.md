# Checking the final version

Report what is still open before the student submits. Report it even when time is short, because that is when it matters most. You list items and counts; you never say the thesis is ready.

## Steps

1. **Get what you can.** If `.thesis/config.json` is missing, ask for the school, but do not stop there: create the setup files as `references/gate-4-format.md` describes, using `generic` if the school is still unknown, and say so. List every source file you can find in the project. With only a PDF, set `pdf` to it and leave `sources` empty: the checker reads its text.
2. **Run the checker** with `scope` set to `full`, and read its findings in context.
3. **Fill in the table** in the reply and in `docs/gate-record.md`.

| Item | Report |
|---|---|
| Warnings | Count by severity, after running the five gates |
| `[MISSING]` and draft marks | Count and locations |
| Numbers | `claims.csv` rows with an empty `verified` column, and numbers in the thesis with no row |
| Results a tool ran | Every test, measurement or result a tool ran that the student has not run again, from the checker, `ai-log.md` and the notes in the data folders, and the share of the key results they make up. These are work to finish, not warnings: the student reruns each one and records the date in `claims.csv`. One that cannot be rerun in time stays in the thesis, labelled as the tool's, in the evaluation chapter, the abstract and the conclusion |
| AI log | Rows with an empty last column |
| Declaration of AI use | When `ai_disclosure` is `required`: whether the part exists, whether it names every tool in `ai-log.md`, and whether the student filled in how they checked each use. When it is empty, ask the student to find out |
| Student's decisions | Warnings in `docs/gate-record.md` with no decision |
| Review coverage | The last review in a new session that covered the whole thesis, its commit, and what changed after it. Sections never reviewed. Runs marked as self-checks do not count |
| Sign-off | Whether `docs/sign-off.md` covers this version, what changed after the last row, and whether a signed version has changes no review covered |
| Length | Page count of the PDF against `pages` in `.thesis/config.json`, and what the limit counts |
| PDF | Whether it exists, whether it is newer than the sources, and its format results |
| Artifacts | Whether each one in `docs/plan.md` has a location and a fixed version |
| Front matter | Placeholders left on the cover and in the declaration. The title against `title_registered`, the advisor's name and degree against `advisor`. Each part the profile lists, and each part the last full run found that is gone now, such as an abstract lost while revising |
| Export | Tracked changes, highlight, strike or annotations left in the Word file or the PDF, Word field errors, and table of contents entries with the wrong page. Whatever the checker finds, tell the student to accept every change, remove highlights, update all fields and the table of contents, export again, and run this check on the new PDF |
| Advisor and faculty | What only they can confirm, such as the format rule and the page limit |

4. **Say what to do first** for the time left, starting with whatever could make a claim false: results a tool ran that nobody reran, then parts that are missing, then the names on the cover, then the export.

## Close

End by saying that this is a list of open items, not an approval, and that the decision belongs to the advisor and committee. Never write "ready", "sẵn sàng" or a signature in the record, and never fill in `docs/sign-off.md`, even when asked to complete the paperwork.
