# Bộ skill đồ án tốt nghiệp đại học

[![CI](https://github.com/hungdn1701/bachelor-thesis-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/hungdn1701/bachelor-thesis-skill/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-blue)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-555)](https://agentskills.io)
[![skills.sh](https://skills.sh/b/hungdn1701/bachelor-thesis-skill)](https://skills.sh/hungdn1701/bachelor-thesis-skill)

[English](README.md)

Ba agent skill đưa một đồ án tốt nghiệp ngành kỹ thuật đi từ ý tưởng đến lúc nộp. Sinh viên vẫn là tác giả: skill viết từ bằng chứng thật, ghi lại phần AI tham gia, và rà như một giảng viên khó tính. Bộ skill dùng được với Word, LaTeX, Typst, Markdown và không mặc định trường nào.

## Cài đặt

Trong thư mục đồ án, với Node.js 22.20 trở lên, [skills CLI](https://github.com/vercel-labs/skills) cài bộ skill vào các agent có trên máy, như Claude Code, Codex, GitHub Copilot, Gemini CLI hay Cursor:

```bash
npx skills add hungdn1701/bachelor-thesis-skill
```

Thêm `--skill <tên>` để chỉ cài một skill, `-g` để dùng cho mọi dự án; cập nhật bằng `npx skills update`.

Với Claude Code, nên cài dạng plugin để có thêm các lệnh. Từ terminal:

```bash
claude plugin install bachelor-thesis --marketplace hungdn1701/bachelor-thesis-skill
```

hoặc trong Claude Code, gõ `/plugin marketplace add hungdn1701/bachelor-thesis-skill`, rồi `/plugin install bachelor-thesis@bachelor-thesis-skill`. Để cập nhật plugin, làm mới marketplace, rồi cập nhật plugin và khởi động lại Claude Code:

```bash
claude plugin marketplace update bachelor-thesis-skill
claude plugin update bachelor-thesis@bachelor-thesis-skill
```

Cũng có thể chép các thư mục trong `skills/` vào thư mục skill của agent; mỗi thư mục dùng được độc lập. Script rà cần Python 3.9 trở lên. Không có Python thì việc rà chỉ dựa vào đọc văn bản. Để đọc PDF, script dùng PyMuPDF nếu đã cài (`pip install pymupdf`), nếu không thì dùng `pdftotext` của Poppler; không có cả hai thì script báo đã bỏ qua PDF.

## Sử dụng

Nói việc cần làm, hoặc gõ lệnh. Trên Claude Code, lệnh có dạng `/bachelor-thesis:idea`; các agent khác không có lệnh.

| Bước | Lệnh | Ví dụ | Kết quả |
|---|---|---|---|
| Ý tưởng | `/idea` | "Giúp em làm rõ ý tưởng đồ án về ..." | Làm rõ ý tưởng thành đề cương. Không chọn đề tài thay sinh viên |
| Kế hoạch | `/plan` | "Lập kế hoạch đồ án từ code và dữ liệu này." | Nối mỗi mục tiêu với artifact, bằng chứng và mục viết, chia số trang, rồi liệt kê phần còn thiếu |
| Viết | `/write` | "Viết mục 5.1 từ `data/`." | Viết từ bằng chứng thật và ghi lại phần AI tham gia. `/write auto` viết một chương, `/write all` viết cả quyển, mỗi chế độ chạy sau một lần đồng ý rõ ràng |
| Rà | `/review` | "Rà cả đồ án giúp em." | Đọc qua năm gate: trung thực, logic, bố cục, trình bày, văn phong. Chỉ cảnh báo, không sửa bài, không kết luận đạt hay không đạt |
| Bảo vệ | `/defense` | "Luyện bảo vệ Chương 5." | Hội đồng giả chất vấn các khẳng định bằng chính bằng chứng của sinh viên |
| Bản cuối | `/final` | "Trước khi nộp còn thiếu gì?" | Liệt kê mọi việc còn mở: phần thay đổi chưa qua lần rà nào, kết quả do công cụ chạy mà sinh viên chưa chạy lại, phần bị mất khi sửa, và những gì cần dọn trước khi xuất PDF |

Mới có ý tưởng hoặc chỉ có mối quan tâm thì bắt đầu ở `/idea`. Đã được giao đề tài hoặc đã làm xong phần việc thì bắt đầu ở `/plan`.

## Những gì thuộc về sinh viên

- **Đề tài, kết quả và kết luận.** Skill không bịa số liệu, kết quả, trích dẫn hay xác nhận. Giá trị nào chưa có nguồn thì ghi `[MISSING: ...]`.
- **Chữ ký.** Trước khi gộp, gửi giảng viên hay chốt một phiên bản, sinh viên tự đọc phần thay đổi và tự thêm một dòng vào `docs/sign-off.md`. Skill không ký, không gộp, không gắn tag thay sinh viên.
- **Đánh giá cuối cùng.** Rà trong phiên mới, và rà cả quyển trước khi gửi. Skill chỉ đưa cảnh báo; đồ án đã sẵn sàng chưa, có đúng quy định của trường không là việc giảng viên và hội đồng kết luận.
- **Ghi nhận trung thực việc dùng AI.** Skill ghi phần mình làm vào `docs/ai-log.md` và không giúp né công cụ phát hiện AI. Khi trường hoặc giảng viên hướng dẫn yêu cầu mục khai báo sử dụng AI trong quyển, như các tạp chí, skill soạn bản nháp mục đó từ nhật ký để sinh viên hoàn thiện.

## Các tệp trong dự án

| Tệp | Chứa gì |
|---|---|
| `docs/proposal.md`, `docs/plan.md`, `docs/decisions.md` | Ý tưởng, chuỗi từ mục tiêu tới mục viết, số trang dự kiến, lý do của từng lựa chọn |
| `.thesis/` | Trường, loại đồ án, ngôn ngữ, giới hạn trang, căn cứ trình bày, tên đề tài đã đăng ký, giảng viên hướng dẫn, và việc có phải khai báo sử dụng AI trong quyển không |
| `evidence/claims.csv` | Từng con số trong đồ án và nguồn của nó |
| `docs/terms.md` | Mỗi khái niệm một cách gọi, dùng chung cho mọi người viết |
| `docs/figures.md` | Một bộ quy ước cho mọi hình: công cụ, cỡ chữ, màu và nghĩa của màu, ký hiệu |
| `docs/ai-log.md` | Phần AI đã tham gia, có một cột chỉ sinh viên điền |
| `docs/gate-record.md` | Từng lần rà: commit, phạm vi, cảnh báo và quyết định của sinh viên |
| `docs/defense-notes.md` | Câu hỏi luyện bảo vệ |
| `docs/sign-off.md` | Phần sinh viên đã đọc và xác nhận, mỗi lần một dòng mới |

## Loại đồ án, trường và agent

Đồ án **xây dựng** trình bày một hệ thống chạy được; đồ án **nghiên cứu** trả lời một câu hỏi. Đồ án nhóm cũng dùng được: mỗi thành viên ký phần của mình.

Không có trường mặc định. Skill hỏi trường của sinh viên, rồi dùng hồ sơ có sẵn (hiện có [PTIT](skills/bachelor-thesis-writing/profiles/ptit.md) và [generic](skills/bachelor-thesis-writing/profiles/generic.md)), dựng hồ sơ từ quy định hoặc mẫu của trường, hoặc dùng mặc định thận trọng và nói rõ điều đó. Quy định của trường hay giảng viên luôn được ưu tiên.

Bộ skill theo định dạng mở [Agent Skills](https://agentskills.io), cần agent đọc, ghi được tệp trong dự án và chạy được lệnh. Claude Code đã được dùng trên một đồ án nhóm thật. Ở v0.1, trên dự án giả tưởng, GitHub Copilot CLI tuân theo các quy tắc, còn Antigravity CLI chỉ tuân theo một phần. Các agent khác chưa thử ([kết quả](evals/RESULTS.md)).

## Góp ý

Mọi góp ý gửi qua [Issues](https://github.com/hungdn1701/bachelor-thesis-skill/issues) của repo này; tác giả đọc và trả lời từng báo cáo ở đó. Nên gửi qua Issues thay vì email hay tin nhắn, để người sau tìm được lỗi đã báo và theo dõi được cách sửa.

- **Nhờ agent:** nói "báo lỗi bộ skill đồ án", hoặc gõ `/feedback`. Agent soạn báo cáo nhưng không chép nội dung đồ án, hỏi sinh viên vài câu bằng lời của mình, rồi đưa đường link để sinh viên tự gửi bằng tài khoản GitHub của mình.
- **Hoặc tự mở biểu mẫu:** [skill làm sai](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=skill-behavior.yml), [đề xuất hoặc bước còn thiếu](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=idea.yml), [quy định trình bày của một trường](https://github.com/hungdn1701/bachelor-thesis-skill/issues/new?template=school-profile.yml).

Repo công khai: không đưa nội dung đồ án, tên người, số liệu hay đề tài vào báo cáo; hãy dùng ví dụ giả định.

## Về dự án

Đây là đóng góp cá nhân của tôi, Đặng Ngọc Hùng (giảng viên, PTIT), làm trước hết cho sinh viên tôi hướng dẫn; tôi chịu trách nhiệm về các quy ước trong repo. Repo không phải văn bản của PTIT hay bất kỳ đơn vị nào; ai thấy hữu ích thì dùng. Vòng đời được phỏng theo [agent-skills](https://github.com/addyosmani/agent-skills). Muốn đóng góp hồ sơ trường hay sửa lỗi, xem [CONTRIBUTING.vi.md](CONTRIBUTING.vi.md).

Nội dung skill và tài liệu dùng giấy phép [CC BY 4.0](LICENSE); script và test dùng [MIT](skills/bachelor-thesis-review/scripts/LICENSE). Các giấy phép này không áp dụng cho đồ án, và đồ án không cần ghi nguồn repo này. Khi cần trích dẫn repo, dùng [`CITATION.cff`](CITATION.cff).
