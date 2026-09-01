from __future__ import annotations

import os
import sys
from pathlib import Path

DEPS = Path(__file__).resolve().parents[4] / ".codex_deps" / "documents"
if DEPS.exists():
    sys.path.insert(0, str(DEPS))

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Mm, Pt, RGBColor


HERE = Path(__file__).resolve().parent
DOMAIN = HERE.parent
OUTPUT = HERE / "MarketPulse_Instacart_Final_Domain_Report.docx"

NAVY = "17365D"
BLUE = "2F75B5"
LIGHT_BLUE = "D9EAF7"
PALE_BLUE = "EEF5FA"
ORANGE = "ED7D31"
GOLD = "806000"
RED = "9C0006"
PALE_RED = "FCE4D6"
GREEN = "375623"
PALE_GREEN = "E2F0D9"
GRAY = "666666"
LIGHT_GRAY = "F2F2F2"
WHITE = "FFFFFF"
BLACK = "000000"

CONTENT_MM = 170


def rgb(hex_value: str) -> RGBColor:
    return RGBColor.from_string(hex_value)


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=90, start=120, bottom=90, end=120) -> None:
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    header = OxmlElement("w:tblHeader")
    header.set(qn("w:val"), "true")
    tr_pr.append(header)


def set_table_fixed(table, widths_mm: list[float]) -> None:
    table.autofit = False
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl_pr = table._tbl.tblPr
    tbl_layout = tbl_pr.find(qn("w:tblLayout"))
    if tbl_layout is None:
        tbl_layout = OxmlElement("w:tblLayout")
        tbl_pr.append(tbl_layout)
    tbl_layout.set(qn("w:type"), "fixed")
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    total_dxa = round(sum(widths_mm) / 25.4 * 1440)
    tbl_w.set(qn("w:w"), str(total_dxa))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths_mm:
        grid_col = OxmlElement("w:gridCol")
        grid_col.set(qn("w:w"), str(round(width / 25.4 * 1440)))
        grid.append(grid_col)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(round(widths_mm[idx] / 25.4 * 1440)))
            tc_w.set(qn("w:type"), "dxa")
            cell.width = Mm(widths_mm[idx])
            set_cell_margins(cell)


def add_table(doc: Document, headers: list[str], rows: list[list[str]], widths_mm: list[float],
              header_fill: str = NAVY, font_size: float = 8.5):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    set_repeat_table_header(table.rows[0])
    for idx, header in enumerate(headers):
        cell = table.rows[0].cells[idx]
        cell.text = header
        set_cell_shading(cell, header_fill)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.color.rgb = rgb(WHITE)
            run.font.size = Pt(font_size)
            run.font.name = "Arial"
    for r_idx, values in enumerate(rows):
        cells = table.add_row().cells
        for c_idx, value in enumerate(values):
            cells[c_idx].text = str(value)
            cells[c_idx].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            if r_idx % 2:
                set_cell_shading(cells[c_idx], LIGHT_GRAY)
            for p in cells[c_idx].paragraphs:
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                for run in p.runs:
                    run.font.name = "Arial"
                    run.font.size = Pt(font_size)
    set_table_fixed(table, widths_mm)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def set_font(run, name="Times New Roman", size=None, bold=None, italic=None, color=None):
    run.font.name = name
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), name)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    if color is not None:
        run.font.color.rgb = rgb(color)


def set_style_font(style, name, size, bold=False, color=BLACK):
    style.font.name = name
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:ascii"), name)
    style._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), name)
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = rgb(color)


def add_page_field(paragraph, field_name: str) -> None:
    run = paragraph.add_run()
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = field_name
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run._r.extend([fld_char1, instr_text, fld_char2])


def add_field(paragraph, instruction: str, placeholder: str = "Update field in Word") -> None:
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = instruction
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = placeholder
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, text, end])


def set_page_number_format(section, fmt: str, start: int = 1) -> None:
    sect_pr = section._sectPr
    pg_num = sect_pr.find(qn("w:pgNumType"))
    if pg_num is None:
        pg_num = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num)
    pg_num.set(qn("w:fmt"), fmt)
    pg_num.set(qn("w:start"), str(start))


def configure_section(section, page_fmt="decimal", start=1, first_page=False):
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(25)
    section.left_margin = Mm(25)
    section.right_margin = Mm(15)
    section.bottom_margin = Mm(15)
    section.header_distance = Mm(12.5)
    section.footer_distance = Mm(8)
    section.different_first_page_header_footer = first_page
    set_page_number_format(section, page_fmt, start)
    header = section.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.text = "MARKETPULSE  |  INSTACART CUSTOMER & MERCHANDISING ANALYTICS"
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(0)
    for r in hp.runs:
        set_font(r, "Arial", 8, bold=True, color=GRAY)
    footer = section.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(fp.add_run("MarketPulse  |  Instacart Domain  |  Cairo 2026  |  "), "Arial", 8, color=GRAY)
    add_page_field(fp, "PAGE")


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(text, style=f"Heading {level}")
    p.paragraph_format.keep_with_next = True
    return p


def add_body(doc, text, bold_lead: str | None = None):
    p = doc.add_paragraph()
    p.paragraph_format.keep_together = False
    if bold_lead and text.startswith(bold_lead):
        set_font(p.add_run(bold_lead), bold=True)
        set_font(p.add_run(text[len(bold_lead):]))
    else:
        set_font(p.add_run(text))
    return p


def add_bullets(doc, items: list[str]):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.left_indent = Mm(7)
        p.paragraph_format.first_line_indent = Mm(-3.5)
        p.paragraph_format.space_after = Pt(3)
        for r in p.runs:
            set_font(r)
        if not p.runs:
            set_font(p.add_run(item))
        else:
            p.runs[0].text = item


def add_callout(doc, title: str, text: str, kind="info"):
    fill, accent = (PALE_BLUE, NAVY)
    if kind == "risk":
        fill, accent = (PALE_RED, RED)
    elif kind == "positive":
        fill, accent = (PALE_GREEN, GREEN)
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    cell = table.cell(0, 0)
    set_cell_shading(cell, fill)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    set_font(p.add_run(title + ": "), "Arial", 9.5, bold=True, color=accent)
    set_font(p.add_run(text), "Arial", 9.5, color=BLACK)
    set_table_fixed(table, [CONTENT_MM])
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_caption(doc, text: str):
    p = doc.add_paragraph(text, style="Caption")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = False
    return p


def add_figure(doc, relative_path: str, caption: str, width_mm=156):
    path = DOMAIN / relative_path
    if not path.exists():
        add_callout(doc, "Figure unavailable", f"Expected repository image was not found: {relative_path}", "risk")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Mm(width_mm))
    add_caption(doc, caption)


def chapter(doc, number: int, title: str):
    add_heading(doc, f"{number}. {title}", 1)


