# XYZ Sales Analysis

## 📌 Objective
Company XYZ held a promo sale and wants to analyze quantities purchased by customers aged 18–35, grouped by item.  
This project demonstrates two solutions:
1. **SQL-only approach (SQLite3)**
2. **Python Pandas approach**

Both solutions:
- Connect to SQLite database
- Aggregate item quantities by customer and age
- Exclude items with total quantity = 0
- Export results to CSV (`;` delimited)

---

## 🛠️ Setup Instructions

### 1. Clone this repo
```bash
git clone https://github.com/<your-username>/xyz-sales-analysis.git
cd xyz-sales-analysis
```

### 2. Create virtual environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run SQL-only script
```bash
python script_sql.py
```

### 5. Run Pandas script
```bash
python script_pandas.py
```

---

## 📂 Expected CSV Output
```
Customer;Age;Item;Quantity
1;21;x;10
2;23;x;1
2;23;y;1
2;23;z;1
3;35;z;2
```

---

## 📑 Notes
- Database file should be named **`sales.db`** and placed in the repo root.
- Both scripts will generate output CSVs:
  - `output_sql.csv`
  - `output_pandas.csv`
