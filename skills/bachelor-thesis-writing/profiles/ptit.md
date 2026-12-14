# School profile: PTIT (undergraduate engineering thesis)

**Status: community proposal, not a regulation of the Institute.** No institute-wide format rule for undergraduate theses was found when this profile was written. A rule from the student's faculty or advisor overrides anything here. State this basis in every report that uses this profile.

## Sources

| Tag | Source |
|---|---|
| VNU | University of Engineering and Technology, Vietnam National University, Hanoi: [thesis format rule, standard and high-quality programs](https://uet.vnu.edu.vn/wp-content/uploads/2017/07/Quy-%C4%91i%CC%A3nh-v%C3%AA%CC%80-tri%CC%80nh-ba%CC%80y-kho%CC%81a-lu%C3%A2%CC%A3n-t%C3%B4%CC%81t-nghi%C3%AA%CC%A3pCLC.pdf) |
| PTIT-VT1 | PTIT Faculty of Telecommunications 1: [thesis guide, 2025](https://tel.ptit.edu.vn/wp-content/uploads/sites/24/2025/10/Mau-huong-dan-quyen-DA-TN.-doc.pdf) |
| PRACTICE | Common practice in defended theses of the PTIT Faculty of Information Technology 1; no written rule |
| JOURNALS | How journals ask authors to declare AI use: [Elsevier](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) (a separate declaration naming the tool and its purpose), [IEEE](https://journals.ieeeauthorcenter.ieee.org/become-an-ieee-journal-author/publishing-ethics/guidelines-and-policies/submission-and-peer-review-policies/) (the system used and the sections it affected), [ICMJE](https://www.icmje.org/recommendations/browse/artificial-intelligence/ai-use-by-authors.html) (tools are not authors; humans are responsible) |
| PROPOSED | Choice made by this profile where the sources differ or are silent |

## Page and text

| Item | Value | Basis |
|---|---|---|
| Paper | A4, one-sided | VNU |
| Margins | Top 2.5 cm, bottom 3 cm, left 3 cm, right 2 cm | VNU (PTIT-VT1 uses 2.5 cm at the bottom) |
| Font | Times New Roman 13 | VNU, PTIT-VT1 |
| Line spacing | Multiple 1.3 | VNU (PTIT-VT1 allows 1.15–1.3) |
| Paragraphs | 6 pt between paragraphs, first line indented 1 cm | VNU |
| Page numbers | Bottom center; i, ii, iii before the Introduction; 1, 2, 3 from the Introduction | VNU, PTIT-VT1 |

## Order of parts

1. Cover, then inner title page (PTIT-VT1, PRACTICE)
2. Signed assignment sheet, if the faculty requires it (PTIT-VT1)
3. Advisor and reviewer evaluation pages (PRACTICE)
4. Abstract, about 360 words, at most 4 keywords (VNU)
5. Declaration, signed (VNU)
6. Declaration of AI use, when the advisor or faculty asks for one: `ai_disclosure` in `.thesis/config.json` (PROPOSED, after JOURNALS)
7. Acknowledgements (PRACTICE)
8. Work division, for a group thesis (PTIT-VT1, PRACTICE)
9. Table of contents, lists of figures and tables (PTIT-VT1, PRACTICE)
10. Symbols and abbreviations, in alphabetical order (VNU, PTIT-VT1)
11. Introduction, chapters, conclusion (VNU)
12. References, then appendices (PRACTICE; VNU places appendices first)

## Declaration of AI use

No published rule of the Institute asks for this part; some advisors do. When `ai_disclosure` is `required`, the part is titled `Khai báo sử dụng công cụ trí tuệ nhân tạo` and holds (PROPOSED, after JOURNALS):

- A table: tool, with provider and version or model; what it was used for; the part of the thesis; how the student checked the result.
- Which tests or measurements a tool ran, and which of them the student ran again.
- A statement that the tools are not authors and that the student, or the group, is responsible for the whole content.
- The work done without AI, if the student wants to say so.

## Numbering and captions

- Chapters and sections use Arabic numerals: `Chương 1`, `1.1`, `1.1.1` (VNU).
- Figures and tables are numbered within each chapter: `Hình 1.1`, `Bảng 1.1` (VNU).
- Table captions go above the table; figure captions go below the figure (VNU).
- Equations are numbered within each chapter, in parentheses at the right margin (PROPOSED).
- References use IEEE style, numbered by first citation, with `[n]` in the text (PROPOSED; VNU sorts alphabetically by language).

## Cover

Institute name and faculty in capitals, PTIT logo, `ĐỒ ÁN TỐT NGHIỆP ĐẠI HỌC`, `ĐỀ TÀI:` with the title in capitals, advisor, student, student ID, class, cohort, program, then place and year, inside a frame (PRACTICE). The title is the one registered for the thesis, word for word, on the cover, the title page and the English title page, and the advisor's name carries their degree, as in `TS. Nguyễn Văn A`; put both in `.thesis/config.json` as `title_registered` and `advisor` (PROPOSED). A changed title goes through the faculty's procedure, not through the thesis file. The logo is available on the [Institute's website](https://ptit.edu.vn/) and remains its property; it is not covered by this repository's licenses.

## Language

For a thesis written in Vietnamese in a high-quality program, add an English title page and an English abstract (VNU). For a thesis written in English, ask the faculty whether a Vietnamese title page and abstract are required.

## Length

Reference values only: VNU asks for at least 50–75 pages for a graduation project and 35–50 pages for a graduation thesis, excluding figures, tables, references and appendices. PTIT-VT1 asks group projects for at least 70 pages with 2 students and 90 pages with 3.
