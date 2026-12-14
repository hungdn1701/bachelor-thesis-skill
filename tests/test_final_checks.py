"""Tests for the checks added in 0.5.0: the PDF's text layer, numbering, Word leftovers, draft marks,
the AI disclosure, the registered title and advisor, parts lost since the last run, and style lists.
Standard library only: python -m unittest discover -s tests"""

import importlib.util
import json
import os
import subprocess
import sys
import unittest
import zipfile
from unittest import mock

from test_check_thesis import PROFILE, SCRIPT, Workspace, checker, has, write

W_NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
HAS_PYMUPDF = importlib.util.find_spec("pymupdf") is not None


def paragraph(text, style=None, run_props=""):
    style_xml = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ""
    parts = text.split("\t")
    runs = "<w:tab/>".join(f'<w:t xml:space="preserve">{part}</w:t>' for part in parts)
    return f"<w:p>{style_xml}<w:r>{run_props}{runs}</w:r></w:p>"


def cell(text, merge=False):
    props = "<w:tcPr><w:vMerge/></w:tcPr>" if merge else ""
    return f"<w:tc>{props}{paragraph(text) if text else '<w:p/>'}</w:tc>"


def table(rows):
    return "<w:tbl>" + "".join("<w:tr>" + "".join(cell(*c) if isinstance(c, tuple) else cell(c) for c in row) + "</w:tr>" for row in rows) + "</w:tbl>"


def word(path, body, styles=""):
    document = f'<?xml version="1.0" encoding="UTF-8"?><w:document {W_NS}><w:body>{body}</w:body></w:document>'
    style_xml = f'<?xml version="1.0" encoding="UTF-8"?><w:styles {W_NS}>{styles}</w:styles>'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", document)
        archive.writestr("word/styles.xml", style_xml)


TOC_STYLE = '<w:style w:styleId="TOC1"><w:name w:val="toc 1"/></w:style><w:style w:styleId="TF"><w:name w:val="table of figures"/></w:style>'


def word_workspace(body, styles=TOC_STYLE, **kwargs):
    ws = Workspace(None, ext="docx", **kwargs)
    word(os.path.join(ws.root, ws.source), body, styles)
    return ws


def pdf_workspace(pages, **config):
    """A project whose only source is a PDF, read through a stand-in for the text layer."""
    ws = Workspace(None, config={"sources": [], "pdf": "dist/do-an.pdf", **config})
    write(ws.root, "dist/do-an.pdf", "%PDF-1.7\n")
    patcher = mock.patch.object(checker, "pdf_pages", return_value=(pages, "pdftotext"))
    patcher.start()
    return ws, patcher


