
# 🍱 Local Food Wastage Management System

An end-to-end Streamlit + PostgreSQL based platform to **reduce food waste** by connecting surplus food providers (restaurants, grocery stores, individuals) with receivers (NGOs, community centers, individuals) in need. The system provides **CRUD functionality**, **real-time analytics**, and **interactive dashboards** to support efficient surplus food management.

---

## ✅ Key Features

| Module            | Functionality                                    |
|------------------|--------------------------------------------------|
| Providers        | Add/manage food donors                            |
| Receivers        | Add/manage food receivers                         |
| Food Listings    | Create/manage surplus food entries                |
| Claims           | Track food claims by receivers                    |
| Visualization    | Plotly-based animated charts & KPI cards          |
| Dashboard        | SQL-powered, multi-query analytical dashboard     |

---

## 🧱 Tech Stack

- **Frontend** – Streamlit (Python)
- **Database** – PostgreSQL
- **ORM / Connector** – psycopg2, SQLAlchemy
- **Visualization** – Plotly
- **Data Import** – CSV Loader

---

## 📊 Dashboards

> *🎯 Add screenshots or GIFs of your dashboards here.*

📌 **Suggested placeholders:**

- Dashboard Page Overview (KPI cards + visualizations)
- Plotly Visualization Page Charts
  - Listings by City
  - Food Type Distribution
  - Claims Over Time
- CRUD Pages UI

```

📷 <Insert dashboard screenshot here>

```

---

## 📂 Project Structure

```

food\_wastage\_management/
│
├── app.py
├── README.md
├── requirements.txt
├── datasets/
│   ├── providers\_data.csv
│   ├── receivers\_data.csv
│   ├── food\_listings\_data.csv
│   └── claims\_data.csv
│
├── db/
│   ├── config.py
│   └── init\_db.py
│
├── utils/
│   ├── crud.py
│   └── styles.py
│
└── pages/
├── 1\_📊\_Dashboard.py
├── 2\_🍽️\_Food\_Listings.py
├── 3\_🏪\_Providers.py
├── 4\_🤝\_Receivers.py
├── 5\_📦\_Claims.py
└── 6\_📈\_Visualization.py

````

---

## ⚙️ Setup Instructions

1. **Clone the repo & move into it**
   ```bash
   git clone <repo-url>
   cd food_wastage_management

2. **Create a virtual environment + install requirements**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Set PostgreSQL credentials inside `db/config.py`**

   ```python
   DB_CONFIG = {"host":"localhost","port":"5432","database":"your_db","user":"your_user","password":"your_password"}
   ```

4. **Place your CSVs inside `/datasets` folder**.

5. **Run the Streamlit App**

   ```bash
   streamlit run app.py
   ```

6. **Initialize the Database**

   * Use the **“Initialize Database”** button in the sidebar
     → this will create tables & load CSV data automatically.

---
![Food Listings Chart](screenshots/1.png)
![Food Listings Chart](screenshots/2.png)
## 🚀 Future Enhancements

* ML-based demand forecasting
* Smart provider-receiver matching suggestions
* SMS/email alert integration
* Geo-map visualization (Leaflet/Mapbox)
* Authentication (admin vs provider vs NGO)

---

## 🌟 Contributing

Pull requests are welcome. For major changes first open an issue to discuss.

---

## 📄 License

This project is licensed under the MIT License.

```

---

Would you like me to:
- Generate a **fancy PDF version** of this README?
- Insert **sample dashboard screenshots** automatically using placeholder images?
- Generate a **GIF of your Streamlit dashboard** for README?

Just tell me what you want next 😄
```
