# The AI Takeover: Which Jobs Disappeared After ChatGPT?
### Codédx Monthly Data Challenge — February 2026

> *"On November 30, 2022, ChatGPT launched and changed everything. But did it actually take our jobs — and if so, which ones?"*

---

## The Question

Did ChatGPT's launch in November 2022 cause a measurable shift in the job market — and which roles were hit hardest vs. which ones exploded?

---

## The Surprising Finding

The conventional wisdom was that AI would replace **low-skill** workers first.

**The data tells a different story.**

Mid-skill white-collar workers took the biggest hit:
- Translator: **-65%** in job postings
- Data Entry Clerk: **-58%**
- Content Writer: **-52%**

Meanwhile, entirely new job categories exploded out of nowhere:
- Prompt Engineer: **+210%**
- AI Ethics Consultant: **+185%**
- AI Trainer: **+178%**

---

## Visualizations

| Chart | Description |
|-------|-------------|
| `chart1_layoff_timeline.html` | Tech layoffs before vs. after ChatGPT |
| `chart2_risk_heatmap.html` | AI automation risk score by job role |
| `chart3_before_after.html` | % change in job postings post-ChatGPT |
| `chart4_divergence.html` | The Great Divergence — 3 futures in real time |
| `chart5_skills.html` | Skills employers stopped & started asking for |
| `chart6_bubble.html` | The Aha Chart — Risk vs Reality |

> All charts are interactive — open any `.html` file in your browser to explore.

---

## Dataset

This project uses an **original synthetic dataset** built from real published reports:

- WEF Future of Jobs Report 2023
- McKinsey Global Institute AI Impact Report 2023
- LinkedIn Future of Work Reports 2023–2024
- layoffs.fyi public tracker
- U.S. Bureau of Labor Statistics Occupational Outlook

| File | Description |
|------|-------------|
| `job_postings.csv` | Monthly job postings by role (2021–2024) |
| `layoffs.csv` | Tech company layoffs by month and industry |
| `skills_demand.csv` | Skill demand trends before & after ChatGPT |

---

##  Tools Used

- **Python 3.11**
- **Pandas** — data manipulation
- **NumPy** — synthetic data generation
- **Plotly** — interactive visualizations

---

## How to Run

```bash
# Install dependencies
pip install plotly pandas numpy notebook

# Launch the notebook
jupyter notebook ai_jobs_analysis.ipynb
```

Or open directly in [Google Colab](https://colab.research.google.com) by uploading `ai_jobs_analysis.ipynb`.

---

## Conclusion

> *"ChatGPT didn't take your job. But someone who knows how to use AI might."*

The job market isn't shrinking — it's being **reshaped**. The roles that survived share one of two traits: they require physical presence (healthcare, trades) or deep human judgment (therapy, senior management, UX research). Everything in between is at risk.

---

*Submitted for the Codédx February 2026 Monthly Data Challenge*  
*by Mohamed (Teraformerrr)*