class PdfText(unittest.TestCase):
    def test_pages_become_lines_located_by_page(self):
        doc = checker.pdf_document("dist/do-an.pdf", ["Trang bìa", "Chương 1\nĐộ trễ là [MISSING: số đo]."])
        located = [checker.where(doc, line) for line in doc.lines if "MISSING" in line.text]
        self.assertEqual(located, ["dist/do-an.pdf#page=2"])

    def test_pdftotext_output_is_split_at_form_feeds(self):
        with mock.patch.object(checker, "load_pymupdf", return_value=None), mock.patch.object(
            checker, "run_pdftotext", return_value="Một\n\fHai\n\fBa\n\f"
        ):
            pages, method = checker.pdf_pages("x.pdf")
        self.assertEqual(method, "pdftotext")
        self.assertEqual([page.strip() for page in pages], ["Một", "Hai", "Ba"])

    def test_without_any_reader_the_pdf_checks_are_skipped_and_said(self):
        ws = Workspace(None, config={"sources": [], "pdf": "dist/do-an.pdf"})
        self.addCleanup(ws.close)
        write(ws.root, "dist/do-an.pdf", "%PDF-1.7\n")
        with mock.patch.object(checker, "load_pymupdf", return_value=None), mock.patch.object(checker, "run_pdftotext", return_value=None):
            findings = ws.findings()
        self.assertTrue(has(findings, "pdftotext"))
        self.assertTrue(has(findings, "bỏ qua"))

    def test_a_pdf_alone_gets_the_text_checks(self):
        pages = [
            "ĐỒ ÁN TỐT NGHIỆP",
            "Chương 3. Thiết kế\nKiến trúc ở Hình 3.1 và Hình 3.4.\nHình 3.1. Kiến trúc\nHình 3.1. Luồng đặt phòng\n12",
            "Hình 3.3. Dữ liệu\nTheo Hình 3.3, [điền ngày] là ngày chạy.\n13",
        ]
        ws, patcher = pdf_workspace(pages)
        self.addCleanup(ws.close)
        self.addCleanup(patcher.stop)
        findings = ws.findings()
        self.assertTrue(any(f.severity == "high" and "Hình 3.4" in f.message for f in findings))
        self.assertTrue(any(f.severity == "high" and "Hình 3.1" in f.message and "trùng" in f.message for f in findings))
        self.assertTrue(has(findings, "Hình 3.2"))
        self.assertTrue(any("điền ngày" in f.message and f.where.endswith("#page=3") for f in findings))

    def test_a_figure_mentioned_across_a_line_break_counts(self):
        pages = ["Kết quả được trình bày ở Hình\n5.1 bên dưới.\nHình 5.1. Kết quả đo tải\n40"]
        ws, patcher = pdf_workspace(pages)
        self.addCleanup(ws.close)
        self.addCleanup(patcher.stop)
        self.assertFalse(has(ws.messages("structure"), "không dẫn tới"))

    def test_section_and_equation_numbers_are_not_measurements(self):
        pages = [
            "1.1. Lý do chọn đề tài\n2.1.3. Giao diện\nđược nêu ở Bảng\n1.1.\ncos(a, b) = a·b / (|a||b|)   (2.1)\n"
            "theo công thức (2.1) [3], xem mục 2.4 và 2.5.\n12"
        ]
        ws, patcher = pdf_workspace(pages)
        self.addCleanup(ws.close)
        self.addCleanup(patcher.stop)
        self.assertFalse(has(ws.messages("honesty"), "Số đo"))

    def test_a_wrapped_reference_line_that_starts_with_a_year_is_not_an_entry(self):
        pages = [
            "Theo [1] và [2].\n12",
            "TÀI LIỆU THAM KHẢO\n[1] P. Lewis et al., Retrieval-augmented generation,\n2020. arXiv:2005.11401.\n[2] B. Tran, Hệ thống tra cứu, 2024.\n40",
        ]
        ws, patcher = pdf_workspace(pages, scope="full")
        self.addCleanup(ws.close)
        self.addCleanup(patcher.stop)
        self.assertFalse(has(ws.messages("honesty"), "[2020]"))


