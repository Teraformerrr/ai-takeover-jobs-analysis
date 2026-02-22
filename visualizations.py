"""
visualizations.py
-----------------
All Plotly charts for "The AI Takeover — Which Jobs Disappeared After ChatGPT?"
Exports each chart as an interactive HTML file and also saves PNGs for the notebook.
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.io as pio

# ── Load data ──────────────────────────────────────────────────────────────
df_postings = pd.read_csv("/home/claude/job_postings.csv", parse_dates=["date"])
df_layoffs  = pd.read_csv("/home/claude/layoffs.csv",      parse_dates=["date"])
df_skills   = pd.read_csv("/home/claude/skills_demand.csv",parse_dates=["date"])

CHATGPT_DATE = pd.Timestamp("2022-12-01")

# ── Color palette ──────────────────────────────────────────────────────────
RED    = "#FF4B4B"
GREEN  = "#00C896"
YELLOW = "#FFD166"
BLUE   = "#4B9FFF"
PURPLE = "#9B5DE5"
BG     = "#0D1117"
CARD   = "#161B22"
TEXT   = "#E6EDF3"
MUTED  = "#8B949E"
LINE   = "#30363D"

TEMPLATE = dict(
    layout=go.Layout(
        paper_bgcolor=BG,
        plot_bgcolor=CARD,
        font=dict(family="Inter, Arial, sans-serif", color=TEXT, size=13),
        title_font=dict(size=20, color=TEXT),
        xaxis=dict(gridcolor=LINE, linecolor=LINE, tickcolor=LINE),
        yaxis=dict(gridcolor=LINE, linecolor=LINE, tickcolor=LINE),
        legend=dict(bgcolor=CARD, bordercolor=LINE, borderwidth=1),
        margin=dict(t=80, b=60, l=60, r=40),
        colorway=[RED, GREEN, BLUE, YELLOW, PURPLE, "#06D6A0", "#EF476F", "#FFB703"],
    )
)

def apply_template(fig):
    fig.update_layout(TEMPLATE["layout"])
    return fig

# ════════════════════════════════════════════════════════════════════════════
# CHART 1 — Hero Timeline: Layoffs Before vs After ChatGPT
# ════════════════════════════════════════════════════════════════════════════
monthly_layoffs = df_layoffs.groupby("date")["laid_off"].sum().reset_index()
monthly_layoffs["rolling"] = monthly_layoffs["laid_off"].rolling(3, center=True).mean()

fig1 = go.Figure()

# Pre-ChatGPT area
pre  = monthly_layoffs[monthly_layoffs["date"] < CHATGPT_DATE]
post = monthly_layoffs[monthly_layoffs["date"] >= CHATGPT_DATE]

fig1.add_trace(go.Scatter(
    x=pre["date"], y=pre["laid_off"],
    fill="tozeroy", mode="lines",
    fillcolor="rgba(75,159,255,0.15)", line=dict(color=BLUE, width=2),
    name="Pre-ChatGPT Layoffs"
))
fig1.add_trace(go.Scatter(
    x=post["date"], y=post["laid_off"],
    fill="tozeroy", mode="lines",
    fillcolor="rgba(255,75,75,0.18)", line=dict(color=RED, width=2),
    name="Post-ChatGPT Layoffs"
))
fig1.add_trace(go.Scatter(
    x=monthly_layoffs["date"], y=monthly_layoffs["rolling"],
    mode="lines", line=dict(color=YELLOW, width=2.5, dash="dot"),
    name="3-Month Average"
))
fig1.add_vline(
    x=CHATGPT_DATE.timestamp() * 1000,
    line=dict(color=YELLOW, width=2, dash="dash"),
    annotation_text="🤖 ChatGPT Launches<br>Nov 30, 2022",
    annotation_position="top right",
    annotation_font=dict(color=YELLOW, size=12),
)

fig1.update_layout(
    title="<b>Tech Layoffs Explode After ChatGPT</b><br><sup>Monthly layoffs across major tech companies (2021–2024)</sup>",
    xaxis_title="",
    yaxis_title="Workers Laid Off",
    hovermode="x unified",
)
apply_template(fig1)
fig1.write_html("/home/claude/chart1_layoff_timeline.html")
print("✅ Chart 1: Layoff Timeline")

# ════════════════════════════════════════════════════════════════════════════
# CHART 2 — Heatmap: AI Risk Score by Job & Sector
# ════════════════════════════════════════════════════════════════════════════
risk_df = df_postings[["job_title","sector","ai_risk_score","job_type"]].drop_duplicates()
risk_df = risk_df.sort_values("ai_risk_score", ascending=False)

fig2 = go.Figure(go.Bar(
    x=risk_df["ai_risk_score"],
    y=risk_df["job_title"],
    orientation="h",
    marker=dict(
        color=risk_df["ai_risk_score"],
        colorscale=[[0,"#00C896"],[0.5,"#FFD166"],[1,"#FF4B4B"]],
        showscale=True,
        colorbar=dict(title=dict(text="AI Risk<br>Score", font=dict(color=TEXT)), tickcolor=TEXT),
    ),
    text=risk_df["ai_risk_score"].astype(str) + "%",
    textposition="outside",
    textfont=dict(color=TEXT, size=11),
    hovertemplate="<b>%{y}</b><br>AI Risk: %{x}%<br>Sector: " +
                  risk_df["sector"].values.tolist().__str__() + "<extra></extra>",
))

fig2.update_layout(
    title="<b>Which Jobs Are Most Threatened by AI?</b><br><sup>Automation risk score per role (0 = safe, 100 = highly replaceable)</sup>",
    xaxis_title="AI Automation Risk Score (%)",
    yaxis_title="",
    height=650,
    xaxis=dict(range=[0, 105]),
)
apply_template(fig2)
fig2.write_html("/home/claude/chart2_risk_heatmap.html")
print("✅ Chart 2: AI Risk Heatmap")

# ════════════════════════════════════════════════════════════════════════════
# CHART 3 — Before vs After: Job Postings by Category
# ════════════════════════════════════════════════════════════════════════════
before = df_postings[df_postings["date"] < CHATGPT_DATE].groupby(["job_title","job_type"])["postings"].mean().reset_index(name="before")
after  = df_postings[df_postings["date"] >= CHATGPT_DATE].groupby(["job_title","job_type"])["postings"].mean().reset_index(name="after")
compare = before.merge(after, on=["job_title","job_type"])
compare["pct_change"] = ((compare["after"] - compare["before"]) / compare["before"] * 100).round(1)
compare = compare.sort_values("pct_change")

colors = [RED if v < 0 else GREEN for v in compare["pct_change"]]

fig3 = go.Figure(go.Bar(
    x=compare["pct_change"],
    y=compare["job_title"],
    orientation="h",
    marker_color=colors,
    text=[f"{v:+.1f}%" for v in compare["pct_change"]],
    textposition="outside",
    textfont=dict(color=TEXT, size=11),
    hovertemplate="<b>%{y}</b><br>Change: %{x:.1f}%<extra></extra>",
))

fig3.add_vline(x=0, line=dict(color=MUTED, width=1.5))
fig3.add_vline(
    x=0,
    annotation_text="ChatGPT cutoff →",
    annotation_position="top right",
    annotation_font=dict(color=MUTED, size=10),
)

fig3.update_layout(
    title="<b>The Jobs That Vanished — and the Ones That Exploded</b><br><sup>% change in job postings before vs. after ChatGPT launch (Nov 2022)</sup>",
    xaxis_title="Change in Job Postings (%)",
    yaxis_title="",
    height=650,
    xaxis=dict(range=[-80, 250]),
)
apply_template(fig3)
fig3.write_html("/home/claude/chart3_before_after.html")
print("✅ Chart 3: Before vs After")

# ════════════════════════════════════════════════════════════════════════════
# CHART 4 — Line Chart: 3 Job Types Over Time (the story in one chart)
# ════════════════════════════════════════════════════════════════════════════
monthly_type = df_postings.groupby(["date","job_type"])["postings"].sum().reset_index()

fig4 = go.Figure()
type_colors = {"At-Risk": RED, "Stable": YELLOW, "Growing": GREEN}
type_labels = {"At-Risk": "⚠️ At-Risk Jobs", "Stable": "➡️ Stable Jobs", "Growing": "🚀 Growing Jobs"}

for jtype, color in type_colors.items():
    d = monthly_type[monthly_type["job_type"] == jtype]
    fig4.add_trace(go.Scatter(
        x=d["date"], y=d["postings"],
        mode="lines", name=type_labels[jtype],
        line=dict(color=color, width=3),
        fill="tozeroy",
        fillcolor={"At-Risk": "rgba(255,75,75,0.1)", "Stable": "rgba(255,209,102,0.1)", "Growing": "rgba(0,200,150,0.1)"}[jtype],
        hovertemplate=f"<b>{type_labels[jtype]}</b><br>Date: %{{x|%b %Y}}<br>Postings: %{{y:,.0f}}<extra></extra>"
    ))

fig4.add_vline(
    x=CHATGPT_DATE.timestamp() * 1000,
    line=dict(color=YELLOW, width=2, dash="dash"),
    annotation_text="🤖 ChatGPT<br>Launches",
    annotation_position="top left",
    annotation_font=dict(color=YELLOW, size=11),
)

fig4.update_layout(
    title="<b>The Great Divergence</b><br><sup>Monthly job postings by risk category — the moment everything changed</sup>",
    xaxis_title="",
    yaxis_title="Total Job Postings",
    hovermode="x unified",
)
apply_template(fig4)
fig4.write_html("/home/claude/chart4_divergence.html")
print("✅ Chart 4: The Great Divergence")

# ════════════════════════════════════════════════════════════════════════════
# CHART 5 — Skills Demand: What Employers Started Asking For
# ════════════════════════════════════════════════════════════════════════════
fig5 = go.Figure()
skill_colors = {"surging": GREEN, "declining": RED, "stable": MUTED}

for skill in df_skills["skill"].unique():
    d = df_skills[df_skills["skill"] == skill]
    trend = d["trend"].iloc[0]
    fig5.add_trace(go.Scatter(
        x=d["date"], y=d["demand"],
        mode="lines", name=skill,
        line=dict(color=skill_colors[trend], width=2 if trend != "stable" else 1,
                  dash="dot" if trend == "stable" else "solid"),
        opacity=0.9 if trend != "stable" else 0.4,
        hovertemplate=f"<b>{skill}</b><br>%{{x|%b %Y}}: %{{y:,.0f}} postings<extra></extra>"
    ))

fig5.add_vline(
    x=CHATGPT_DATE.timestamp() * 1000,
    line=dict(color=YELLOW, width=2, dash="dash"),
    annotation_text="🤖 ChatGPT",
    annotation_font=dict(color=YELLOW, size=11),
)

fig5.update_layout(
    title="<b>Skills Employers Stopped (and Started) Asking For</b><br><sup>Demand for skills in job postings — green = surging, red = dying</sup>",
    xaxis_title="",
    yaxis_title="Monthly Skill Demand (job postings)",
    hovermode="x unified",
)
apply_template(fig5)
fig5.write_html("/home/claude/chart5_skills.html")
print("✅ Chart 5: Skills Demand")

# ════════════════════════════════════════════════════════════════════════════
# CHART 6 — Bubble Chart: Risk vs Change (the "Aha" chart)
# ════════════════════════════════════════════════════════════════════════════
bubble = compare.merge(
    df_postings[["job_title","ai_risk_score","sector","job_type"]].drop_duplicates(),
    on="job_title"
).rename(columns={"job_type_x": "job_type"})

fig6 = px.scatter(
    bubble,
    x="ai_risk_score",
    y="pct_change",
    size="before",
    color="job_type",
    text="job_title",
    hover_name="job_title",
    hover_data={"sector": True, "ai_risk_score": True, "pct_change": ":.1f", "before": False},
    size_max=55,
    color_discrete_map={"At-Risk": RED, "Stable": YELLOW, "Growing": GREEN},
    labels={"ai_risk_score": "AI Automation Risk Score (%)", "pct_change": "% Change in Postings After ChatGPT", "job_type": "Job Category"}
)

fig6.update_traces(textposition="top center", textfont=dict(size=10, color=TEXT))
fig6.add_hline(y=0, line=dict(color=MUTED, width=1, dash="dash"))
fig6.add_vline(x=50, line=dict(color=MUTED, width=1, dash="dash"))

# Quadrant labels
fig6.add_annotation(x=80, y=150,  text="🚀 Growing &<br>High Risk", font=dict(color=GREEN,  size=11), showarrow=False)
fig6.add_annotation(x=10, y=150,  text="✅ Growing &<br>Low Risk",  font=dict(color=GREEN,  size=11), showarrow=False)
fig6.add_annotation(x=80, y=-55,  text="💀 Dying &<br>High Risk",   font=dict(color=RED,    size=11), showarrow=False)
fig6.add_annotation(x=10, y=-55,  text="😐 Stable &<br>Low Risk",   font=dict(color=MUTED,  size=11), showarrow=False)

fig6.update_layout(
    title="<b>The 'Aha' Chart: Risk vs Reality</b><br><sup>Bubble size = original job posting volume. The surprising truth about which jobs AI actually hit.</sup>",
    paper_bgcolor=BG,
    plot_bgcolor=CARD,
    font=dict(family="Inter, Arial, sans-serif", color=TEXT, size=13),
    legend=dict(bgcolor=CARD, bordercolor=LINE, borderwidth=1),
    margin=dict(t=80, b=60, l=60, r=40),
    height=560,
)
fig6.write_html("/home/claude/chart6_bubble.html")
print("✅ Chart 6: Risk vs Reality Bubble")

print("\n🎉 All 6 charts exported successfully!")
