# 🚀 StartUp Funding Dashboard

An interactive data analysis dashboard built with **Streamlit** and **Pandas** to explore and analyze startup funding data in India.

---

## 📊 Features

- **Overall Analysis** — Get a high-level overview of all startup funding data
- **Investor Analysis** — Search and explore funding details by a specific investor
- **Startup Analysis** — Search and explore funding details for a specific startup

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python** | Core programming language |
| **Streamlit** | Web app framework for building the interactive dashboard UI |
| **Pandas** | Data manipulation and analysis (reading CSV, filtering, sorting) |

---

## 📦 Packages Used

| Package | Version | Install Command |
|---------|---------|-----------------|
| `streamlit` | Latest | `pip install streamlit` |
| `pandas` | Latest | `pip install pandas` |

---

## 📁 Project Structure

```
StartUp-DashBoard/
│
├── startup.py              # Main dashboard application
├── startup_funding.csv     # Dataset containing startup funding records
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

---

## 🗂️ Dataset

The dataset `startup_funding.csv` contains Indian startup funding records with the following columns:

- `Sr No` — Serial number
- `Date dd/mm/yyyy` — Date of funding
- `Startup Name` — Name of the startup
- `City Location` — City where startup is based
- `Investors Name` — Name of the investor(s)
- `InvestmentnType` — Type of investment (e.g., Series A, Seed)
- `Amount in USD` — Amount funded in USD
- `Remarks` — Additional remarks

---

## ▶️ How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/phanitejakallepalli/StartUp-Funding-DashBoard.git
   cd StartUp-Funding-DashBoard
   ```

2. **Install dependencies**
   ```bash
   pip install streamlit pandas
   ```

3. **Run the app**
   ```bash
   streamlit run startup.py
   ```

4. Open your browser and go to `http://localhost:8501`

---

## 👤 Author

**Phani Teja Kallepalli**  
GitHub: [@phanitejakallepalli](https://github.com/phanitejakallepalli)