class Numbering(unittest.TestCase):
    def check(self, text):
        ws = Workspace(text)
        self.addCleanup(ws.close)
        return ws.messages("structure")

    def test_a_number_used_twice_and_cited_is_high(self):
        findings = self.check("# 3. A\n\nXem Hình 3.1.\n\nHình 3.1. Kiến trúc\n\nHình 3.1. Luồng\n\nHình 3.2. Dữ liệu, xem Hình 3.2.\n")
        duplicate = [f for f in findings if "trùng" in f.message]
        self.assertEqual([f.severity for f in duplicate], ["high"])

    def test_a_number_used_twice_but_never_cited_is_medium(self):
        findings = self.check("# 3. A\n\nBảng 3.1. Một\n\nBảng 3.1. Hai\n")
        self.assertEqual([f.severity for f in findings if "trùng" in f.message], ["medium"])

    def test_a_skipped_number_is_medium(self):
        findings = self.check("# 3. A\n\nHình 3.1. A, Hình 3.2, Hình 3.4.\n\nHình 3.2. B\n\nHình 3.4. C\n")
        skipped = [f for f in findings if "nhảy số" in f.message]
        self.assertEqual(len(skipped), 1)
        self.assertEqual(skipped[0].severity, "medium")
        self.assertIn("3.3", skipped[0].message)

    def test_many_uncited_captions_become_five_lines_and_a_summary_in_number_order(self):
        captions = "".join(f"Bảng 2.{n}. Bảng số {n}\n\n" for n in range(1, 13))
        uncited = [f for f in self.check("# 2. A\n\n" + captions) if "không dẫn tới" in f.message]
        self.assertEqual(len(uncited), 6)
        self.assertIn("Bảng 2.1 ", uncited[0].message)
        self.assertIn("Bảng 2.2 ", uncited[1].message)
        self.assertIn("7 ", uncited[-1].message)
        self.assertIn("Bảng 2.12", uncited[-1].message)

    def test_ranges_and_lists_of_numbers_count_as_mentions(self):
        text = "# 3. A\n\nXem Hình 3.1–3.3 và Bảng 3.1, 3.2.\n\nHình 3.1. A\n\nHình 3.2. B\n\nHình 3.3. C\n\nBảng 3.1. D\n\nBảng 3.2. E\n"
        self.assertFalse(has(self.check(text), "không dẫn tới"))

    def test_a_continued_table_and_a_sentence_are_not_duplicates(self):
        text = "# 3. A\n\nBảng 3.1. Ca kiểm thử\n\nBảng 3.1 (tiếp theo)\n\nHình 3.1 cho thấy luồng chính.\n\nHình 3.1. Luồng chính\n"
        self.assertFalse(has(self.check(text), "trùng"))

    def test_word_lists_of_figures_are_not_captions(self):
        body = paragraph("Hình 1.1. Sơ đồ\t5", style="TF") + paragraph("Xem Hình 1.1.") + paragraph("Hình 1.1. Sơ đồ")
        ws = word_workspace(body)
        self.addCleanup(ws.close)
        self.assertFalse(has(ws.messages("structure"), "trùng"))


class WordLeftovers(unittest.TestCase):
    def test_field_errors_are_high(self):
        ws = Workspace("# A\n\nKết quả ở Error! Reference source not found. và Lỗi! Không tìm thấy nguồn tham chiếu.\n\nHình 1.1 Error! Bookmark not defined.\n")
        self.addCleanup(ws.close)
        errors = [f for f in ws.messages("structure") if "trường" in f.message]
        self.assertEqual(len(errors), 2)
        self.assertTrue(all(f.severity == "high" for f in errors))

    def test_tracked_changes_highlight_and_strike_in_word(self):
        body = (
            '<w:p><w:ins w:id="1" w:author="a"><w:r><w:t>câu mới</w:t></w:r></w:ins></w:p>'
            '<w:p><w:del w:id="2" w:author="a"><w:r><w:delText>câu cũ</w:delText></w:r></w:del></w:p>'
            '<w:p><w:r><w:rPr><w:highlight w:val="yellow"/></w:rPr><w:t>tô vàng</w:t></w:r></w:p>'
            '<w:p><w:r><w:rPr><w:strike/></w:rPr><w:t>gạch</w:t></w:r></w:p>'
        )
        ws = word_workspace(body)
        self.addCleanup(ws.close)
        findings = ws.messages("format")
        for needle in ("chưa chấp nhận", "tô màu", "gạch ngang"):
            self.assertTrue(has(findings, needle), needle)

    def test_a_clean_word_file_has_no_marks(self):
        body = paragraph("Nội dung.") + '<w:p><w:r><w:rPr><w:strike w:val="0"/><w:highlight w:val="none"/></w:rPr><w:t>x</w:t></w:r></w:p>'
        ws = word_workspace(body)
        self.addCleanup(ws.close)
        self.assertFalse(any(word in f.message for f in ws.messages("format") for word in ("chấp nhận", "tô màu", "gạch ngang")))


