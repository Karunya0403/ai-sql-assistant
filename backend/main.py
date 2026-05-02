from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os
import pandas as pd

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ DB Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "database", "company.db")

# ✅ Run SQL safely
def run_query(query):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows

# Home
@app.get("/")
def home():
    return {"message": "API is working 🚀"}

# Direct SQL
@app.get("/query")
def query_db(q: str):
    try:
        result = run_query(q)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}

# ✅ NL → SQL
def nl_to_sql(user_query):
    user_query = user_query.lower()

    base_query = "SELECT * FROM clients"
    table_name = "clients"

    # 🔥 If user wants uploaded data
    if "upload" in user_query or "file" in user_query:
        table_name = "uploaded_data"
        base_query = f"SELECT * FROM {table_name}"

    conditions = []

    # Cities
    if "chennai" in user_query:
        conditions.append("branch = 'Chennai'")
    if "coimbatore" in user_query:
        conditions.append("branch = 'Coimbatore'")
    if "bangalore" in user_query:
        conditions.append("branch = 'Bangalore'")

    # Status
    if "inactive" in user_query:
        conditions.append("status = 'inactive'")
    elif "active" in user_query:
        conditions.append("status = 'active'")
    elif "failed" in user_query:
        conditions.append("status = 'failed'")

    # ✅ Count works for both tables
    if "count" in user_query or "how many" in user_query:
        return f"SELECT COUNT(*) FROM {table_name}"

    # Build query
    if conditions:
        return base_query + " WHERE " + " AND ".join(conditions)

    return base_query

# Ask endpoint
@app.get("/ask")
def ask(q: str):
    try:
        sql = nl_to_sql(q)
        result = run_query(sql)
        return {
            "user_query": q,
            "generated_sql": sql,
            "result": result
        }
    except Exception as e:
        return {"error": str(e)}

# Summary
@app.get("/summary")
def summary():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT branch, COUNT(*) FROM clients GROUP BY branch")
        branch_data = cursor.fetchall()

        cursor.execute("SELECT status, COUNT(*) FROM clients GROUP BY status")
        status_data = cursor.fetchall()

        conn.close()

        return {
            "branches": branch_data,
            "status": status_data
        }
    except Exception as e:
        return {"error": str(e)}

# Trend
@app.get("/trend")
def trend():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT date, status, COUNT(*) 
        FROM clients 
        GROUP BY date, status
        ORDER BY date
    """)
    data = cursor.fetchall()

    conn.close()
    return {"trend": data}

# Upload CSV
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        df = pd.read_csv(file.file)

        conn = sqlite3.connect(DB_PATH)
        df.to_sql("uploaded_data", conn, if_exists="replace", index=False)
        conn.close()

        return {"message": "File uploaded successfully!"}
    except Exception as e:
        return {"error": str(e)}