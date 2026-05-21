"""
Pure-Python PDF generator for the CA Final Nov 2026 — AIR 1 Study Plan.

Uses only the standard library. Produces a multi-page PDF using the
14 built-in PDF fonts (Helvetica family), so no font embedding is required.
"""

import zlib
from dataclasses import dataclass, field
from typing import List, Tuple

# ---- Page geometry (A4) ----
PAGE_W = 595.28
PAGE_H = 841.89
MARGIN_L = 56
MARGIN_R = 56
MARGIN_T = 56
MARGIN_B = 56
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

# ---- Font metrics (approx average widths in 1/1000 em for Helvetica) ----
# Good-enough estimates for text wrapping. Helvetica is roughly 0.5 em wide.
AVG_WIDTH = {
    "Helvetica": 0.50,
    "Helvetica-Bold": 0.53,
    "Helvetica-Oblique": 0.50,
}


def text_width(s: str, font: str, size: float) -> float:
    # Crude width estimate; fine for layout/wrapping.
    return len(s) * AVG_WIDTH.get(font, 0.52) * size


def wrap_text(text: str, font: str, size: float, max_w: float) -> List[str]:
    words = text.split(" ")
    lines: List[str] = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if text_width(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            # Hard-break very long words
            while text_width(w, font, size) > max_w and len(w) > 1:
                # find largest prefix that fits
                lo, hi = 1, len(w)
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if text_width(w[:mid], font, size) <= max_w:
                        lo = mid
                    else:
                        hi = mid - 1
                lines.append(w[:lo])
                w = w[lo:]
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---- Content blocks ----
@dataclass
class Block:
    kind: str        # "h1" | "h2" | "h3" | "p" | "bullet" | "spacer" | "rule" | "pagebreak" | "table"
    text: str = ""
    rows: List[List[str]] = field(default_factory=list)
    col_widths: List[float] = field(default_factory=list)
    header: bool = True


STYLE = {
    "h1": ("Helvetica-Bold", 22, 28, 14, 6),   # font, size, leading, space_before, space_after
    "h2": ("Helvetica-Bold", 15, 20, 14, 6),
    "h3": ("Helvetica-Bold", 12, 16, 8, 3),
    "p":  ("Helvetica", 10.5, 14, 0, 4),
    "bullet": ("Helvetica", 10.5, 14, 0, 2),
    "small": ("Helvetica-Oblique", 9, 12, 0, 2),
}


def escape_pdf_text(s: str) -> str:
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


# ---- Page layout engine ----
class PDFBuilder:
    def __init__(self):
        self.pages: List[List[bytes]] = []  # each page: list of content stream chunks
        self.cur_stream: List[bytes] = []
        self.y = PAGE_H - MARGIN_T

    def new_page(self):
        if self.cur_stream is not None:
            self.pages.append(self.cur_stream)
        self.cur_stream = []
        self.y = PAGE_H - MARGIN_T

    def ensure_space(self, needed: float):
        if self.y - needed < MARGIN_B:
            self.new_page()

    def draw_text(self, x: float, y: float, font: str, size: float, text: str):
        cmd = (
            f"BT /{font} {size} Tf {x:.2f} {y:.2f} Td "
            f"({escape_pdf_text(text)}) Tj ET\n"
        ).encode("latin-1", "replace")
        self.cur_stream.append(cmd)

    def draw_rule(self, y: float, color=(0.6, 0.6, 0.6)):
        cmd = (
            f"q {color[0]} {color[1]} {color[2]} RG 0.5 w "
            f"{MARGIN_L} {y:.2f} m {PAGE_W - MARGIN_R} {y:.2f} l S Q\n"
        ).encode("latin-1")
        self.cur_stream.append(cmd)

    def draw_filled_rect(self, x, y, w, h, color):
        cmd = (
            f"q {color[0]} {color[1]} {color[2]} rg "
            f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re f Q\n"
        ).encode("latin-1")
        self.cur_stream.append(cmd)

    # -- Block renderers --
    def render_heading(self, text: str, level: str):
        font, size, leading, sb, sa = STYLE[level]
        self.y -= sb
        # Title block accent for h1
        if level == "h1":
            self.ensure_space(leading + sa + 8)
            self.draw_filled_rect(MARGIN_L, self.y - leading + 4, 4, leading - 2, (0.10, 0.30, 0.55))
            self.draw_text(MARGIN_L + 12, self.y - size + 2, font, size, text)
        elif level == "h2":
            self.ensure_space(leading + sa + 6)
            self.draw_text(MARGIN_L, self.y - size + 1, font, size, text)
            self.draw_rule(self.y - size - 3, color=(0.10, 0.30, 0.55))
        else:
            self.ensure_space(leading + sa)
            self.draw_text(MARGIN_L, self.y - size + 1, font, size, text)
        self.y -= leading + sa

    def render_paragraph(self, text: str, level: str = "p"):
        font, size, leading, sb, sa = STYLE[level]
        lines = wrap_text(text, font, size, CONTENT_W)
        self.y -= sb
        for ln in lines:
            self.ensure_space(leading)
            self.draw_text(MARGIN_L, self.y - size + 1, font, size, ln)
            self.y -= leading
        self.y -= sa

    def render_bullet(self, text: str):
        font, size, leading, sb, sa = STYLE["bullet"]
        bullet = "\u2022 "
        # Use ASCII dash as fallback (latin-1 safe)
        bullet = "- "
        indent = text_width(bullet, font, size)
        lines = wrap_text(text, font, size, CONTENT_W - indent)
        for i, ln in enumerate(lines):
            self.ensure_space(leading)
            prefix = bullet if i == 0 else "  "
            self.draw_text(MARGIN_L, self.y - size + 1, font, size, prefix + ln)
            self.y -= leading
        self.y -= sa

    def render_table(self, rows: List[List[str]], col_widths: List[float], header: bool = True):
        font_h = "Helvetica-Bold"
        font_b = "Helvetica"
        size = 10
        leading = 13
        cell_pad_x = 5
        cell_pad_y = 4

        # Compute column x positions
        xs = [MARGIN_L]
        for w in col_widths:
            xs.append(xs[-1] + w)

        for ri, row in enumerate(rows):
            # Pre-wrap each cell
            wrapped = []
            for ci, cell in enumerate(row):
                cw = col_widths[ci] - 2 * cell_pad_x
                f = font_h if (header and ri == 0) else font_b
                wrapped.append(wrap_text(str(cell), f, size, cw))
            row_h = max(len(w) for w in wrapped) * leading + 2 * cell_pad_y

            self.ensure_space(row_h)
            # Header background
            if header and ri == 0:
                self.draw_filled_rect(MARGIN_L, self.y - row_h, sum(col_widths), row_h, (0.92, 0.94, 0.98))
            elif ri % 2 == 1:
                self.draw_filled_rect(MARGIN_L, self.y - row_h, sum(col_widths), row_h, (0.97, 0.97, 0.97))

            # Top border for first row, bottom for every row
            top = self.y
            bot = self.y - row_h
            # Horizontal lines
            for yy in (top, bot):
                cmd = (
                    f"q 0.7 0.7 0.7 RG 0.4 w {MARGIN_L} {yy:.2f} m "
                    f"{MARGIN_L + sum(col_widths):.2f} {yy:.2f} l S Q\n"
                ).encode("latin-1")
                self.cur_stream.append(cmd)
            # Vertical lines
            for x in xs:
                cmd = (
                    f"q 0.7 0.7 0.7 RG 0.4 w {x:.2f} {top:.2f} m "
                    f"{x:.2f} {bot:.2f} l S Q\n"
                ).encode("latin-1")
                self.cur_stream.append(cmd)

            # Draw text
            for ci, lines in enumerate(wrapped):
                f = font_h if (header and ri == 0) else font_b
                tx = xs[ci] + cell_pad_x
                ty = self.y - cell_pad_y - size + 1
                for ln in lines:
                    self.draw_text(tx, ty, f, size, ln)
                    ty -= leading

            self.y -= row_h

        self.y -= 6

    def render_block(self, b: Block):
        if b.kind == "pagebreak":
            self.new_page()
        elif b.kind == "spacer":
            try:
                self.y -= float(b.text or "8")
            except ValueError:
                self.y -= 8
        elif b.kind == "rule":
            self.draw_rule(self.y)
            self.y -= 6
        elif b.kind in ("h1", "h2", "h3"):
            self.render_heading(b.text, b.kind)
        elif b.kind == "p":
            self.render_paragraph(b.text, "p")
        elif b.kind == "small":
            self.render_paragraph(b.text, "small")
        elif b.kind == "bullet":
            self.render_bullet(b.text)
        elif b.kind == "table":
            self.render_table(b.rows, b.col_widths, b.header)

    def render(self, blocks: List[Block]):
        self.new_page()  # start first page
        for b in blocks:
            self.render_block(b)
        # finalize last page
        if self.cur_stream is not None:
            self.pages.append(self.cur_stream)
            self.cur_stream = None

    # -- Footer applied to each page after layout --
    def add_footers(self, title: str):
        n = len(self.pages)
        for i, stream in enumerate(self.pages, start=1):
            footer_y = MARGIN_B - 18
            cmd = (
                f"q 0.45 0.45 0.45 rg BT /Helvetica-Oblique 9 Tf "
                f"{MARGIN_L} {footer_y:.2f} Td ({escape_pdf_text(title)}) Tj ET Q\n"
            ).encode("latin-1")
            stream.append(cmd)
            page_label = f"Page {i} of {n}"
            x = PAGE_W - MARGIN_R - text_width(page_label, "Helvetica-Oblique", 9)
            cmd = (
                f"q 0.45 0.45 0.45 rg BT /Helvetica-Oblique 9 Tf "
                f"{x:.2f} {footer_y:.2f} Td ({escape_pdf_text(page_label)}) Tj ET Q\n"
            ).encode("latin-1")
            stream.append(cmd)


# ---- PDF file writer ----
def write_pdf(path: str, builder: PDFBuilder, doc_title: str):
    objects: List[bytes] = []  # raw object bodies (without "N 0 obj"/"endobj" wrappers)

    def add_object(body: bytes) -> int:
        objects.append(body)
        return len(objects)  # 1-based id

    # Reserve ids in order: catalog, pages, fonts (3..5), pages and contents.
    # We'll lay out as:
    # 1: Catalog
    # 2: Pages
    # 3: Font Helvetica
    # 4: Font Helvetica-Bold
    # 5: Font Helvetica-Oblique
    # 6..(6+n-1): Page
    # (6+n)..(6+2n-1): Contents

    n = len(builder.pages)
    page_ids = [6 + i for i in range(n)]
    content_ids = [6 + n + i for i in range(n)]
    kids_str = " ".join(f"{pid} 0 R" for pid in page_ids).encode("latin-1")

    catalog = b"<< /Type /Catalog /Pages 2 0 R >>"
    pages_obj = b"<< /Type /Pages /Kids [" + kids_str + b"] /Count " + str(n).encode() + b" >>"
    font1 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
    font2 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
    font3 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>"

    add_object(catalog)
    add_object(pages_obj)
    add_object(font1)
    add_object(font2)
    add_object(font3)

    resources = (
        b"<< /Font << /Helvetica 3 0 R /Helvetica-Bold 4 0 R "
        b"/Helvetica-Oblique 5 0 R >> >>"
    )

    for i in range(n):
        page = (
            b"<< /Type /Page /Parent 2 0 R "
            b"/MediaBox [0 0 " + f"{PAGE_W} {PAGE_H}".encode() + b"] "
            b"/Resources " + resources + b" "
            b"/Contents " + str(content_ids[i]).encode() + b" 0 R >>"
        )
        add_object(page)

    for i in range(n):
        raw = b"".join(builder.pages[i])
        compressed = zlib.compress(raw)
        body = (
            b"<< /Length " + str(len(compressed)).encode()
            + b" /Filter /FlateDecode >>\nstream\n"
            + compressed
            + b"\nendstream"
        )
        add_object(body)

    # Assemble PDF with xref table
    out = bytearray()
    out += b"%PDF-1.4\n%\xE2\xE3\xCF\xD3\n"
    offsets = [0]  # index 0 = free entry
    for idx, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += str(idx).encode() + b" 0 obj\n" + body + b"\nendobj\n"

    xref_pos = len(out)
    out += b"xref\n0 " + str(len(objects) + 1).encode() + b"\n"
    out += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        out += f"{off:010d} 00000 n \n".encode()

    info = (
        b"<< /Title (" + escape_pdf_text(doc_title).encode("latin-1", "replace") + b") "
        b"/Producer (Kiro pure-python PDF) >>"
    )
    info_id = add_object(info)  # NOTE: appended after xref – fix below
    # The above is wrong because we already wrote xref. We undo and re-do.
    # Simpler approach: include info up-front. Restart assembly.
    # (We'll just skip the Info object to keep this simple.)

    out_final = bytearray()
    out_final += b"%PDF-1.4\n%\xE2\xE3\xCF\xD3\n"
    objects = objects[:-1]  # remove the info we just appended
    offsets = [0]
    for idx, body in enumerate(objects, start=1):
        offsets.append(len(out_final))
        out_final += str(idx).encode() + b" 0 obj\n" + body + b"\nendobj\n"
    xref_pos = len(out_final)
    out_final += b"xref\n0 " + str(len(objects) + 1).encode() + b"\n"
    out_final += b"0000000000 65535 f \n"
    for off in offsets[1:]:
        out_final += f"{off:010d} 00000 n \n".encode()
    out_final += (
        b"trailer\n<< /Size " + str(len(objects) + 1).encode()
        + b" /Root 1 0 R >>\nstartxref\n"
        + str(xref_pos).encode()
        + b"\n%%EOF\n"
    )

    with open(path, "wb") as f:
        f.write(out_final)


# =====================================================================
# Content for the CA Final Nov 2026 AIR-1 study plan
# =====================================================================
def build_blocks() -> List[Block]:
    B = []
    # Cover
    B.append(Block("h1", "CA Final - November 2026"))
    B.append(Block("h2", "AIR 1 Strategy & Study Plan"))
    B.append(Block("p",
        "Target: All India Rank 1 in CA Final, November 2026 attempt (ICAI New Scheme of Education and Training, effective from May 2024). "
        "This document covers the syllabus area-wise, recommended hours, phase-wise timeline, and a daily routine."))
    B.append(Block("small",
        "Prepared on 21 May 2026. Approximate window to exam day: ~24 weeks (about 5.5 months). "
        "Adjust hours based on your articleship status, leave plan, and personal pace."))
    B.append(Block("rule"))

    # Section 1: Snapshot
    B.append(Block("h2", "1. The Big Picture"))
    B.append(Block("p",
        "Under the new scheme, CA Final has 6 papers across 2 groups. Each paper carries 100 marks; "
        "passing requires 40% in each paper and 50% aggregate per group. To target AIR 1 you should aim for "
        "75%+ aggregate (an exemption-grade score in every paper)."))
    B.append(Block("table", rows=[
        ["Group", "Paper", "Subject", "Nature"],
        ["I", "1", "Financial Reporting (FR)", "Practical + Theory"],
        ["I", "2", "Advanced Financial Management (AFM)", "Practical heavy"],
        ["I", "3", "Advanced Auditing, Assurance & Professional Ethics", "Theory heavy"],
        ["II", "4", "Direct Tax Laws & International Taxation", "Practical + Theory"],
        ["II", "5", "Indirect Tax Laws (GST + Customs & FTP)", "Practical + Theory"],
        ["II", "6", "Integrated Business Solutions (Multi-disciplinary, open book)", "Case study"],
    ], col_widths=[55, 45, 280, 103]))

    # Section 2: Total hours target
    B.append(Block("h2", "2. Total Study Hours - AIR 1 Target"))
    B.append(Block("p",
        "AIR 1 candidates typically clock 1,800-2,200 hours of focused study across the run-up to the exam. "
        "Spread across ~24 weeks at 11-12 hrs/day for 6 days a week, you reach ~1,900 hours. The split below is a "
        "guideline; adjust based on your strengths."))
    B.append(Block("table", rows=[
        ["Paper", "Total Hours", "First Reading", "Revision-1", "Revision-2 + Mocks"],
        ["Financial Reporting", "360", "200", "100", "60"],
        ["Advanced Financial Management", "300", "170", "80", "50"],
        ["Adv. Auditing & Prof. Ethics", "320", "180", "90", "50"],
        ["Direct Tax Laws & Intl. Tax", "360", "200", "100", "60"],
        ["Indirect Tax Laws (GST + Customs)", "320", "180", "90", "50"],
        ["Integrated Business Solutions", "180", "100", "50", "30"],
        ["Mock-test buffer / weak-area top-up", "160", "-", "-", "160"],
        ["TOTAL", "2000", "1030", "510", "460"],
    ], col_widths=[230, 60, 70, 70, 100]))

    B.append(Block("pagebreak"))

    # Section 3: Subject-wise deep dive
    B.append(Block("h2", "3. Paper-wise Areas to Cover & Hours"))

    # Paper 1: FR
    B.append(Block("h3", "Paper 1 - Financial Reporting (360 hrs)"))
    B.append(Block("p",
        "Highest-weight paper for ranks. Score-driver areas are Ind AS-based consolidation, business combinations, "
        "and financial instruments. Aim for 80+."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["Ind AS on Group Accounting (Ind AS 110, 111, 112, 28, 103)", "High", "70"],
        ["Ind AS on Financial Instruments (32, 107, 109)", "High", "55"],
        ["Ind AS on Assets, Liabilities & Revenue (16, 38, 36, 2, 115, 23, 19, 12)", "High", "60"],
        ["Ind AS on Presentation & Disclosures (1, 7, 8, 10, 24, 33, 34, 108)", "Medium", "35"],
        ["Ind AS 101 - First-time adoption", "Medium", "20"],
        ["Share-Based Payments (Ind AS 102)", "Medium", "15"],
        ["Integrated Reporting & Corporate Social Responsibility Reporting", "Low", "10"],
        ["Analysis of Financial Statements", "Medium", "20"],
        ["Schedule III & technical guides / EAC opinions", "Medium", "15"],
        ["Practice + RTPs/MTPs + ICAI Compiler", "-", "60"],
    ], col_widths=[330, 70, 60]))

    # Paper 2: AFM
    B.append(Block("h3", "Paper 2 - Advanced Financial Management (300 hrs)"))
    B.append(Block("p",
        "Highly scoring if practice is religious. Master valuation, derivatives and forex - they decide the rank cushion."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["Security Valuation & Portfolio Management", "High", "55"],
        ["Mutual Funds & Derivatives (Futures, Options)", "High", "45"],
        ["Foreign Exchange Exposure & Risk Management", "High", "40"],
        ["Mergers, Acquisitions & Corporate Restructuring", "High", "35"],
        ["International Financial Management & Interest-Rate Risk", "Medium", "30"],
        ["Startup Finance, Small & Medium Enterprises", "Medium", "20"],
        ["Financial Policy & Corporate Strategy / Risk Management", "Low", "15"],
        ["Securitization, Business Valuation models", "Medium", "20"],
        ["Practice + RTPs/MTPs + ICAI Compiler", "-", "40"],
    ], col_widths=[330, 70, 60]))

    # Paper 3: Auditing
    B.append(Block("h3", "Paper 3 - Advanced Auditing, Assurance & Professional Ethics (320 hrs)"))
    B.append(Block("p",
        "Theory paper - concept clarity, presentation and SA-quoting decide marks. Maintain a one-page summary per SA."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["Standards on Auditing (SA 200 - 720) - all 35+ SAs", "Very High", "90"],
        ["Professional Ethics (Code of Ethics, Schedules)", "High", "45"],
        ["Audit of Banks, NBFCs, Insurance & PSUs", "High", "35"],
        ["Audit Reports, CARO 2020, Reporting under CA Act", "High", "30"],
        ["Group Audits, Joint Audits & Special Purpose audits", "Medium", "20"],
        ["Forensic Audit, Investigation, Due Diligence", "Medium", "20"],
        ["Quality Control (SQC 1) & Engagement & Quality Reviews", "Medium", "15"],
        ["Audit Committees, Internal Financial Controls, SDG/ESG audit", "Medium", "20"],
        ["Digital Auditing, Data Analytics, AI in Audit", "Medium", "15"],
        ["Practice + RTPs/MTPs + ICAI Compiler", "-", "30"],
    ], col_widths=[330, 70, 60]))

    B.append(Block("pagebreak"))

    # Paper 4: DT
    B.append(Block("h3", "Paper 4 - Direct Tax Laws & International Taxation (360 hrs)"))
    B.append(Block("p",
        "Voluminous. Stick to one author + ICAI material; revise amendments and case law carefully. "
        "Finance Act applicable for Nov 2026 will be the Finance Act, 2025 (AY 2026-27) - confirm via ICAI announcement."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["Computation under all 5 heads + Set-off & Carry-forward", "High", "55"],
        ["Assessment of Companies, Firms, AOP, Trusts, Co-ops", "High", "50"],
        ["MAT/AMT, ICDS, Tax Audit linkages", "Medium", "25"],
        ["TDS, TCS, Advance Tax, Interest, Refunds", "High", "30"],
        ["Assessment Procedure, Appeals, Revision, Settlement", "Medium", "30"],
        ["Penalties, Prosecution, Search & Seizure, Survey", "Medium", "20"],
        ["Transfer Pricing & Specified Domestic Transactions", "High", "30"],
        ["Non-Resident Taxation, DTAA, BEPS, GAAR", "High", "40"],
        ["Equalisation Levy, Significant Economic Presence, Pillar Two basics", "Medium", "15"],
        ["Recent amendments, case laws, RTPs, MTPs", "-", "65"],
    ], col_widths=[330, 70, 60]))

    # Paper 5: IDT
    B.append(Block("h3", "Paper 5 - Indirect Tax Laws (320 hrs)"))
    B.append(Block("p",
        "GST is ~75 marks, Customs & FTP ~25 marks. Practice computational questions and notification-based amendments rigorously."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["GST: Levy, Supply, Composition, Exemptions", "High", "30"],
        ["GST: Time, Place & Value of Supply", "High", "30"],
        ["GST: Input Tax Credit (incl. blocked credit, ISD)", "High", "25"],
        ["GST: Registration, Tax Invoice, E-way Bill, E-invoicing", "Medium", "20"],
        ["GST: Returns, Payment, TDS, TCS, Refunds", "Medium", "20"],
        ["GST: Assessment, Audit, Inspection, Search, Seizure, Demands", "Medium", "20"],
        ["GST: Appeals, Advance Ruling, Offences & Penalties", "Medium", "15"],
        ["GST: Job work, Liability in special cases, Anti-profiteering", "Medium", "15"],
        ["Customs Act: Levy, Valuation, Types of Duty, Baggage", "High", "30"],
        ["Customs: Warehousing, Drawback, Refund, Export procedures", "Medium", "20"],
        ["Foreign Trade Policy 2023 - schemes, EOU, SEZ", "Medium", "15"],
        ["Recent amendments, case laws, RTPs, MTPs", "-", "80"],
    ], col_widths=[330, 70, 60]))

    # Paper 6: IBS
    B.append(Block("h3", "Paper 6 - Integrated Business Solutions (180 hrs)"))
    B.append(Block("p",
        "Open-book, multi-disciplinary case-study paper combining all 5 core subjects with Strategic Cost & Performance Management, "
        "Risk Management and Corporate & Economic Laws. Strategy is to build an indexed Master File and practice past case studies."))
    B.append(Block("table", rows=[
        ["Area", "Weightage", "Hours"],
        ["Strategic Cost & Performance Management (SCPM)", "High", "40"],
        ["Risk Management - frameworks (COSO ERM, ISO 31000)", "Medium", "20"],
        ["Corporate & Economic Laws (Companies Act, FEMA, IBC, PMLA, Competition)", "High", "40"],
        ["Cross-paper case-study practice (FR + DT + AFM + Audit blends)", "High", "50"],
        ["Build Master File / Index / Sticky-note system", "-", "20"],
        ["ICAI sample case studies, RTPs, MTPs", "-", "10"],
    ], col_widths=[330, 70, 60]))

    B.append(Block("pagebreak"))

    # Section 4: Phase-wise plan
    B.append(Block("h2", "4. Phase-wise Timeline (May 2026 -> Nov 2026)"))
    B.append(Block("table", rows=[
        ["Phase", "Window", "Focus", "Deliverable"],
        ["Phase 1 - Foundation", "21 May - 31 Jul (10 weeks)", "First reading of FR, AFM, DT, IDT (heavy practical subjects). 70 hrs/week.", "Concept notes + 1 attempt of every illustration."],
        ["Phase 2 - Coverage", "01 Aug - 15 Sep (6.5 weeks)", "First reading of Audit, IBS, finish remaining chapters. Theory consolidation.", "Single-page summary per chapter; SA & Ind AS charts."],
        ["Phase 3 - Revision 1", "16 Sep - 15 Oct (4 weeks)", "Full Group I + Group II revision. Past papers, RTPs, MTPs.", "All RTPs solved; weak-list created."],
        ["Phase 4 - Mocks", "16 Oct - 28 Oct (~2 weeks)", "Full-length timed mocks (3 hr each, paper-pattern). Self/Mentor evaluation.", "12 mocks (2 per paper) with score tracker."],
        ["Phase 5 - Final Revision", "29 Oct - exam day", "Only summaries + amendment booklet + flashcards + critical case laws.", "Confidence walk-in."],
    ], col_widths=[100, 130, 165, 88]))

    # Section 5: Weekly cadence
    B.append(Block("h2", "5. Weekly Cadence"))
    B.append(Block("bullet", "Mon-Sat: 11-12 study hours/day (split into 3-4 deep blocks)."))
    B.append(Block("bullet", "Sunday: Light day - 4 hrs revision + weekly mock test (2-3 hrs) + planning the next week."))
    B.append(Block("bullet", "Rotate 2 subjects per day in Phases 1-2 (one practical + one theory) to prevent fatigue."))
    B.append(Block("bullet", "Reserve last 60 mins of each day for active recall: write headings without notes."))
    B.append(Block("bullet", "Once a week: 90-min topic-wise mock (e.g., Ind AS 115 only); helps with depth."))

    # Section 6: Daily routine
    B.append(Block("h2", "6. Sample Daily Schedule (12-hour study day)"))
    B.append(Block("table", rows=[
        ["Time", "Activity", "Hours"],
        ["05:30 - 06:00", "Wake up, hydrate, light stretching", "0.5"],
        ["06:00 - 09:00", "Block 1 - Practical subject (FR/AFM/DT/IDT)", "3.0"],
        ["09:00 - 10:00", "Breakfast + short walk", "1.0"],
        ["10:00 - 13:00", "Block 2 - Same practical subject (sums + concepts)", "3.0"],
        ["13:00 - 14:30", "Lunch + 20-min nap", "1.5"],
        ["14:30 - 17:30", "Block 3 - Theory subject (Audit / IBS / Law)", "3.0"],
        ["17:30 - 18:30", "Snack + walk + hobby", "1.0"],
        ["18:30 - 21:30", "Block 4 - Mixed: practice questions + active recall", "3.0"],
        ["21:30 - 22:00", "Daily review + plan next day + journal", "0.5"],
        ["22:00 - 22:30", "Wind-down, no screens", "0.5"],
        ["22:30 - 05:30", "Sleep (7 hrs)", "-"],
        ["TOTAL Focus Hours", "", "12.0"],
    ], col_widths=[110, 320, 53]))

    B.append(Block("pagebreak"))

    # Section 7: AIR 1 specific tips
    B.append(Block("h2", "7. AIR 1 Specific Tactics"))
    B.append(Block("bullet", "ICAI-first principle: Study Material, RTPs, MTPs, Past Papers, and Suggested Answers are non-negotiable. Toppers consistently quote ICAI material as their primary source."))
    B.append(Block("bullet", "Three-pass revision: First reading -> structured notes; Second pass -> compress to one-pager per chapter; Third pass -> only one-pagers + mock corrections."))
    B.append(Block("bullet", "Maintain an Amendments Notebook (Direct Tax, Indirect Tax, Companies Act, SAs). Update weekly from ICAI's monthly journal and CA institute newsletters."))
    B.append(Block("bullet", "Active Recall + Spaced Repetition: Use flashcards (Anki) for case laws, SAs, Ind AS numbers, GST sections. 20 mins/day."))
    B.append(Block("bullet", "Presentation: Always quote section / SA / Ind AS / clause numbers. Use working notes. Underline final answers. Toppers visibly score by presentation."))
    B.append(Block("bullet", "Mock evaluation discipline: Write under timed exam conditions, then evaluate against ICAI Suggested Answer using a marking rubric. Track marks lost per reason (concept / presentation / silly)."))
    B.append(Block("bullet", "Weak-list driven study: Maintain a living list of weak topics and ensure every week kills 3-5 items from it."))
    B.append(Block("bullet", "Health is a strategy lever: 7 hrs sleep, 30-min daily exercise, 2L water, no junk in last 2 months. Burnout costs more than 50 hrs of study saved."))
    B.append(Block("bullet", "Mentor / peer review: 1 weekly call with a mentor (CA / topper) to review mocks. External eye finds presentation gaps."))
    B.append(Block("bullet", "Last 7 days: only revise summaries, do not pick anything new. Revisit the Amendments Notebook 3 times in this window."))

    # Section 8: Recommended resources
    B.append(Block("h2", "8. Recommended Resources"))
    B.append(Block("table", rows=[
        ["Paper", "Primary", "Secondary"],
        ["FR", "ICAI Study Material + Module", "Padhuka / Parveen Sharma / D.S. Rawat (any one)"],
        ["AFM", "ICAI SM + Practice Manual", "Aaditya Jain / Sanjay Saraf / Vinod Kumar Agarwal"],
        ["Audit", "ICAI SM + ICAI Code of Ethics", "Surbhi Bansal / Khushboo Sanghavi / Pankaj Garg"],
        ["DT", "ICAI SM + Bangar / Vinod Gupta", "ICAI Amendment Booklet (very important)"],
        ["IDT", "ICAI SM + Bangar / Yashvant Mangal", "ICAI Amendment Booklet (very important)"],
        ["IBS", "ICAI Case-study Digest", "Past IBS sample papers + RTPs"],
        ["For all", "ICAI RTP + MTP + Suggested Answers", "BoS Knowledge Portal / ICAI YouTube channel"],
    ], col_widths=[55, 200, 228]))

    # Section 9: Tracking dashboard
    B.append(Block("h2", "9. Tracking Dashboard (set up in a spreadsheet)"))
    B.append(Block("bullet", "Daily: hours studied per subject, topic covered, questions attempted, accuracy."))
    B.append(Block("bullet", "Weekly: % syllabus completed per paper, mocks taken, marks scored, weak-areas closed."))
    B.append(Block("bullet", "Monthly: gap analysis vs. plan, re-allocation of hours, sleep & exercise compliance."))
    B.append(Block("bullet", "Set traffic-light status for each chapter: Red (not done) -> Amber (read once) -> Green (revised + practiced) -> Blue (mock-tested)."))

    # Closing
    B.append(Block("h2", "10. The Mindset"))
    B.append(Block("p",
        "AIR 1 is not won by extra hours; it is won by deliberate hours - clarity of concept, ruthless revision, "
        "and exam-temperament built through honest mocks. Trust the plan, track the metrics, protect the basics: "
        "sleep, food, family time on Sundays. Show up for the next study block, every single day."))
    B.append(Block("small", "Disclaimer: Syllabus and applicable laws follow ICAI announcements. Always verify the current applicable Finance Act, Ind AS list, SA list, and amendment booklet for the November 2026 attempt on icai.org before finalizing your study plan."))

    return B


def main():
    blocks = build_blocks()
    builder = PDFBuilder()
    builder.render(blocks)
    builder.add_footers("CA Final Nov 2026 - AIR 1 Study Plan")
    out_path = "CA_Final_Nov_2026_AIR1_Study_Plan.pdf"
    write_pdf(out_path, builder, "CA Final Nov 2026 - AIR 1 Study Plan")
    print(f"Wrote: {out_path}")


if __name__ == "__main__":
    main()