class ResultCells(unittest.TestCase):
    def test_empty_result_cells_in_word(self):
        rows = [["Mã", "Bước", "Kết quả"], ["TC1", "Đặt phòng", "Đạt"], ["TC2", "Hủy", ""], ["TC3", "Sửa", "…"], [("TC4",), ("", True), ""]]
        ws = word_workspace(paragraph("Bảng 5.1. Ca kiểm thử") + table(rows))
        self.addCleanup(ws.close)
        findings = [f for f in ws.findings() if "ô" in f.message and ("trống" in f.message or "…" in f.message)]
        self.assertTrue(has(findings, "2 ô trống"))
        self.assertTrue(has(findings, "…"))

    def test_empty_result_cells_in_markdown(self):
        text = "# 5. A\n\n| Ca | Result |\n|---|---|\n| 1 | pass |\n| 2 |  |\n| 3 | |\n"
        ws = Workspace(text)
        self.addCleanup(ws.close)
        self.assertTrue(has(ws.findings(), "2 ô trống"))

    def test_full_result_column_is_quiet(self):
        ws = Workspace("# 5. A\n\n| Ca | Kết quả |\n|---|---|\n| 1 | Đạt |\n| 2 | Không đạt |\n")
        self.addCleanup(ws.close)
        self.assertFalse(has(ws.findings(), "ô trống"))


class DraftMarks(unittest.TestCase):
    def marks(self, text):
        ws = Workspace(text)
        self.addCleanup(ws.close)
        return [f for f in ws.findings() if "nháp" in f.message or "chờ điền" in f.message]

    def test_bracketed_draft_marks_are_high(self):
        text = (
            "# A\n\nNgày chạy [điền ngày].\n\n[Thêm hình kiến trúc]\n\nMức đạt: [Đạt / Một phần / Chưa]\n\n"
            "[1] A. Tác giả, Trang web, 2026. [Online]. Available: https://example.org [Accessed: Dec. …, 2026].\n"
        )
        findings = self.marks(text)
        self.assertEqual(len(findings), 4)
        self.assertTrue(all(f.severity == "high" for f in findings))

    def test_citations_options_and_quoted_omissions_are_not_draft_marks(self):
        text = "# A\n\nTheo [1], [2–4] và [Online]. Câu trích “hệ thống […] chạy ổn định” giữ nguyên. Mảng a[i] và a[j].\n"
        self.assertEqual(self.marks(text), [])

    def test_a_blank_date_is_low(self):
        findings = self.marks("# Lời cam đoan\n\nHà Nội, ngày … tháng … năm 2026\n")
        self.assertEqual([f.severity for f in findings], ["low"])


class ToolRuns(unittest.TestCase):
    def test_results_a_tool_ran_and_nobody_reran_are_reported(self):
        ws = Workspace("# 5. Đánh giá\n\nPhép thử thông báo do trợ lý AI chạy, nhóm chưa chạy lại.\n")
        self.addCleanup(ws.close)
        self.assertTrue(any(f.gate == "honesty" and "chạy lại" in f.message for f in ws.findings()))


