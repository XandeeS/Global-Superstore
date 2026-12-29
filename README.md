# Global Superstore — Exploratory Data Analysis & Streamlit Dashboard

Exploratory data analysis (EDA) and interactive **Streamlit** dashboard built on the **Global Superstore** retail dataset, examining sales performance, profitability, regional trends, and product categories.

---

## Repository Structure

```text
├── data/                           # Global Superstore dataset files
├── docs/                           # Project planning and supporting documentation (in Portuguese)
├── notebooks/
│   └── analise_exploratoria.ipynb  # Exploratory data analysis and data preparation notebook
├── src/
│   ├── dashboard.py                # Streamlit dashboard
│   └── processamento_dados.py      # Data loading and processing
├── .gitignore
├── README.md
└── requirements.txt
```

---

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/XandeeS/Global-Superstore.git
   cd Global-Superstore
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit dashboard:
   ```bash
   streamlit run src/dashboard.py
   ```

