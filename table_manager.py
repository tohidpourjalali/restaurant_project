from db import fetch_all, execute_query
import psycopg2

def show_tables_status():
    tables = fetch_all("SELECT table_number, status FROM tables ORDER BY table_number;")
    print("\n========= 🪑 Tables =========")
    print("Table  Status")
    print("-" * 25)
    for t in tables:
        print(f"{t[0]:<6} {t[1]}")
    print("=" * 25)

def add_table(table_number):
    try:
        execute_query("INSERT INTO tables (table_number) VALUES (%s);", (table_number,))
        print(f"✅ Table {table_number} added.")
    except psycopg2.IntegrityError:
        print("❌ Table number already exists!")

def remove_table(table_number):
    status = fetch_all("SELECT status FROM tables WHERE table_number = %s;", (table_number,))
    if not status:
        print("❌ Table not found.")
        return
    if status[0][0] == 'occupied':
        print("❌ Cannot remove an occupied table!")
        return
    execute_query("DELETE FROM tables WHERE table_number = %s;", (table_number,))
    print(f"✅ Table {table_number} removed.")