class Disclosure(unittest.TestCase):
    LOG = "| Ngày | Công cụ | Việc |\n|---|---|---|\n| 1/10 | ChatGPT | Sửa câu |\n| 2/10 | Codex | Viết test |\n"

    def check(self, text, value="required", scope="full", ext="md"):
        config = {} if value is None else {"ai_disclosure": value}
        ws = Workspace(text, scope=scope, ai_log=self.LOG, config=config, ext=ext)
        self.addCleanup(ws.close)
        return [f for f in ws.findings() if "khai báo" in f.message.lower()]

    def test_provider_and_version_in_the_log_are_not_tools(self):
        log = "| Ngày | Công cụ (nhà cung cấp, phiên bản) | Việc |\n|---|---|---|\n| 1/10 | Claude Code (Anthropic, Opus 5.5) | Viết test |\n"
        ws = Workspace("# Mở đầu\n\nA\n", ai_log=log)
        self.addCleanup(ws.close)
        self.assertEqual(checker.log_tools(ws.root, {"ai_log": "docs/ai-log.md"}), ["Claude Code"])

    def test_titles_of_the_section_are_recognized(self):
        for title in ("Khai báo sử dụng công cụ trí tuệ nhân tạo", "KHAI BÁO SỬ DỤNG AI", "Declaration of AI use",
                      "Declaration of generative AI use", "AI use statement"):
            self.assertEqual(checker.part_of(title), checker.DISCLOSURE_PART, title)

    def test_a_required_section_that_is_missing_is_high(self):
        findings = self.check("# Mở đầu\n\nA\n")
        self.assertEqual([f.severity for f in findings], ["high"])

    def test_a_section_without_a_tool_name_is_medium(self):
        findings = self.check("# Khai báo sử dụng công cụ trí tuệ nhân tạo\n\nNhóm có dùng AI để hỗ trợ.\n\n# Mở đầu\n\nA\n")
        self.assertTrue(any(f.severity == "medium" and "tên công cụ" in f.message for f in findings))

    def test_a_tool_in_the_log_missing_from_the_section_is_medium(self):
        findings = self.check("# Khai báo sử dụng AI\n\nNhóm dùng ChatGPT để sửa câu.\n\n# Mở đầu\n\nA\n")
        self.assertTrue(any(f.severity == "medium" and "Codex" in f.message for f in findings))

    def test_a_complete_section_is_quiet(self):
        text = "# Khai báo sử dụng AI\n\n| Công cụ | Việc |\n|---|---|\n| ChatGPT | Sửa câu |\n| Codex | Viết test |\n\n# Mở đầu\n\nA\n"
        self.assertEqual(self.check(text), [])

    def test_an_unset_option_is_low_for_the_full_thesis_only(self):
        self.assertEqual([f.severity for f in self.check("# Mở đầu\n\nA\n", value=None)], ["low"])
        self.assertEqual(self.check("# Mở đầu\n\nA\n", value=None, scope="partial"), [])

    def test_not_required_and_absent_is_quiet(self):
        self.assertEqual(self.check("# Mở đầu\n\nA\n", value="not_required"), [])

    def test_a_word_title_without_a_heading_style_is_found(self):
        ws = word_workspace(
            paragraph("KHAI BÁO SỬ DỤNG CÔNG CỤ TRÍ TUỆ NHÂN TẠO") + paragraph("Nhóm dùng ChatGPT và Codex.") + paragraph("MỞ ĐẦU") + paragraph("A"),
            scope="full", ai_log=self.LOG, config={"ai_disclosure": "required"},
        )
        self.addCleanup(ws.close)
        self.assertFalse(has(ws.findings(), "khai báo"))


class TitleAndAdvisor(unittest.TestCase):
    CONFIG = {
        "title_registered": "Xây dựng hệ thống đặt phòng học trực tuyến",
        "advisor": {"vi": "TS. Trần Văn Bình", "en": "Dr. Binh V. Tran"},
    }
    COVER = "ĐỀ TÀI:\n{title}\nGiảng viên hướng dẫn: {advisor}\nSinh viên: Nguyễn Thị Lan\n"

    def check(self, title, advisor):
        text = self.COVER.format(title=title, advisor=advisor) + "\n# Chương 1. Tổng quan\n\nA\n"
        ws = Workspace(text, scope="full", config=self.CONFIG)
        self.addCleanup(ws.close)
        return [f for f in ws.messages("format") if "đề tài" in f.message or "hướng dẫn" in f.message]

    def test_matching_cover_is_quiet(self):
        self.assertEqual(self.check("XÂY DỰNG HỆ THỐNG ĐẶT PHÒNG\nHỌC TRỰC TUYẾN", "TS. Trần Văn Bình"), [])

    def test_another_title_on_the_cover_is_high(self):
        findings = self.check("Nghiên cứu học tăng cường cho đặt phòng", "TS. Trần Văn Bình")
        self.assertEqual([f.severity for f in findings], ["high"])

    def test_a_title_after_a_blank_line_is_read(self):
        text = "ĐỀ TÀI:\n\nXây dựng hệ thống đặt phòng học thông minh\n\nGiảng viên hướng dẫn: TS. Trần Văn Bình\n\n# Chương 1. Tổng quan\n\nA\n"
        ws = Workspace(text, scope="full", config=self.CONFIG)
        self.addCleanup(ws.close)
        self.assertEqual([f.severity for f in ws.messages("format") if "đề tài" in f.message.lower()], ["high"])

    def test_another_advisor_is_high_and_a_missing_degree_is_medium(self):
        self.assertEqual([f.severity for f in self.check("Xây dựng hệ thống đặt phòng học trực tuyến", "ThS. Lê Văn Cường")], ["high"])
        self.assertEqual([f.severity for f in self.check("Xây dựng hệ thống đặt phòng học trực tuyến", "Trần Văn Bình")], ["medium"])