def set_bidi(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    bidi = p_pr.find(qn("w:bidi"))
    if bidi is None:
        bidi = OxmlElement("w:bidi")
        p_pr.append(bidi)
    bidi.set(qn("w:val"), "1")
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in paragraph.runs:
        r_pr = run._r.get_or_add_rPr()
        rtl = OxmlElement("w:rtl")
        rtl.set(qn("w:val"), "1")
        r_pr.append(rtl)


def build() -> Path:
    doc = Document()
    styles = doc.styles
    normal = styles["Normal"]
    set_style_font(normal, "Times New Roman", 11.5)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15

    set_style_font(styles["Title"], "Arial", 28, True, NAVY)
    styles["Title"].paragraph_format.space_after = Pt(8)
    set_style_font(styles["Subtitle"], "Arial", 14, False, GRAY)
    for name, size, before, after, color in (
        ("Heading 1", 16, 16, 8, NAVY),
        ("Heading 2", 13, 12, 6, BLUE),
        ("Heading 3", 11.5, 8, 4, NAVY),
    ):
        set_style_font(styles[name], "Arial", size, True, color)
        styles[name].paragraph_format.space_before = Pt(before)
        styles[name].paragraph_format.space_after = Pt(after)
        styles[name].paragraph_format.keep_with_next = True
    set_style_font(styles["Caption"], "Arial", 9, False, GRAY)
    styles["Caption"].font.italic = True
    styles["Caption"].paragraph_format.space_before = Pt(3)
    styles["Caption"].paragraph_format.space_after = Pt(8)

    styles["List Bullet"].paragraph_format.line_spacing = 1.15
    styles["List Bullet"].paragraph_format.space_after = Pt(3)

    settings = doc.settings._element
    update_fields = settings.find(qn("w:updateFields"))
    if update_fields is None:
        update_fields = OxmlElement("w:updateFields")
        settings.append(update_fields)
    update_fields.set(qn("w:val"), "true")

    cover = doc.sections[0]
    configure_section(cover, "lowerRoman", 1, first_page=True)
    cover.first_page_header.paragraphs[0].text = ""
    cover.first_page_footer.paragraphs[0].text = ""

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(32)
    set_font(p.add_run("MILITARY TECHNICAL COLLEGE"), "Arial", 15, bold=True, color=NAVY)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run("Department of Computers Engineering and AI"), "Arial", 12, bold=True, color=GRAY)
    doc.add_paragraph().paragraph_format.space_after = Pt(36)
    p = doc.add_paragraph(style="Title")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("MarketPulse")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run("INSTACART CUSTOMER & MERCHANDISING ANALYTICS"), "Arial", 18, bold=True, color=ORANGE)
    p = doc.add_paragraph(style="Subtitle")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Final Domain Documentation")
    doc.add_paragraph().paragraph_format.space_after = Pt(30)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run("DOMAIN TEAM"), "Arial", 10, bold=True, color=GRAY)
    for member in ("Saeed Saad Abdo Saeed", "Ahmad Khaled Alfky"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(3)
        set_font(p.add_run(member), "Arial", 12, bold=True, color=NAVY)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    set_font(p.add_run("Professional Diploma in Applied AI and Data Analytics"), "Arial", 11, color=GRAY)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(28)
    set_font(p.add_run("Cairo 2026"), "Arial", 12, bold=True, color=NAVY)
    doc.add_page_break()

    add_heading(doc, "Approval / Title Page", 1)
    add_body(doc, "MarketPulse - Instacart Customer & Merchandising Analytics")
    add_body(doc, "Final Domain Documentation")
    add_body(doc, "Prepared by Saeed Saad Abdo Saeed and Ahmad Khaled Alfky as one coordinated Instacart domain workstream.")
    add_body(doc, "Submitted in partial fulfillment of the requirements for the Professional Diploma in Applied AI and Data Analytics.")
    add_callout(doc, "Verification required", "Supervisor rank, name, affiliation, institutional approval signatures, and final submission date were not present in the approved repository evidence and must be completed by the project team before submission.", "risk")

    add_heading(doc, "Abstract", 1)
    add_body(doc, "This report documents the Instacart Customer and Merchandising Analytics domain within MarketPulse. The work uses an anonymized public grocery-order dataset and follows a CRISP-DM sequence from business understanding through data preparation, exploratory analysis, statistical analysis, experimental machine-learning and recommendation research, and a local demonstration application. Verified prepared artifacts describe 3,421,083 orders from 206,209 customers, 49,688 catalog products, 134 aisles, 21 departments, and 33,819,106 line items. Descriptive evidence shows a 59.01% overall reorder rate, a median basket of eight items, a median inter-order interval of seven days, and strong concentration in produce and dairy-and-eggs. Statistical work reports twelve pre-defined hypotheses as significant after false-discovery-rate control, while effect-size review shows that several time-of-day basket differences are statistically detectable but operationally small. Product-affinity analysis identified 377 stable, supported rules within a deliberately bounded top-200-product universe, and the leakage-free history baseline materially outperformed global popularity for next-order retrieval. Later machine-learning and hybrid-recommendation artifacts exist, but their reported performance is not treated as validated because candidate construction incorporated future positives. The deployed codebase is therefore described as a local partial prototype rather than a live production system. Enterprise BI, semantic-model, DAX, and dashboard content remain reserved. The resulting evidence supports cautious decisions around reorder convenience, staple-product availability, department-aware merchandising, and controlled testing of complementary-product discovery without claiming financial or causal impact.")

    add_heading(doc, "Acknowledgments", 1)
    add_body(doc, "The domain team acknowledges the Military Technical College, the Professional Diploma programme, and the MarketPulse project governance framework. Detailed individual contributions are intentionally not assigned because no approved responsibility record was available.")

    add_heading(doc, "Table of Contents", 1)
    p = doc.add_paragraph()
    add_field(p, 'TOC \\o "1-3" \\h \\z \\u', "Right-click and update the table of contents in Word")
    doc.add_page_break()

    add_heading(doc, "List of Figures", 1)
    figures = [
        "Figure 1. Conceptual Instacart data relationships.",
        "Figure 2. Top purchased products in the observed line-item data.",
        "Figure 3. Order volume by hour and day of week.",
        "Figure 4. Reorder rate by department.",
        "Figure 5. Customer order-frequency and interval distributions.",
        "Figure 6. Basket-size distribution.",
        "Figure 7. Department contribution to line-item activity.",
        "Figure 8. Statistical hypothesis-test effect sizes.",
        "Figure 9. Robust product-affinity rules.",
        "Figure 10. Leakage-free recommendation baseline metrics.",
        "Figure 11. Local shopper interface - returning shopper reorder surface.",
        "Figure 12. Local shopper interface - new shopper starter basket.",
        "Figure 13. Local shopper interface - returning shopper variation.",
    ]
    add_bullets(doc, figures)
    add_heading(doc, "List of Tables", 1)
    add_bullets(doc, [
        "Table 1. Document control and evidence status.", "Table 2. Business objectives and decision support.",
        "Table 3. Dataset inventory and analytical grain.", "Table 4. Data-quality and reproducibility assessment.",
        "Table 5. Verified descriptive measures.", "Table 6. Statistical evidence summary.",
        "Table 7. Machine-learning audit disposition.", "Table 8. Recommendation-system audit disposition.",
        "Table 9. Deployment evidence and boundary.", "Table 10. Integrated findings and decisions.",
        "Table 11. Evidence-traceable recommendations.", "Table 12. Limitations and consequences.",
        "Table 13. Technology evidence.", "Table 14. Phase-to-document traceability.",
        "Table 15. Graduation-readiness audit.", "Table 16. Unified presentation handoff.",
    ])
    doc.add_page_break()
    add_heading(doc, "Nomenclature", 1)
    add_table(doc, ["Term", "Definition"], [
        ["ALS", "Alternating Least Squares collaborative-filtering method"],
        ["API", "Application Programming Interface"],
        ["CRISP-DM", "Cross-Industry Standard Process for Data Mining"],
        ["EDA", "Exploratory Data Analysis"],
        ["FDR", "False Discovery Rate"],
        ["HGB", "Histogram-based Gradient Boosting"],
        ["HitRate@K", "Share of evaluated users with at least one relevant item in the top K"],
        ["NDCG@K", "Normalized Discounted Cumulative Gain at rank K"],
        ["Phase 07 BI", "Reserved MarketPulse enterprise BI workstream; distinct from repository recommendation folder 07"],
    ], [35, 135])

    body = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_section(body, "decimal", 1, first_page=False)

    chapter(doc, 1, "Front Matter")
    add_body(doc, "The preceding pages establish institutional identity, authorship, abstract, navigation, and terminology. This document is the single consolidated Instacart domain report. It does not create separate phase reports and does not assign unsupported individual responsibilities.")
    add_table(doc, ["Control", "Final-report treatment"], [
        ["Evidence authority", "Repository governance, executed notebooks, prepared metadata, saved charts, JSON artifacts, application code, and tests"],
        ["Verified analytical core", "Prepared data, descriptive analysis, statistical analysis, affinity rules, and non-ML recommendation baselines"],
        ["Restricted claims", "Machine-learning and hybrid recommendation scores are historical outputs pending leakage-free rebuild"],
        ["Deployment boundary", "Local partial prototype; no verified live publication or production impact"],
        ["Enterprise BI", "Reserved exactly; no Instacart SQL, DAX, PBIX, semantic model, or dashboard evidence found"],
        ["Human completion", "Supervisor details, approvals, refreshed Word fields, and final language review"],
    ], [48, 122])

    chapter(doc, 2, "Introduction")
    add_body(doc, "MarketPulse treats Instacart as an independent analytics engagement focused on customer ordering behavior, product replenishment, basket composition, and merchandising evidence. The domain is not mixed with the Olist or Amazon engagements. Its technical work is translated here into a decision-oriented narrative rather than reproduced as notebook chapter names.")
    add_body(doc, "The report follows the sequence Business Question -> Dataset -> Transformation -> Analysis -> Evidence -> Finding -> Decision -> Recommendation. Observed facts, statistical associations, model outputs, interpretations, and recommendations are labelled by their evidential role. This prevents descriptive patterns from being presented as causal or financial outcomes.")

    chapter(doc, 3, "Instacart Business Problem, Objectives & Scope")
    add_heading(doc, "3.1 Business problem", 2)
    add_body(doc, "Online grocery baskets combine habitual replenishment with occasional discovery. A retailer or marketplace must decide which products to surface for easy reordering, which complementary items merit controlled cross-sell tests, and how customer cadence and department behavior can guide merchandising. The available dataset supports behavioral decisions but contains no price, margin, inventory, delivery, substitution, campaign, demographic, rating, or satisfaction data.")
    add_heading(doc, "3.2 Objectives and supported decisions", 2)
    add_table(doc, ["Objective", "Supported decision", "Evidence boundary"], [
        ["Describe demand and assortment concentration", "Prioritize analysis and merchandising attention", "Line-item counts are not revenue"],
        ["Measure reorder behavior", "Design reorder-convenience surfaces", "Reorder flag is behavioral history, not retention causality"],
        ["Characterize cadence and basket size", "Time controlled reminders and basket-building tests", "Order timestamps are anonymized and historical"],
        ["Assess product affinity", "Select complementary pairs for experiments", "Association is not causation; top-200 universe"],
        ["Establish baselines", "Define a performance floor for future models", "Single next-order offline evaluation"],
        ["Audit ML and recommendation artifacts", "Determine what can enter final claims", "Invalid candidate construction blocks performance claims"],
    ], [52, 61, 57])
    add_heading(doc, "3.3 Exclusions", 2)
    add_bullets(doc, [
        "No revenue, profit, ROI, price-elasticity, or promotion-uplift claim.",
        "No causal claim from correlations, group differences, or affinity rules.",
        "No demographic segmentation or re-identification.",
        "No live-deployment, realized-impact, or production-SLA claim.",
        "No Instacart enterprise BI, DAX, semantic-model, or dashboard claim.",
    ])

    chapter(doc, 4, "Instacart Domain Overview")
    add_body(doc, "The analytical model joins order headers to product-level basket lines, then enriches products with aisle and department taxonomy. An order belongs to one anonymized user and has an order sequence number, day-of-week code, hour-of-day value, evaluation-set label, and—except for the first order—days since the prior order. Each line item records product, add-to-cart position, and whether the product had been ordered previously.")
    add_figure(doc, "01_business_understanding/fig_01_01_data_relationships.png", "Figure 1. Conceptual Instacart data relationships. Source: Phase 01 repository artifact.", 146)
    add_callout(doc, "Interpretive boundary", "The conceptual order-products relationship combines the prior and train line-item tables for explanation. The physical files remain separate and retain temporal semantics.")

    chapter(doc, 5, "Data Sources & Data Understanding")
    add_heading(doc, "5.1 Verified prepared inventory", 2)
    add_table(doc, ["Prepared table", "Grain", "Rows", "Primary use"], [
        ["prepared_orders.parquet", "One row per order", "3,421,083", "Customer sequence and timing"],
        ["prepared_products.parquet", "One row per product", "49,688", "Catalog and taxonomy joins"],
        ["prepared_aisles.parquet", "One row per aisle", "134", "Aisle naming"],
        ["prepared_departments.parquet", "One row per department", "21", "Department naming"],
        ["prepared_order_products_prior.parquet", "One row per historical order-product", "32,434,489", "Behavioral history"],
        ["prepared_order_products_train.parquet", "One row per held-out train order-product", "1,384,617", "Next-order evaluation target"],
        ["prepared_order_products_all.parquet", "Prior and train line items with source", "33,819,106", "Descriptive analysis"],
    ], [47, 42, 28, 53])
    add_heading(doc, "5.2 Current raw-source constraint", 2)
    add_callout(doc, "Critical reproducibility issue", "The current raw folder contains only order_products__prior.csv, while the notebooks claim six raw CSV sources. Prepared Parquet evidence can support this report, but a clean end-to-end rebuild of Phases 01-03 is blocked until the complete raw inventory is restored and checksummed.", "risk")
    add_heading(doc, "5.3 Data limitations", 2)
    add_body(doc, "The data is an anonymized 2017 snapshot. It contains behavioral transaction structure but not commercial outcomes. The repository's current prepared datasets support analysis, yet cached notebook outputs reference an earlier absolute path, which must be replaced with repository-relative paths during the reproducibility rebuild.")

    chapter(doc, 6, "Data Preparation & Data Quality")
    add_body(doc, "Phase 03 produced seven Parquet tables with normalized types, preserved row counts, taxonomy joins, and explicit prior/train source handling. The 206,209 missing values in days_since_prior_order align with each customer's first recorded order and are structurally expected rather than arbitrary missingness.")
    add_table(doc, ["Control", "Observed evidence", "Disposition"], [
        ["Row preservation", "Prepared counts match cached Phase 03 expectations", "Pass for existing prepared artifacts"],
        ["Temporal separation", "Prior is behavioral history; train is the next-order target", "Use for leakage-free descriptive baselines"],
        ["Referential integrity", "Phase notebooks report key and orphan checks", "Requires clean rerun after raw restoration"],
        ["Missingness", "First-order interval missingness equals 206,209 users", "Expected by design"],
        ["Storage", "Seven Parquet outputs with schemas and metadata", "Usable analytical evidence"],
        ["Lineage reproducibility", "Five raw files absent; cached external absolute path", "Critical rebuild gate"],
    ], [44, 78, 48])
    add_heading(doc, "6.1 Reproducible preparation requirement", 2)
    add_bullets(doc, [
        "Restore and checksum all six source CSV files.",
        "Replace absolute paths with repository-relative configuration.",
        "Rerun Phase 01-03 notebooks in a clean environment.",
        "Reconcile row counts, schemas, missingness, and key constraints against the present Parquet outputs.",
        "Record dependency versions and archive a clean-run validation log.",
    ])

    chapter(doc, 7, "Exploratory Data Analysis")
    add_body(doc, "The verified descriptive core answers twelve approved business questions using the prepared data. The analysis separates volume from reorder behavior, applies minimum-support thresholds to rankings, and uses bounded samples for affinity analysis.")
    add_figure(doc, "04_exploratory_data_analysis/charts/04_top15_products.png", "Figure 2. Top purchased products in the observed line-item data. Source: Phase 04.", 154)
    add_body(doc, "Observed fact: the catalog contains 49,688 products and 49,685 appear in purchases. The top 100 products account for 23.1% of line items, while the median product appears only 63 times. Interpretation: demand has a meaningful core and a very long tail. Business implication: popularity can support cold start, but a popularity-only experience would overlook most of the assortment. Limitation: line-item frequency is not revenue, margin, or availability.")

    chapter(doc, 8, "Customer, Order, Product & Basket Analysis")
    add_heading(doc, "8.1 Verified descriptive measures", 2)
    add_table(doc, ["Measure", "Verified value", "Interpretation boundary"], [
        ["Orders", "3,421,083", "Recorded order headers, not market demand"],
        ["Customers", "206,209", "Anonymous identifiers, no demographic profile"],
        ["All line items", "33,819,106", "Prior plus train; no monetary value"],
        ["Overall reorder rate", "59.01%", "Share of line items flagged reordered"],
        ["Median basket", "8 items", "Mean 10.11; maximum 145"],
        ["Orders per customer", "Median 10; mean 16.59", "Observed history depth varies widely"],
        ["Median interval", "7 days", "First orders have no prior interval"],
        ["Top-100 line-item share", "23.1%", "Concentration of activity, not sales value"],
    ], [54, 38, 78])
    add_figure(doc, "04_exploratory_data_analysis/charts/04_basket_distribution.png", "Figure 6. Basket-size distribution. Source: Phase 04.", 150)
    add_body(doc, "Most baskets are materially smaller than the maximum, with a median of eight items and an interquartile range of five to fourteen. This distribution supports compact top-K recommendation surfaces and basket-building experiments, but it does not specify an optimal recommendation count without online testing.")
    add_figure(doc, "04_exploratory_data_analysis/charts/04_department_share.png", "Figure 7. Department contribution to line-item activity. Source: Phase 04.", 150)
    add_body(doc, "Produce contributes 29.24% of line items, dairy and eggs 16.65%, snacks 8.89%, and beverages 8.29%. These are activity shares—not revenue shares—and should guide behavioral prioritization only.")

    chapter(doc, 9, "Behavioral, Temporal & Segmentation Analysis")
    add_heading(doc, "9.1 Temporal behavior", 2)
    add_figure(doc, "04_exploratory_data_analysis/charts/04_orders_hour_dow.png", "Figure 3. Order volume by hour and day of week. Source: Phase 04.", 158)
    add_body(doc, "The highest recorded order count occurs at 10:00 (288,418 orders), while the highest day code is Sunday (600,905 orders). The 10:00-16:00 window contains 57.4% of orders. These patterns can inform scheduling hypotheses, but the dataset does not establish timezone, service capacity, or causal response to interventions.")
    add_heading(doc, "9.2 Customer cadence", 2)
    add_figure(doc, "04_exploratory_data_analysis/charts/04_customer_freq_intervals.png", "Figure 5. Customer order-frequency and interval distributions. Source: Phase 04.", 158)
    add_body(doc, "The median customer has ten orders. The median inter-order interval is seven days; 50.4% of non-first-order intervals are at most seven days and 73.3% are at most fourteen days. This provides evidence for testing cadence-aware reminders, not for assuming that reminders will cause purchases.")
    add_heading(doc, "9.3 Segmentation treatment", 2)
    add_body(doc, "No demographic or algorithmic customer segmentation is presented as a validated deliverable. Descriptive groupings by history depth, order cadence, basket size, and reorder behavior may be used for audit and experiment design because they are directly supported by observed fields. Any named commercial personas would require separate governance and validation.")
    add_heading(doc, "9.4 Department reorder behavior", 2)
    add_figure(doc, "04_exploratory_data_analysis/charts/04_reorder_department.png", "Figure 4. Reorder rate by department. Source: Phase 04.", 150)
    add_body(doc, "Dairy and eggs (67.0%), beverages (65.4%), and produce (65.1%) exceed the 59.0% overall rate. Personal care (32.2%) and pantry (34.7%) are lower. These differences support department-aware ranking and merchandising hypotheses; they do not demonstrate category profitability or customer retention effects.")

    chapter(doc, 10, "Statistical Analysis")
    add_body(doc, "Phase 05 formalizes Phase 04 patterns using pre-defined tests, false-discovery-rate correction, effect sizes, stability checks, and transparent non-ML baselines. Statistical significance is interpreted together with practical magnitude.")
    add_figure(doc, "05_advanced_analytics/charts/05_hypothesis_effects.png", "Figure 8. Statistical hypothesis-test effect sizes. Source: Phase 05.", 150)
    add_table(doc, ["Evidence", "Result", "Responsible interpretation"], [
        ["Twelve approved hypotheses", "All rejected at FDR < 0.05", "Significance does not imply equal practical importance"],
        ["Basket size vs hour", "Spearman rho 0.0006; p = 0.9057", "No useful monotonic association in sampled analysis"],
        ["Basket size vs day", "Spearman rho -0.0416", "Statistically detectable but weak relationship"],
        ["Basket size vs prior interval", "Spearman rho 0.0954", "Small positive association"],
        ["Order interval vs order number", "Spearman rho -0.3935", "Moderate association: intervals tend to shorten with history"],
        ["Cart position vs reordered", "Point-biserial -0.1347", "Reordered items tend to appear earlier; association only"],
        ["Volume vs reorder rate", "Spearman rho 0.3100", "Popularity and loyalty overlap but are not equivalent"],
    ], [52, 48, 70])
    add_heading(doc, "10.1 Affinity analysis", 2)
    add_figure(doc, "05_advanced_analytics/charts/05_affinity_rules.png", "Figure 9. Robust product-affinity rules. Source: Phase 05.", 150)
    add_body(doc, "Within a fixed-seed sample and a top-200-product universe covering 30.6% of line items, 377 rules met support of at least 0.3%, lift above one, FDR significance, and split-half stability. Examples include related Greek-yogurt variants with lift near 37, sparkling-water variants with lift around 9-14, and produce/herb complements with lift around 4-5. These are candidates for controlled placement or discovery tests, not causal cross-sell effects.")
    add_heading(doc, "10.2 Leakage-free recommendation baselines", 2)
    add_figure(doc, "05_advanced_analytics/charts/05_rec_metrics.png", "Figure 10. Leakage-free recommendation baseline metrics. Source: Phase 05.", 150)
    add_table(doc, ["Baseline", "Precision@10", "Recall@10", "NDCG@10", "HitRate@10"], [
        ["Global popularity", "0.0725", "0.0698", "0.0979", "0.4584"],
        ["Customer history reorder", "0.2748", "0.3185", "0.3870", "0.8467"],
        ["Affinity complement", "0.0334", "0.0205", "0.0350", "0.1852"],
    ], [54, 29, 29, 29, 29])
    add_body(doc, "The prior-only history baseline is the strongest validated simple next-order signal. Affinity performs poorly as a standalone next-order method and is better treated as a discovery layer. These offline results define a defensible floor for a rebuilt model; they do not prove online business impact.")

    chapter(doc, 11, "Machine Learning / Predictive Analytics")
    add_callout(doc, "Status - requires rebuild", "Logistic-regression and histogram-gradient-boosting artifacts, JSON reports, model cards, and charts exist. Their reported ranking and classification scores are historical outputs only because future train positives were unioned into the candidate set used for fitting/evaluation. This creates oracle candidate recall and invalidates deployment-quality performance claims.", "risk")
    add_table(doc, ["Audit area", "Observed evidence", "Required resolution", "Priority"], [
        ["Target", "Next-order product label", "Retain after prior-only candidate rebuild", "Critical"],
        ["Candidate generation", "Train positives added to candidates", "Generate candidates exclusively from information available before the target order", "Critical"],
        ["Metric reconciliation", "Notebook prose conflicts with p06_results.json", "Regenerate prose, tables, and charts from one results object", "Critical"],
        ["Validation", "Single user split; no governed k-fold evidence", "Add grouped cross-validation or approved documented alternative", "Critical"],
        ["Calibration", "Threshold 0.5 without calibration analysis", "Add reliability curve, Brier score, and decision threshold rationale", "Important"],
        ["Candidate recall", "No deployable retrieval recall", "Report recall@N and catalog coverage before ranking metrics", "Important"],
        ["Responsible use", "No cohort performance audit", "Evaluate history-depth, tenure, and basket-size cohorts", "Enhancement"],
    ], [38, 50, 58, 24])
    add_body(doc, "Consequently, this report does not reproduce the Phase 06 HGB, logistic-regression, ROC-AUC, PR-AUC, or ranking metrics as validated findings. They remain auditable historical artifacts and may be compared only after candidate leakage is removed and all outputs are reconciled.")

    chapter(doc, 12, "Recommendation / Decision-Support System")
    add_callout(doc, "Status - research prototype requiring rebuild", "ALS, Word2Vec item embeddings, a hybrid ranker, model cards, JSON reports, and charts exist. The repository design combines history, popularity, ALS, embeddings, and HGB signals, but candidate leakage blocks recommendation-quality claims and the serving adapter does not activate the full hybrid candidate stack.", "risk")
    add_table(doc, ["Element", "Repository evidence", "Final-report disposition"], [
        ["Business objective", "Reorder convenience plus unseen-product discovery", "Appropriate objective; online value unmeasured"],
        ["Unit", "User-product candidate ranked for next order", "Verified definition"],
        ["ALS", "Implicit ALS model, 32 factors", "Artifact exists; serving inactive"],
        ["Embeddings", "Word2Vec, 32 dimensions, sampled baskets", "Artifact exists; serving inactive"],
        ["Ranker", "HGB with behavioral, ALS, and similarity features", "Artifact exists; performance not validated"],
        ["Candidate construction", "History, popularity, ALS, and future positives", "Critical leakage; rebuild"],
        ["Coverage/diversity", "Promised but absent from result fields", "Must be added"],
        ["Cold start", "Popularity fallback in API", "Locally implemented; cohort effectiveness untested"],
    ], [42, 66, 62])
    add_heading(doc, "12.1 Valid decision-support boundary", 2)
    add_body(doc, "The validated Phase 05 baselines and affinity rules can support a transparent decision-support prototype: reorder candidates from prior history, cold-start popularity as a documented floor, and affinity pairs as a secondary discovery surface. A hybrid ML system must not be described as validated until the rebuild gates pass.")

    chapter(doc, 13, "Application / Deployment")
    add_body(doc, "The repository contains a FastAPI backend, Pydantic schemas, a dependency-free HTML/CSS/JavaScript frontend, basic API tests, Docker configuration, and Render configuration. This is evidence of a local demonstration implementation, not a verified live deployment.")
    add_table(doc, ["Component", "Verified implementation", "Boundary"], [
        ["API", "Health, model information, recommendation, customer/new-customer recommendation, and product search routes", "Local source and configuration"],
        ["Data service", "Prepared customer/product snapshots and popularity fallback", "Depends on local prepared artifacts"],
        ["Frontend", "Plain HTML, CSS, and JavaScript shopper interface", "Not React; no production telemetry"],
        ["Models", "Serialized ranker/ALS/embedding artifacts", "Full hybrid serving inactive; scores not validated"],
        ["Tests", "Three tests displayed as passed before a process timeout", "Do not call the suite clean until timeout is resolved"],
        ["Hosting", "Dockerfile and render.yaml exist", "No verified live publication"],
    ], [42, 78, 50])
    add_callout(doc, "Deployment statement", "The application may be described as a local partial prototype. It must not be described as production-ready, live, fully hybrid, or as having realized customer or financial impact.")
    add_heading(doc, "13.1 Local shopper-interface evidence", 2)
    add_body(doc, "The following local interface captures document the customer-facing recommendation surface. They demonstrate presentation and integration of the local API response only; they do not validate recommendation quality, customer outcomes, or a public deployment.")
    add_figure(doc, "Image/11.png", "Figure 11. Local shopper interface - returning shopper reorder surface. Source: supplied deployment screenshot.", 150)
    add_figure(doc, "Image/12.png", "Figure 12. Local shopper interface - new shopper starter basket. Source: supplied deployment screenshot.", 150)
    add_figure(doc, "Image/13.png", "Figure 13. Local shopper interface - returning shopper variation. Source: supplied deployment screenshot.", 150)

    chapter(doc, 14, "PHASE 07 — ENTERPRISE BI, SEMANTIC MODEL & DASHBOARD")
    add_callout(doc, "STATUS", "RESERVED — CONTENT TO BE ADDED AFTER PHASE 07 COMPLETION", "risk")
    for placeholder in [
        "[PHASE 07 CONTENT TO BE ADDED AFTER COMPLETION]",
        "[SEMANTIC MODEL — TO BE ADDED]",
        "[KPI / DAX DEFINITIONS — TO BE ADDED]",
        "[DASHBOARD PAGES — TO BE ADDED]",
        "[DASHBOARD SCREENSHOTS — TO BE ADDED]",
        "[BI VALIDATION — TO BE ADDED]",
        "[FINAL BI FINDINGS — TO BE ADDED]",
        "[BI RECOMMENDATIONS — TO BE ADDED]",
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.add_run(placeholder), "Arial", 10.5, bold=True, color=RED)
    add_body(doc, "Repository control: folder 07_recommendation_system belongs to the recommendation research described in Chapter 12. It is not the reserved enterprise BI Phase 07 chapter. No Instacart PBIX, DAX, SQL, semantic-model, dashboard, or BI-validation artifact was found.")

    chapter(doc, 15, "Integrated Instacart Findings")
    add_table(doc, ["Observed evidence", "Meaning", "Potential decision", "Limitation"], [
        ["59.01% of line items are reorders", "Habitual purchasing is substantial", "Prioritize reorder convenience", "Does not measure retention causality"],
        ["Median interval is seven days", "Weekly cadence is common", "Test cadence-aware reminders", "Historical snapshot; timezone and intervention absent"],
        ["Produce and dairy/eggs contribute 45.9% of line items", "Fresh staples dominate behavior", "Protect staple availability and navigation", "Activity share is not revenue share"],
        ["Top 100 products account for 23.1%", "A meaningful core coexists with a long tail", "Balance popularity and discovery", "No price, margin, or stock data"],
        ["History baseline HitRate@10 = 0.8467", "Prior behavior is a strong simple retrieval signal", "Use as transparent baseline", "Offline single-next-order evaluation"],
        ["377 robust bounded affinity rules", "Stable complements exist within the core universe", "Select pairs for controlled tests", "Top-200 sample; association only"],
        ["ML/RecSys candidate leakage", "Reported advanced-model scores are not deployable evidence", "Rebuild before selecting a model", "Historical artifacts remain auditable"],
    ], [45, 44, 44, 37])

    chapter(doc, 16, "Business Recommendations")
    add_table(doc, ["Priority", "Recommendation", "Evidence", "Measurement"], [
        ["High", "Use customer-history reorder ranking as the approved offline baseline and convenience surface.", "Phase 05 B2 HitRate@10 0.8467", "Offline ranking plus online add-to-basket and purchase outcomes"],
        ["High", "Protect visibility and operational availability of high-repeat staples, particularly produce and dairy/eggs.", "Line-item shares and department reorder rates", "Availability, substitution, repeat purchase; requires new operational data"],
        ["High", "Rebuild ML and hybrid candidate generation using prior-only signals before any model selection or deployment claim.", "Critical leakage audit", "Candidate recall, coverage, grouped validation, calibrated ranking metrics"],
        ["Medium", "Test cadence-aware reorder reminders around observed weekly behavior.", "Median interval seven days", "Randomized experiment with opt-out and incremental outcomes"],
        ["Medium", "Use stable affinity pairs as a secondary discovery or placement layer, not the primary recommender.", "377 robust rules; affinity baseline underperforms", "Exposure, add-to-basket, purchase, diversity, and cannibalization"],
        ["Medium", "Apply department-aware logic rather than one universal reorder policy.", "Department reorder rates range materially", "Cohort-level relevance and operational feasibility"],
        ["Important", "Restore raw sources and rerun Phases 01-03 with relative paths before submission.", "Raw inventory and cached-path contradiction", "Clean-run evidence and checksums"],
    ], [23, 72, 43, 32], font_size=8)
    add_callout(doc, "Recommendation control", "All recommendations use 'could support', 'may help', or 'test' language because no causal, financial, or online-impact evidence is available.")

    chapter(doc, 17, "Business Value")
    add_body(doc, "The verified work provides decision support rather than measured business impact. It can help prioritize reorder convenience, identify staple-oriented merchandising questions, establish transparent recommendation baselines, and select complementary-product hypotheses for controlled experiments. It also provides an audit trail that prevents invalid advanced-model scores from being promoted into executive claims.")
    add_bullets(doc, [
        "Customer convenience: history-based ranking could shorten the path to habitual products.",
        "Product discovery: stable affinity rules may help select complements for controlled exposure.",
        "Merchandising: department activity and reorder evidence can be used to prioritize analysis and availability questions.",
        "Model governance: leakage and metric-reconciliation findings prevent premature deployment decisions.",
        "Operational planning: time and cadence patterns provide hypotheses for staffing or messaging tests, subject to current operational data.",
    ])
    add_callout(doc, "No quantified impact", "The dataset contains no price, cost, margin, promotion, inventory, or experiment outcomes. Revenue, ROI, uplift, savings, and realized retention effects are therefore outside the report's evidence boundary.", "risk")

    chapter(doc, 18, "Limitations")
    add_table(doc, ["Category", "Limitation", "Consequence"], [
        ["Data", "2017 anonymized snapshot with no prices, costs, inventory, delivery, substitutions, campaigns, ratings, or demographics", "Behavioral conclusions cannot become commercial, operational, or causal claims"],
        ["Raw inventory", "Five of six claimed source CSVs absent", "Clean end-to-end rebuild is not currently proven"],
        ["Temporal", "Single observed historical sequence", "Generalization to current behavior is unknown"],
        ["Affinity", "Top-200 universe and 150,000-basket sampling", "Rare-product pairs are excluded; estimates are bounded"],
        ["Statistics", "Large samples make small effects significant", "Effect sizes and practical relevance must lead interpretation"],
        ["Baseline evaluation", "One next order per evaluated user", "Does not measure long-run engagement or novelty"],
        ["ML", "Future positives included in candidate construction", "Advanced performance scores are invalid for deployment claims"],
        ["Recommendation", "Coverage and diversity not reported; full hybrid serving inactive", "Quality and operational suitability remain unverified"],
        ["Deployment", "Local prototype; test process timeout; no live endpoint evidence", "No production-readiness or impact claim"],
        ["BI", "No Instacart semantic model, DAX, PBIX, SQL, or dashboard artifacts", "Chapter 14 must remain reserved"],
        ["Academic", "Supervisor/approval details and final institutional sign-off absent", "Human completion required before submission"],
    ], [30, 76, 64], font_size=8)

    chapter(doc, 19, "Future Work")
    add_heading(doc, "19.1 Critical completion work", 2)
    add_bullets(doc, [
        "Restore the complete raw source package, add checksums, and rerun the early phases with relative paths.",
        "Rebuild ML and recommendation candidates exclusively from prior information and separate retrieval from ranking evaluation.",
        "Reconcile every metric, narrative statement, table, and figure through a single versioned results object.",
        "Add grouped validation, candidate recall, coverage, diversity, calibration, cohort performance, and reproducibility evidence.",
        "Resolve the API test timeout and verify which serialized components are genuinely active in serving.",
    ])
    add_heading(doc, "19.2 Controlled enhancements", 2)
    add_bullets(doc, [
        "Connect current catalog availability and product metadata before operational use.",
        "Capture recommendation impressions, clicks, add-to-basket events, dismissals, and purchases with experiment assignment.",
        "Evaluate latency, freshness, drift, security, privacy, accessibility, and rollback controls.",
        "Complete the separate enterprise BI workstream only from approved semantic-model and dashboard evidence.",
    ])

    chapter(doc, 20, "Conclusion")
    add_body(doc, "The Instacart domain has a strong verified descriptive and statistical foundation. Its prepared data supports a coherent account of grocery ordering, basket composition, customer cadence, department-level reorder behavior, assortment concentration, stable product affinity, and transparent recommendation baselines. These findings can guide prioritization and controlled experiments without claiming causality or financial return.")
    add_body(doc, "The advanced machine-learning and hybrid-recommendation artifacts demonstrate implementation effort but are not valid evidence of model quality because future positives entered candidate construction. The application is a local partial prototype and enterprise BI remains reserved. Graduation readiness therefore depends on restoring reproducibility, rebuilding advanced evaluation, completing academic metadata, and preserving the evidence boundaries stated throughout this report.")

    chapter(doc, 21, "References")
    references = [
        "[1] MarketPulse, AGENTS.md: AI Operating Manual, repository governance record, 2026.",
        "[2] MarketPulse, PROJECT_CHARTER.md and PROJECT_CONTEXT.md, repository governance records, 2026.",
        "[3] Instacart Domain Team, 01_instacart_business_understanding.ipynb and Executive Report, repository technical record, 2026.",
        "[4] Instacart Domain Team, 02_instacart_data_understanding.ipynb and Executive Report, repository technical record, 2026.",
        "[5] Instacart Domain Team, 03_instacart_data_preparation.ipynb and prepared Parquet artifacts, repository technical record, 2026.",
        "[6] Instacart Domain Team, 04_instacart_exploratory_data_analysis.ipynb, chart audit, and Executive Report, repository technical record, 2026.",
        "[7] Instacart Domain Team, 05_instacart_advanced_analytics.ipynb and Executive Report, repository technical record, 2026.",
        "[8] Instacart Domain Team, Phase 06 machine-learning notebook, model card, JSON reports, and artifacts, repository historical technical evidence, 2026.",
        "[9] Instacart Domain Team, repository Phase 07 recommendation notebook, model card, JSON reports, and artifacts, repository historical technical evidence, 2026.",
        "[10] Instacart Domain Team, Phase 08 business-insights notebook and Executive Report, repository technical record subject to upstream controls, 2026.",
        "[11] Instacart Domain Team, 09_deployment source, README, tests, Dockerfile, and render.yaml, repository implementation evidence, 2026.",
        "[12] MarketPulse, MarketPulse Instacart Final Documentation Decomposition Specification, controlled implementation blueprint, 2026.",
    ]
    for ref in references:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Mm(7)
        p.paragraph_format.first_line_indent = Mm(-7)
        set_font(p.add_run(ref), size=10)
    add_callout(doc, "Reference completion", "Before institutional submission, the team should add the approved public-dataset license/source citation and any method/library citations required by the diploma template. No unverified bibliographic details are invented here.", "risk")

    chapter(doc, 22, "Appendix")
    add_heading(doc, "22.1 Technology evidence", 2)
    add_table(doc, ["Technology", "Purpose", "Evidence/status"], [
        ["Python / Jupyter", "Notebook analysis and reproducible technical record", "Verified notebooks"],
        ["pandas / NumPy", "Tabular and numerical analysis", "Verified imports"],
        ["PyArrow / Parquet", "Memory-aware processing and storage", "Verified files and imports"],
        ["Matplotlib", "Analytical visualizations", "Verified imports and PNG outputs"],
        ["SciPy", "Statistical testing and sparse operations", "Verified imports"],
        ["scikit-learn", "Experimental LR/HGB models and metrics", "Artifacts exist; performance claims blocked"],
        ["implicit / gensim", "ALS and Word2Vec research components", "Artifacts exist; full serving inactive"],
        ["FastAPI / Pydantic", "Local API and request validation", "Verified code"],
        ["HTML / CSS / JavaScript", "Local browser interface", "Verified; not React"],
        ["pytest", "Basic API contract tests", "Three tests displayed passed; timeout unresolved"],
        ["Docker / Render config", "Packaging and hosting preparation", "Files exist; no live deployment evidence"],
        ["Power BI / SQL / DAX", "Enterprise BI", "Not evidenced for Instacart; reserved"],
    ], [40, 66, 64], font_size=8)

    add_heading(doc, "22.2 Phase-to-document traceability", 2)
    add_table(doc, ["Phase", "Verified status", "Evidence", "Final chapter", "Gate"], [
        ["01 Business understanding", "Requires verification", "Notebook/PDF/ERD", "2-4", "Governance approval and clean path"],
        ["02 Data understanding", "Requires verification", "Notebook/PDF cached profile", "5", "Restore raw sources"],
        ["03 Data preparation", "Partially complete", "Seven Parquet tables", "6", "Clean rebuild"],
        ["04 EDA", "Usable evidence", "Notebook/PDF/11 charts", "7-9", "Rerun/caption review"],
        ["05 Statistical analysis", "Usable evidence", "Notebook/PDF/8 charts", "10", "Effect-family review"],
        ["06 ML", "Requires rebuild", "Models/JSON/model card/charts", "11", "Remove candidate leakage"],
        ["Repo 07 recommendation", "Requires rebuild", "ALS/embedding/ranker/JSON", "12", "Prior-only candidates; coverage/diversity"],
        ["08 Business insights", "Partially usable", "Notebook/PDF", "15-17", "Remove blocked upstream claims"],
        ["09 deployment", "Local partial prototype", "API/UI/tests/config", "13", "Resolve timeout and serving boundary"],
        ["Enterprise BI Phase 07", "Reserved", "No Instacart evidence", "14", "Populate only after completion"],
    ], [32, 36, 42, 25, 35], font_size=7.6)

    add_heading(doc, "22.3 Graduation-readiness audit", 2)
    audit_rows = [
        ["1 Business problem clarity", "Important", "Confirm human approval of final framing"],
        ["2 Objectives and scope", "Important", "Verify final traceability"],
        ["3 Data understanding", "Critical", "Restore five missing raw sources"],
        ["4 Data quality", "Important", "Complete clean rerun"],
        ["5 Data preparation", "Critical", "Prove end-to-end lineage"],
        ["6 Analytical validity", "Important", "Rerun and verify grains/denominators"],
        ["7 Statistical validity", "Important", "Review effect families and practical significance"],
        ["8 ML validity", "Critical", "Remove candidate leakage and revalidate"],
        ["9 Recommendation validity", "Critical", "Rebuild candidates; add coverage/diversity"],
        ["10 Deployment evidence", "Important", "Resolve timeout; verify active components"],
        ["11 Reproducibility", "Critical", "Relative paths, versions, checksums, clean run"],
        ["12 Visualization quality", "Important", "Block ML visuals; final human inspection"],
        ["13 Business interpretation", "Important", "Keep evidence-type labels"],
        ["14 Recommendations", "Important", "Retain conservative, measurable wording"],
        ["15 Limitations", "Pass with review", "Keep critical limitations next to claims"],
        ["16 References", "Important", "Complete public source/license citations"],
        ["17 Appendix", "Pass with review", "Attach final run evidence"],
        ["18 Academic formatting", "Important", "Complete supervisor/approval data and update fields"],
        ["19 Phase traceability", "Pass with review", "Recheck after rebuild"],
        ["20 Phase 07 reservation", "Pass", "Keep placeholders unchanged"],
        ["21 Presentation readiness", "Critical", "Exclude blocked ML/RecSys/BI claims"],
    ]
    add_table(doc, ["Gate", "Classification", "Required evidence/action"], audit_rows, [65, 35, 70], font_size=7.8)

    add_heading(doc, "22.4 Unified MarketPulse presentation handoff", 2)
    add_table(doc, ["Story element", "Eligible message", "Eligibility"], [
        ["Business problem", "Habitual grocery baskets require reorder convenience and relevant discovery", "Eligible"],
        ["Data", "Orders, line items, products, aisles, departments; no monetary fields", "Eligible with raw-source caveat"],
        ["Behavior", "59.01% reorder rate; median basket eight; median interval seven days", "Eligible"],
        ["Merchandising", "Produce/dairy concentration and department reorder differences", "Eligible as behavioral evidence"],
        ["Statistics", "FDR-controlled results with effect-size qualification", "Eligible"],
        ["Baselines", "History materially outperforms popularity offline", "Eligible with offline limitation"],
        ["ML / hybrid", "Implementation exists but quality claims require rebuild", "Audit-only; no score slide"],
        ["Deployment", "Local partial prototype", "Eligible with exact boundary"],
        ["Enterprise BI", "Reserved", "Not eligible until completed"],
        ["Contribution", "Evidence-led customer and merchandising decision support", "Eligible without impact quantification"],
    ], [38, 91, 41], font_size=8)

    chapter(doc, 23, "Arabic Abstract")
    arabic_paras = [
        "يوثق هذا التقرير مجال تحليلات عملاء ومنتجات إنستاكارت ضمن مشروع ماركت بالس، ويجمع مراحل فهم الأعمال وفهم البيانات وإعدادها والتحليل الاستكشافي والتحليل الإحصائي ومراجعة نماذج التعلم الآلي ونظام التوصية وتطبيق العرض المحلي في وثيقة واحدة.",
        "تتضمن البيانات المجهزة 3,421,083 طلباً تخص 206,209 مستخدماً مجهول الهوية، و49,688 منتجاً، و134 ممراً، و21 قسماً، و33,819,106 بنود شراء. أظهرت النتائج الوصفية أن نسبة إعادة الشراء بلغت 59.01%، وأن الوسيط لحجم السلة ثمانية منتجات، والوسيط للفاصل بين الطلبات سبعة أيام. كما تتركز نسبة كبيرة من النشاط في أقسام المنتجات الطازجة ومنتجات الألبان والبيض.",
        "أكد التحليل الإحصائي وجود أنماط سلوكية متعددة بعد تصحيح معدل الاكتشاف الخاطئ، مع ضرورة التمييز بين الدلالة الإحصائية والأهمية العملية. وحدد تحليل الارتباط بين المنتجات 377 قاعدة مستقرة ضمن نطاق مقيد لأكثر مئتي منتج نشاطاً. كما تفوق خط الأساس المعتمد على تاريخ مشتريات العميل على خط أساس الشعبية العامة في التقييم غير المتسرب زمنياً.",
        "توجد ملفات لنماذج تعلم آلي ونظام توصية هجين، إلا أن مقاييس أدائها لا تعتبر نتائج معتمدة لأن عملية إنشاء المرشحين تضمنت منتجات من الطلب المستقبلي المستخدم كهدف. لذلك يصف التقرير التطبيق باعتباره نموذجاً محلياً جزئياً، ويُبقي محتوى ذكاء الأعمال والنموذج الدلالي وDAX ولوحات المعلومات محجوزاً إلى حين اكتمال المرحلة والتحقق منها. تدعم النتائج الحالية قرارات حذرة تخص سهولة إعادة الطلب، وإتاحة المنتجات الأساسية، واختبار اقتراح المنتجات المكملة، من دون ادعاء أثر مالي أو سببي.",
    ]
    for text in arabic_paras:
        p = doc.add_paragraph()
        r = p.add_run(text)
        set_font(r, "Arial", 12)
        set_bidi(p)
    add_callout(doc, "Arabic review", "The Arabic abstract preserves verified numbers and evidence boundaries but requires final human language and institutional review before submission.", "risk")

    doc.add_page_break()
    chapter(doc, 24, "Arabic Cover")
    arabic_cover = [
        ("الكلية الفنية العسكرية", 18, True),
        ("قسم هندسة الحواسب والذكاء الاصطناعي", 15, True),
        ("ماركت بالس", 24, True),
        ("تحليلات عملاء ومنتجات إنستاكارت", 20, True),
        ("التوثيق النهائي للمجال", 16, False),
        ("إعداد", 14, True),
        ("Saeed Saad Abdo Saeed", 13, False),
        ("Ahmad Khaled Alfky", 13, False),
        ("للحصول على الدبلوم المهني في تحليل البيانات والذكاء الاصطناعي التطبيقي", 13, False),
        ("القاهرة 2026", 13, True),
    ]
    for text, size, bold in arabic_cover:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(9 if size < 20 else 16)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        set_font(r, "Arial", size, bold=bold, color=NAVY if size >= 18 else BLACK)
        set_bidi(p)
    add_callout(doc, "Verification required", "The Arabic project title, supervisor details, institutional wording, and approval requirements must be confirmed by the project team.", "risk")

    core = doc.core_properties
    core.title = "MarketPulse - Instacart Customer & Merchandising Analytics - Final Domain Documentation"
    core.subject = "Professional Diploma in Applied AI and Data Analytics"
    core.author = "Saeed Saad Abdo Saeed; Ahmad Khaled Alfky"
    core.keywords = "MarketPulse, Instacart, customer analytics, merchandising, recommendation audit"
    core.comments = "Built from verified repository evidence; advanced ML/RecSys claims controlled pending rebuild."

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(build())
