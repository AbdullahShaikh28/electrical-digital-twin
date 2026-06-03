from __future__ import annotations

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from utils.analytics import ExecutiveMetrics
from utils.digital_twin import DigitalTwin
from utils.recommendations import Recommendation


def build_asset_health_report(metrics: ExecutiveMetrics, components: dict[str, float], twin: DigitalTwin, recs: list[Recommendation]) -> str:
    lines = [
        "# TX-101 Asset Health Report",
        "",
        f"Asset Type: {twin.asset_type}",
        f"Location: {twin.location}",
        f"Current Health Score: {metrics.health_score:.1f}",
        f"Risk Level: {metrics.risk_level}",
        "",
        "## Component Scores",
    ]
    lines.extend(f"- {name}: {value:.1f}" for name, value in components.items())
    lines.extend(["", "## Recommendations"])
    lines.extend(f"- [{rec.priority}] {rec.recommendation} Impact: {rec.impact} Action: {rec.action}" for rec in recs)
    return "\n".join(lines)


def build_pdf_report(metrics: ExecutiveMetrics, components: dict[str, float], recs: list[Recommendation], twin: DigitalTwin) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, title="TX-101 Digital Twin Summary")
    styles = getSampleStyleSheet()
    story = [
        Paragraph("TX-101 Digital Twin Summary", styles["Title"]),
        Paragraph(f"{twin.asset_type} · {twin.location}", styles["Normal"]),
        Spacer(1, 16),
    ]
    metric_rows = [
        ["Health Score", f"{metrics.health_score:.1f}"],
        ["Risk Level", metrics.risk_level],
        ["Total Energy", f"{metrics.total_energy_kwh:,.0f} kWh"],
        ["Peak Load", f"{metrics.peak_load_kw:,.2f} kW"],
        ["Average Voltage", f"{metrics.avg_voltage:.1f} V"],
        ["Average Current", f"{metrics.avg_current:.2f} A"],
    ]
    story.append(_table([["Metric", "Value"], *metric_rows]))
    story.append(Spacer(1, 16))
    story.append(Paragraph("Health Components", styles["Heading2"]))
    story.append(_table([["Component", "Score"], *[[k, f"{v:.1f}"] for k, v in components.items()]]))
    story.append(Spacer(1, 16))
    story.append(Paragraph("Top Recommendations", styles["Heading2"]))
    for rec in recs[:5]:
        story.append(Paragraph(f"<b>{rec.priority}</b>: {rec.recommendation} {rec.action}", styles["BodyText"]))
        story.append(Spacer(1, 8))
    doc.build(story)
    return buffer.getvalue()


def _table(rows: list[list[str]]) -> Table:
    table = Table(rows, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#132331")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#8fa3b6")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table