class LostParts(unittest.TestCase):
    def run_cli(self, root):
        env = dict(os.environ, PYTHONUTF8="1")
        command = [sys.executable, SCRIPT, "--root", root, "--config", ".thesis/config.json"]
        return subprocess.run(command, capture_output=True, text=True, encoding="utf-8", env=env)

    def test_a_part_present_in_the_last_run_and_gone_now_is_reported(self):
        ws = Workspace("# Tóm tắt\n\nA\n\n# Lời cam đoan\n\nB\n\n# Mở đầu\n\nC\n", scope="full")
        self.addCleanup(ws.close)
        self.assertEqual(self.run_cli(ws.root).returncode, 0)
        write(ws.root, ws.source, "# Lời cam đoan\n\nB\n\n# Mở đầu\n\nC\n")
        result = self.run_cli(ws.root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Tóm tắt", [line for line in result.stdout.splitlines() if "không thấy" in line][0])

    def test_a_partial_run_is_not_compared(self):
        ws = Workspace("# Tóm tắt\n\nA\n\n# Mở đầu\n\nC\n", scope="full")
        self.addCleanup(ws.close)
        self.run_cli(ws.root)
        with open(os.path.join(ws.root, ".thesis", "config.json"), encoding="utf-8") as handle:
            config = json.load(handle)
        write(ws.root, ".thesis/config.json", json.dumps({**config, "scope": "partial"}))
        write(ws.root, ws.source, "# Mở đầu\n\nC\n")
        self.assertNotIn("không thấy", self.run_cli(ws.root).stdout)

    def test_conclusion_titles_with_a_second_part_are_found(self):
        for title in ("KẾT LUẬN, KIẾN NGHỊ", "Kết luận, hạn chế và hướng phát triển", "Kết luận và đề xuất"):
            self.assertEqual(checker.part_of(title), "Kết luận / Conclusion", title)
        self.assertIsNone(checker.part_of("3.9. Kết luận chương"))

    def test_a_source_listed_in_the_config_and_gone_is_reported(self):
        ws = Workspace("# Mở đầu\n\nA\n", scope="full", config={"sources": ["thesis/draft.md", "thesis/tom-tat.md"]})
        self.addCleanup(ws.close)
        gone = [f for f in ws.findings() if "tom-tat.md" in f.message]
        self.assertEqual([f.severity for f in gone], ["medium"])

    def test_a_renamed_pdf_is_compared_with_the_last_one(self):
        ws = Workspace(None, scope="full")
        self.addCleanup(ws.close)
        block = (
            f"{checker.RECORD_START}\nNgày chạy: 2026-12-01\n"
            "Các phần tìm thấy / Parts found (full, dist/do-an-r0.pdf): Tóm tắt / Abstract; Mở đầu / Introduction\n"
            f"{checker.RECORD_END}\n"
        )
        write(ws.root, "docs/gate-record.md", block)
        config = {"scope": "full", "record": "docs/gate-record.md"}
        lost = checker.check_lost_parts(ws.root, config, ["Mở đầu / Introduction"], "dist/do-an-r1.pdf")
        self.assertEqual(len(lost), 1)
        self.assertIn("do-an-r0.pdf", lost[0].message)
        self.assertEqual(checker.check_lost_parts(ws.root, config, ["Mở đầu / Introduction"], "nguồn / sources"), [])


class TableOfContents(unittest.TestCase):
    PAGES = [
        "ĐỒ ÁN TỐT NGHIỆP",
        "MỤC LỤC\nMở đầu ........................ 1\nChương 1. Tổng quan ........ 2\nChương 2. Thiết kế ....... {page}\n1.1. Bối cảnh ......... 2\ni",
        "Mở đầu\nĐồ án xây dựng hệ thống.\n1",
        "Chương 1. Tổng quan\n1.1. Bối cảnh\nNội dung.\n2",
        "Nội dung tiếp.\n3",
        "Chương 2. Thiết kế\nNội dung.\n4",
    ]

    def findings(self, page):
        pages = [text.replace("{page}", str(page)) for text in self.PAGES]
        return checker.check_toc(checker.pdf_document("dist/do-an.pdf", pages))

    def test_a_stale_page_number_is_medium(self):
        findings = self.findings(3)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].severity, "medium")
        self.assertIn("Chương 2", findings[0].message)
        self.assertIn("4", findings[0].message)

    def test_an_up_to_date_table_of_contents_is_quiet(self):
        self.assertEqual(self.findings(4), [])


