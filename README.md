# 🤖 AI SQL Assistant

An AI-powered SQL Assistant that converts natural language queries into SQL and visualizes results through an interactive dashboard. Built with **FastAPI**, **SQLite**, **Pandas**, and **Chart.js**, the application enables users to query databases without writing SQL manually.

---

## ✨ Features

- 🔍 Convert natural language into SQL queries
- 🗄️ Query an SQLite database using FastAPI
- 📊 Interactive dashboard with summary cards
- 📈 Dynamic charts for data visualization
- 📋 Display query results in a responsive table
- 📁 Upload CSV files for analysis
- ⚡ REST API for frontend-backend communication
- 🎯 Beginner-friendly and easy to extend

---

## 🛠️ Tech Stack

| Category | Technologies |
|----------|--------------|
| Backend | FastAPI, Python |
| Database | SQLite |
| Data Processing | Pandas |
| Frontend | HTML, JavaScript |
| Visualization | Chart.js |
| API Testing | FastAPI Docs (Swagger UI) |

---

## 📂 Project Structure

```text
nlp-to-sql-project/
│
├── assets/
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── venv/
│
├── database/
│   └── company.db
│
├── frontend/
│   └── index.html
│
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/AI-SQL-Assistant.git
cd AI-SQL-Assistant
```

### Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Run the backend

```bash
python -m uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Open `frontend/index.html` in your browser (or use Live Server).

---

## 🌟 Example Natural Language Queries

- Show all clients
- Count clients
- Show active clients
- Show clients in Chennai
- Show inactive clients
- Show failed clients

The application automatically converts these into SQL queries and displays the results with charts.

---

# 📸 Application Screenshots

## Dashboard

The main dashboard provides a clean interface where users can enter natural language queries and view SQL generation, summary cards, and query results.

![Dashboard](assets/dashboard.png)

---

## Query Results

The application automatically converts natural language into SQL queries and displays the retrieved data in a structured table.

![Query Results](assets/query-results.png)

---

## Clients by Branch

Interactive bar chart showing the distribution of clients across different branches.

![Bar Chart](assets/bar-chart.png)

---

## Status Distribution

Pie chart visualizing the proportion of Active, Inactive, and Failed client records.

![Pie Chart](assets/pie-chart.png)

---

## Client Trends

Line chart displaying trends in client status over time for quick business insights.

![Trend Analysis](assets/trend-chart.png)

---

# 🌐 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Health check endpoint |
| POST | `/ask` | Converts natural language into SQL and returns results |
| GET | `/summary` | Returns dashboard summary statistics |
| GET | `/trend` | Returns trend data for charts |
| POST | `/upload` | Upload CSV data into the SQLite database |

---

# 💡 Example Queries

Try asking questions like:

- Show all clients
- Count all clients
- Show active clients
- Show inactive clients
- Show failed clients
- Show clients in Chennai
- Show clients in Bangalore
- Show clients in Coimbatore

---

# 🚀 Future Improvements

- Integrate Large Language Models (LLMs) for more flexible SQL generation
- Support MySQL and PostgreSQL databases
- Add user authentication and role-based access
- Export query results to CSV or Excel
- Support advanced filtering and aggregations
- Improve dashboard with additional analytics and KPIs
- Dockerize the application for easier deployment

---

# 👨‍💻 Author

**Karunya G K**

B.Tech – Artificial Intelligence and Data Science

Passionate about AI Engineering, Machine Learning, FastAPI, NLP, Intelligent Automation, and Building AI-Powered Applications.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!