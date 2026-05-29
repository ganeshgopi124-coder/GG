"""
Pure-Python PDF generator for the Wipro Buyback 2026 -- Day-by-Day Execution Plan.

Reuses the in-house PDF engine pattern from generate_pdf.py (no external libs).
Produces: Wipro_Buyback_2026_Action_Plan.pdf

Educational research only. Not investment advice.
"""

import zlib
from dataclasses import dataclass, field
from typing import List

# ---- Page geometry (A4) ----
PAGE_W = 595.28
PAGE_H = 841.89
MARGIN_L = 56
MARGIN_R = 56
MARGIN_T = 56
MARGIN_B = 56
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

AVG_WIDTH = {
    "Helvetica": 0.50,
    "Helvetica-Bold": 0.53,
    "Helvetica-Oblique": 0.50,
}


def text_width(s: str, font: str, size: float) -> float:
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
            while text_width(w, font, size) > max_w and len(w) > 1:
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


@dataclass
class Block:
    kind: str
    text: str = ""
    rows: List[List[str]] = field(default_factory=list)
    col_widths: List[float] = field(default_factory=list)
    header: bool = True


STYLE = {
    "h1": ("Helvetica-Bold", 22, 28, 14, 6),
    "h2": ("Helvetica-Bold", 15, 20, 14, 6),
    "h3": ("Helvetica-Bold", 12, 16, 8, 3),
    "p":  ("Helvetica", 10.5, 14, 0, 4),
    "bullet": ("Helvetica", 10.5, 14, 0, 2),
    "small": ("Helvetica-Oblique", 9, 12, 0, 2),
}


def escape_pdf_text(s: str) -> str:
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


class PDFBuilder:
    def __init__(self):
        self.pages: List[List[bytes]] = []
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

    def render_heading(self, text: str, level: str):
        font, size, leading, sb, sa = STYLE[level]
        self.y -= sb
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
        font, size, leading, _, sa = STYLE["bullet"]
        bullet = "- "
        indent = text_width(bullet, font, size)
        lines = wrap_text(text, font, size, CONTENT_W - indent)
        for i, ln in enumerate(lines):
            self.ensure_space(leading)
            prefix = bullet if i == 0 else "  "
            self.draw_text(MARGIN_L, self.y - size + 1, font, size, prefix + ln)
            self.y -= leading
        self.y -= sa

    def render_table(self, rows, col_widths, header=True):
        font_h = "Helvetica-Bold"
        font_b = "Helvetica"
        size = 10
        leading = 13
        cell_pad_x = 5
        cell_pad_y = 4

        xs = [MARGIN_L]
        for w in col_widths:
            xs.append(xs[-1] + w)

        for ri, row in enumerate(rows):
            wrapped = []
            for ci, cell in enumerate(row):
                cw = col_widths[ci] - 2 * cell_pad_x
                f = font_h if (header and ri == 0) else font_b
                wrapped.append(wrap_text(str(cell), f, size, cw))
            row_h = max(len(w) for w in wrapped) * leading + 2 * cell_pad_y

            self.ensure_space(row_h)
            if header and ri == 0:
                self.draw_filled_rect(MARGIN_L, self.y - row_h, sum(col_widths), row_h, (0.92, 0.94, 0.98))
            elif ri % 2 == 1:
                self.draw_filled_rect(MARGIN_L, self.y - row_h, sum(col_widths), row_h, (0.97, 0.97, 0.97))

            top = self.y
            bot = self.y - row_h
            for yy in (top, bot):
                cmd = (
                    f"q 0.7 0.7 0.7 RG 0.4 w {MARGIN_L} {yy:.2f} m "
                    f"{MARGIN_L + sum(col_widths):.2f} {yy:.2f} l S Q\n"
                ).encode("latin-1")
                self.cur_stream.append(cmd)
            for x in xs:
                cmd = (
                    f"q 0.7 0.7 0.7 RG 0.4 w {x:.2f} {top:.2f} m "
                    f"{x:.2f} {bot:.2f} l S Q\n"
                ).encode("latin-1")
                self.cur_stream.append(cmd)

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
        self.new_page()
        for b in blocks:
            self.render_block(b)
        if self.cur_stream is not None:
            self.pages.append(self.cur_stream)
            self.cur_stream = None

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


