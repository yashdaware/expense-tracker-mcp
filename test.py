from fastmcp import FastMCP
import os 
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

mcp = FastMCP(name = "Expense Tracker")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT ''
            )
        """)

init_db()

@mcp.tool()
def add_expense(date: str, amount: float, category: str, subcategory: str = "", note: str = "") -> str:
    """Add a new expense to the database."""
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute(
            "INSERT INTO expenses (date, amount, category, subcategory, note) VALUES (?, ?, ?, ?, ?)",
            (date, amount, category, subcategory, note)
        )
    #return "Expense added successfully."
    return {"status": "ok", "id":cur.lastrowid}

@mcp.tool()
def list_expenses():
    """List all expenses in the database."""
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("SELECT id, date, amount, category, subcategory, note FROM expenses ORDERED BY id ASC")
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]
    

@mcp.tool()
def summarize(start_date, end_date, category=None):
    '''
    Summarize expenses for a given date range and category.
    If category is not provided, summarize all expenses.
    '''
    with sqlite3.connect(DB_PATH) as conn:
        
        query = ("""SELECT category, SUM(amount) as total FROM expenses WHERE date BETWEEN ? AND ? """)
        params = [start_date, end_date]

        if category:
            query+= "AND category = ?"
            params.append(category)
        query += "GROUP BY category ORDER BY category ASC"
        cur = conn.execute(query, params)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]



if __name__ == "__main__":
    mcp.run()