@unittest.skipUnless(HAS_PYMUPDF, "PyMuPDF is not installed")
class PdfMarks(unittest.TestCase):
    def test_highlight_strike_and_annotations_are_reported(self):
        import pymupdf

        document = pymupdf.open()
        page = document.new_page(width=595, height=842)
        for index in range(6):
            page.insert_text((80, 100 + index * 20), "Plain body text on this line.", fontsize=12)
        page.draw_rect(pymupdf.Rect(78, 128, 260, 144), color=None, fill=(1, 1, 0), overlay=False)
        page.draw_line((80, 176), (250, 176), color=(1, 0, 0), width=0.8)
        page.add_highlight_annot(pymupdf.Rect(80, 186, 250, 202))
        findings = checker.pdf_marks(document, "dist/do-an.pdf")
        document.close()
        for needle in ("tô màu", "gạch ngang", "annotation"):
            self.assertTrue(has(findings, needle), needle)

    def test_a_clean_page_is_quiet(self):
        import pymupdf

        document = pymupdf.open()
        page = document.new_page(width=595, height=842)
        for index in range(6):
            page.insert_text((80, 100 + index * 20), "Plain body text on this line.", fontsize=12)
        page.draw_line((80, 106), (250, 106), color=(0, 0, 0), width=0.5)  # an underline below the first line
        page.draw_rect(pymupdf.Rect(300, 300, 500, 500), color=(0, 0, 0), fill=(1, 1, 0))  # a box in a figure
        findings = checker.pdf_marks(document, "dist/do-an.pdf")
        document.close()
        self.assertEqual(findings, [])


class StyleLists(unittest.TestCase):
    def check(self, text, **kwargs):
        ws = Workspace(text, **kwargs)
        self.addCleanup(ws.close)
        return ws.messages("style")

    def test_an_agent_speaking_to_its_user_is_high(self):
        findings = self.check("# A\n\nTheo xác nhận của người dùng, máy chủ có 4 vCPU.\n")
        self.assertTrue(any(f.severity == "high" and "theo xác nhận của người dùng" in f.message for f in findings))

    def test_more_tool_and_hype_terms(self):
        findings = self.check("# A\n\nMã được viết bằng Codex và kiểm thử triệt để.\n")
        self.assertTrue(has(findings, "codex"))
        self.assertTrue(has(findings, "triệt để"))

    def test_a_reader_of_the_code_rather_than_its_author_is_medium(self):
        findings = self.check("# A\n\nQuan sát được trong mã, dịch vụ dùng bộ nhớ đệm.\n")
        self.assertTrue(any(f.severity == "medium" and "quan sát được trong mã" in f.message for f in findings))

    def test_a_repeated_not_this_but_that_is_low(self):
        sentence = "Đây là giới hạn của dữ liệu, không phải của mô hình. "
        findings = [f for f in self.check("# A\n\n" + sentence * 5 + "\n") if "không phải" in f.message]
        self.assertEqual([f.severity for f in findings], ["low"])

    def test_the_same_subheading_in_every_section_is_low(self):
        section = "## 4.{n}. Mục {n}\n\nA\n\n**Khó khăn gặp phải.** B\n\n"
        findings = self.check("# 4. Triển khai\n\n" + "".join(section.format(n=n) for n in range(1, 4)))
        self.assertTrue(any(f.severity == "low" and "Khó khăn gặp phải" in f.message for f in findings))

    def test_a_chapter_summary_in_each_chapter_is_fine(self):
        text = "".join(f"# {n}. Chương\n\n## {n}.1. A\n\nx\n\n## {n}.2. Kết luận chương\n\ny\n\n" for n in range(1, 4))
        self.assertFalse(has(self.check(text), "lặp ở"))


if __name__ == "__main__":
    unittest.main()