def write_pdf(path: str, builder: PDFBuilder, doc_title: str):
    objects: List[bytes] = []

    def add_object(body: bytes) -> int:
        objects.append(body)
        return len(objects)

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

    out_final = bytearray()
    out_final += b"%PDF-1.4\n%\xE2\xE3\xCF\xD3\n"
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
# Content for the Wipro Buyback Action Plan
# =====================================================================
def build_blocks() -> List[Block]:
    B: List[Block] = []

    # Cover
    B.append(Block("h1", "Wipro Buyback 2026 - Personal Action Plan"))
    B.append(Block("h2", "Day-by-Day Execution Checklist & Risk Map"))
    B.append(Block("p",
        "Personalised plan for: 750 shares purchased at average cost Rs. 206 (total invested Rs. 1,54,500). "
        "Status: Small Shareholder (under Rs. 2 lakh) -- eligible for the 15% reserved retail bucket."))
    B.append(Block("small",
        "Prepared 29 May 2026. EDUCATIONAL RESEARCH ONLY. Not investment advice. "
        "Past performance does not guarantee future returns. Consult a SEBI-registered advisor / CA."))
    B.append(Block("rule"))

    # Section 1: The Trade Snapshot
    B.append(Block("h2", "1. The Trade at a Glance"))
    B.append(Block("table", rows=[
        ["Item", "Detail"],
        ["Buyback Size", "Rs. 15,000 crore (Wipro's largest ever)"],
        ["Buyback Price", "Rs. 250 per share"],
        ["Method", "Tender Offer (proportionate)"],
        ["Reserved for Small Shareholders", "Rs. 2,250 crore (15% of buyback)"],
        ["Premium over current ~Rs. 210 market price", "~19-21%"],
        ["Premium over your cost Rs. 206", "~21.4%"],
        ["Record Date", "5 June 2026 (Thursday)"],
        ["Ex-Buyback Date", "4 June 2026 (Wednesday) - last day to buy & be eligible"],
        ["Estimated Tender Window", "16 to 25 June 2026 (subject to SEBI clearance)"],
        ["Estimated Settlement", "30 June - 3 July 2026"],
        ["Q1 FY27 Results (key risk)", "Approx 17 July 2026"],
    ], col_widths=[210, 273]))

    # Section 2: Final 7-step plan
    B.append(Block("h2", "2. The 7-Step Safe Profit Exit Plan"))
    B.append(Block("table", rows=[
        ["#", "Date", "Action", "Why"],
        ["1", "Now - 4 Jun 2026", "HOLD all 750 shares. Do NOT buy more, do NOT sell.", "Buying more risks crossing Rs. 2 lakh threshold (loses small-shareholder status)."],
        ["2", "5 Jun 2026 (Thu)", "Record Date - automatic. No action needed.", "Your name auto-recorded in Wipro's books as eligible."],
        ["3", "6-14 Jun 2026", "Read Letter of Offer when received. Note your entitlement %.", "Confirms eligibility and disclosed entitlement ratio."],
        ["4", "16 Jun 2026 (Mon)", "TENDER ALL 750 SHARES on Day 1 of tender window via your broker app.", "Day-1 tendering avoids missed-deadline risk; some brokers prioritise early submissions."],
        ["5", "20-24 Jun 2026", "OPTIONAL: place LIMIT SELL @ Rs. 213 for ~350 shares (if broker permits selling un-tendered portion).", "Locks in best historical price-zone of tender window."],
        ["6", "25 Jun 2026 (Wed)", "Tender closes. No action - just wait.", "Acceptance ratios get computed by NSE/BSE."],
        ["7", "30 Jun - 3 Jul", "Buyback proceeds credited (~Rs. 1,03,250 in base case). Un-accepted shares return to demat.", "Money in account. Trade is half complete."],
        ["8", "7-11 Jul 2026", "SELL ALL remaining residual shares before 14 July (Q1 FY27 results land ~17 Jul).", "Avoid result-day downside risk."],
    ], col_widths=[18, 90, 175, 200]))

    B.append(Block("pagebreak"))

    # Section 3: Calendar
    B.append(Block("h2", "3. Calendar - Critical Dates to Mark"))
    B.append(Block("bullet", "29 May (Today): Hold. Stock currently around Rs. 205-215 with ongoing buyback rally."))
    B.append(Block("bullet", "4 June (Wed): Last day to buy and still be eligible (ex-date is 5 June)."))
    B.append(Block("bullet", "5 June (Thu): RECORD DATE - automatic eligibility lock-in."))
    B.append(Block("bullet", "16 June (Mon): TENDER OPENS. Set 3 phone reminders. Apply on Day 1."))
    B.append(Block("bullet", "20-24 June: Optimal window to sell residuals at peak tender price."))
    B.append(Block("bullet", "25 June (Wed): TENDER CLOSES."))
    B.append(Block("bullet", "Approx 3 July (Thu): Money credited (~Rs. 1,03,250)."))
    B.append(Block("bullet", "7-11 July: EXIT all residual shares before Q1 FY27 results."))
    B.append(Block("bullet", "Approx 17 July: Q1 FY27 results - DO NOT BE HOLDING ANYTHING by then."))

    # Section 4: P&L sensitivity table
    B.append(Block("h2", "4. P&L Sensitivity by Acceptance Ratio & Exit Price"))
    B.append(Block("p",
        "Assumptions: 750 shares tendered at Rs. 250. Residual shares sold at the Exit Price column. "
        "Buyback price Rs. 250 fixed. Cost Rs. 206/share."))
    B.append(Block("table", rows=[
        ["Acceptance %", "Accepted Shares", "Buyback Proceeds", "Residual Sold @ Rs. 200", "Residual Sold @ Rs. 210", "Residual Sold @ Rs. 215"],
        ["30% (floor)", "225", "Rs. 56,250", "Rs. 1,05,000 -> Net P/L: +Rs. 6,750", "Rs. 1,10,250 -> +Rs. 12,000", "Rs. 1,12,875 -> +Rs. 14,625"],
        ["45%", "338", "Rs. 84,500", "Rs. 82,400 -> +Rs. 12,400", "Rs. 86,520 -> +Rs. 16,520", "Rs. 88,580 -> +Rs. 18,580"],
        ["55% (most likely)", "413", "Rs. 1,03,250", "Rs. 67,400 -> +Rs. 16,150", "Rs. 70,770 -> +Rs. 19,520", "Rs. 72,455 -> +Rs. 21,205"],
        ["70%", "525", "Rs. 1,31,250", "Rs. 45,000 -> +Rs. 21,750", "Rs. 47,250 -> +Rs. 24,000", "Rs. 48,375 -> +Rs. 25,125"],
        ["78% (2023 case)", "585", "Rs. 1,46,250", "Rs. 33,000 -> +Rs. 24,750", "Rs. 34,650 -> +Rs. 26,400", "Rs. 35,475 -> +Rs. 27,225"],
    ], col_widths=[68, 60, 75, 96, 92, 92]))
    B.append(Block("small",
        "Net P/L is gross (pre-tax) profit on Rs. 1,54,500 invested. Subtract approx 12-15% blended capital-gains tax to estimate post-tax."))

    # Section 5: Loss & risk map
    B.append(Block("h2", "5. Loss & Risk Map - Maximum Possible Losses"))
    B.append(Block("table", rows=[
        ["Scenario", "Probability", "Impact"],
        ["All goes well (base case)", "~65%", "Profit Rs. 13,000 - Rs. 17,000 (8.5-11%)"],
        ["Low acceptance + mild stock drop", "~20%", "Profit Rs. 3,800 - Rs. 8,000 (2.5-5%)"],
        ["Stock crashes mid-tender to Rs. 180", "~8%", "Profit still Rs. 8,000 - Rs. 9,400 (5-6%) - tendered shares locked at Rs. 250"],
        ["Execution mistake (forgot to tender / sold early)", "~5%", "Loss Rs. 10,000 - Rs. 15,000 (-7 to -10%)"],
        ["Black-swan: Wipro to Rs. 100 + you sell residuals", "<1%", "Loss approx Rs. 17,500 (-11%)"],
        ["Theoretical worst (Wipro to 0)", "Effectively 0%", "Loss Rs. 68,000 (-44%)"],
    ], col_widths=[235, 80, 168]))
    B.append(Block("p",
        "Break-even price for residuals: ~Rs. 152. Wipro must crash 28% from current price for the trade to result in a net loss "
        "(probability < 2% in 5-6 weeks)."))

    B.append(Block("pagebreak"))

    # Section 6: Q1 FY27 outlook
    B.append(Block("h2", "6. Q1 FY27 Results Outlook (~17 July 2026)"))
    B.append(Block("p",
        "Wipro management has officially guided Q1 FY27 IT services revenue at $2,597-$2,651 million, "
        "implying SEQUENTIAL GROWTH OF -2% TO 0% in constant currency. This is a SOFT quarter by definition."))
    B.append(Block("h3", "Why Q1 will likely be weak:"))
    B.append(Block("bullet", "US BFSI weakness - Wipro's largest vertical is cutting discretionary spend."))
    B.append(Block("bullet", "Delayed deal ramp-ups specifically called out by CEO."))
    B.append(Block("bullet", "AI cannibalisation pressure on $315B Indian IT industry."))
    B.append(Block("bullet", "Sector-wide caution - Infosys FY27 guide 1.5-3.5%, HCLTech 1-4%."))
    B.append(Block("bullet", "TCS reported first annual revenue decline in 20+ years in FY26."))
    B.append(Block("bullet", "Nifty IT down 27% YTD 2026 - institutional money already exiting."))
    B.append(Block("h3", "Mitigating factors:"))
    B.append(Block("bullet", "Q4 FY26 large-deal bookings surged 65% QoQ to $1.44B - fuel for H2 FY27."))
    B.append(Block("bullet", "Total Q4 order book at $3.5B (up 3.2% QoQ)."))
    B.append(Block("bullet", "ServiceNow AI partnership announced 28 May 2026."))
    B.append(Block("bullet", "FY26 operating margin 17.2% - cost discipline holding."))
    B.append(Block("bullet", "Stock down 23% YTD - low expectations bar."))
    B.append(Block("h3", "Result-day stock-move probability:"))
    B.append(Block("table", rows=[
        ["Outcome", "Probability", "Likely Stock Move"],
        ["Beat guidance, raised FY27 outlook", "15%", "+5% to +8%"],
        ["In-line, guidance maintained", "50%", "-1% to +2% (range-bound)"],
        ["Miss, weak Q2 guidance", "30%", "-3% to -5%"],
        ["Big miss, FY27 cut", "5%", "-7% to -10%"],
    ], col_widths=[230, 80, 173]))
    B.append(Block("p",
        "Probability-weighted expected move: -1.5% to -2%. The asymmetry favours selling residuals BEFORE 14 July."))

    # Section 7: Stop-loss / trailing stop framework
    B.append(Block("h2", "7. Stop-Loss & Trailing-Stop Framework"))
    B.append(Block("h3", "Hard Stop-Loss on Residual Shares"))
    B.append(Block("bullet", "Set a STOP-LOSS at Rs. 195 on residual shares during tender window."))
    B.append(Block("bullet", "If triggered, sell immediately - prevents 2020-style decay."))
    B.append(Block("h3", "Trailing Stop (recommended for residual lot)"))
    B.append(Block("bullet", "Initial trail level: Rs. 200."))
    B.append(Block("bullet", "If price crosses Rs. 215, raise trail to Rs. 205."))
    B.append(Block("bullet", "If price crosses Rs. 220, raise trail to Rs. 210."))
    B.append(Block("bullet", "If price crosses Rs. 225, raise trail to Rs. 215 (locks in ~Rs. 9/share gain on residual)."))
    B.append(Block("h3", "Pre-Q1 Hard Exit Rule"))
    B.append(Block("bullet", "Regardless of price, EXIT all residuals by 14 July 2026 (3 trading days before Q1 results)."))

    # Section 8: Broker tendering quick guide
    B.append(Block("h2", "8. How to Tender - Common Brokers"))
    B.append(Block("table", rows=[
        ["Broker", "Tender Path", "Notes"],
        ["Zerodha (Kite)", "Console -> Portfolio -> Buyback notification -> Apply", "1-click apply. Confirmation email sent."],
        ["Groww", "Stocks tab -> Buyback section -> Wipro -> Tender", "Free. Set notifications on."],
        ["Upstox", "Pro web -> Corporate Actions -> Buyback -> Apply", "Mobile app also supports."],
        ["ICICI Direct", "Login -> CFD/Cash -> Tender Offer -> Wipro Buyback", "Has minimum-share entry requirement (usually fine for 750)."],
        ["HDFC Securities", "Account -> Corporate Actions -> Buyback Offer", "Usually requires next-day settlement of any prior trades."],
        ["Angel One", "Tools -> Buyback / Tender Offer -> Apply", "Auto-credits proceeds on settlement."],
    ], col_widths=[110, 230, 143]))
    B.append(Block("p",
        "Universal tip: tender the FULL 750 shares (not just entitled portion). Un-allocated retail bucket "
        "gets redistributed to those who tendered above their entitlement."))

    B.append(Block("pagebreak"))

    # Section 9: Three things you must NOT do
    B.append(Block("h2", "9. Three Things You Must NOT Do"))
    B.append(Block("bullet", "DO NOT buy more Wipro shares before 5 June - risks crossing Rs. 2 lakh threshold and losing small-shareholder status (acceptance falls from ~55% to ~5%)."))
    B.append(Block("bullet", "DO NOT hold residual shares past 14 July - Q1 FY27 results landmine."))
    B.append(Block("bullet", "DO NOT panic-sell during ex-date drop on 5-6 June - that drop is expected and arbitrage-driven; usually reverses within the tender window."))

    # Section 10: Final P&L
    B.append(Block("h2", "10. Expected Final P&L (Base Case)"))
    B.append(Block("table", rows=[
        ["Item", "Calculation", "Amount (Rs.)"],
        ["Initial Investment", "750 x Rs. 206", "1,54,500"],
        ["Buyback proceeds (A)", "~413 shares x Rs. 250", "1,03,250"],
        ["Residual sale 7-11 Jul (B)", "~337 shares x Rs. 208", "70,096"],
        ["Total cash out (A + B)", "", "1,73,346"],
        ["Gross profit", "", "18,846"],
        ["Less: ~15% blended CG tax", "", "2,827"],
        ["NET PROFIT", "", "16,019"],
        ["Net return on capital", "", "10.4%"],
        ["Time horizon", "Today -> 11 July", "~6 weeks"],
        ["Annualised", "", "~90%"],
    ], col_widths=[170, 170, 143]))

    # Section 11: One-line summary
    B.append(Block("h2", "11. One-Line Summary"))
    B.append(Block("p",
        "Tender all 750 shares on 16 June 2026. Sell any leftover residuals between 7-11 July 2026. "
        "Walk away with approximately Rs. 16,000 net profit (10.4%) in 6 weeks."))

    # Disclaimer
    B.append(Block("h2", "12. Disclaimer"))
    B.append(Block("p",
        "This document is for educational research and personal planning only. It is NOT investment advice. "
        "Markets are uncertain; acceptance ratios, post-buyback prices, and tax rules can change. "
        "Consult a SEBI-registered investment advisor and a Chartered Accountant before acting. "
        "Sources reviewed: Economic Times, BusinessToday, Moneycontrol, AngelOne, CNBCTV18, IndMoney, "
        "BusinessWorld, LiveMint, Reuters, Yahoo Finance, MarketBeat, and Wipro's own Q4 FY26 earnings call."))

    return B


def main():
    out_path = "/projects/sandbox/GG/Wipro_Buyback_2026_Action_Plan.pdf"
    builder = PDFBuilder()
    blocks = build_blocks()
    builder.render(blocks)
    builder.add_footers("Wipro Buyback 2026 - Action Plan (Educational only)")
    write_pdf(out_path, builder, "Wipro Buyback 2026 - Personal Action Plan")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
