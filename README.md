# 🎬 Netflix Content Intelligence

An exploratory and statistical analysis of Netflix's global content catalog (8,807 titles, 1925–2021), built to go beyond the standard "genres and countries" tutorial format.

![Content Growth](outputs/figures/01_content_growth.png)

## What makes this different

Most public Netflix EDA projects stop at `.value_counts()` and default matplotlib styling. This project adds:

- **A reusable `src/` package** — cleaning and styling logic live outside the notebook, not copy-pasted inline, so the same functions could power a dashboard or test suite.
- **A consistent, custom visual theme** — dark editorial palette with a single reserved accent color, applied identically across matplotlib *and* Plotly (see `src/styling.py`).
- **Two derived metrics you won't find in the typical version of this project:**
  - **Content Diversification Index** — Shannon entropy of each country's genre mix, tracked by year, to quantify how genre-diverse a market's catalog is (not just how big).
  - **Format Mix Shift** — the Movie vs. TV Show split over time, as an interactive stacked-area chart.
- **A standalone interactive dashboard** (`outputs/interactive/`) that renders outside Jupyter — link it directly from a resume or GitHub Pages.

## Analyses included

| # | Analysis | Type |
|---|----------|------|
| 1 | Content growth: titles added per year + YoY growth % | Dual-axis bar/line |
| 2 | Monthly seasonality of additions | Heatmap |
| 3 | Top 6 genres over time | Multi-line trend |
| 4 | Genre popularity heatmap | Heatmap |
| 5 | Average movie duration by country | Horizontal bar |
| 6 | Top directors per top-5 countries | Grouped bars |
| 7 | Content rating mix by country | 100%-stacked bar |
| 8 | Oldest titles on Netflix | Table + histogram |
| 9 | Newest additions to Netflix | Table |
| 10 | Content Diversification Index *(bonus)* | Multi-line, entropy |
| 11 | Movie vs. TV Show mix shift *(bonus)* | Interactive stacked area |
| 12 | Genre treemap + country choropleth | Interactive Plotly |

## Project structure

```
netflix-analyzer/
├── data/
│   └── netflix_titles.csv          # Kaggle "Netflix Movies and TV Shows" dataset
├── src/
│   ├── data_prep.py                 # loading, cleaning, feature engineering
│   └── styling.py                   # shared matplotlib + Plotly theme
├── notebooks/
│   └── netflix_content_intelligence.ipynb
├── outputs/
│   ├── figures/                     # exported static PNGs
│   └── interactive/                 # standalone Plotly HTML dashboards
├── requirements.txt
└── README.md
```

## Running it locally

```bash
git clone <your-repo-url>
cd netflix-analyzer
pip install -r requirements.txt
jupyter notebook notebooks/netflix_content_intelligence.ipynb
```

The dataset is included in `data/`. It's the widely-used [Netflix Movies and TV Shows dataset](https://www.kaggle.com/datasets/shivamb/netflix-shows) (Shivam Bansal, Kaggle).

## Key takeaways

- Catalog growth was explosive from 2016–2019 and has since plateaued.
- International Dramas, Documentaries, and Comedies dominate genre share, but relative rankings shift meaningfully year to year.
- The U.S. and India anchor volume but differ sharply in average movie length and genre diversity — evidence of different content strategies per market.
- The Movie → TV Show mix has shifted measurably over time, consistent with the industry's broader move toward episodic, binge-oriented content.

## Tech stack

`pandas` · `numpy` · `matplotlib` / `seaborn` (static, custom-themed) · `plotly` (interactive) · `jupyter`

---

*Dataset credit: [Shivam Bansal on Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows). This project is for portfolio/educational purposes.*
