from db import fetch_all, execute_query
from datetime import date

def add_order(table_number, items):
    # Check table status
    table = fetch_all("SELECT id, status FROM tables WHERE table_number = %s;", (table_number,))
    if not table:
        print(f"❌ Table #{table_number} does not exist.")
        return None
    if table[0][1] != 'available':
        print(f"⚠️ Table #{table_number} is occupied.")
        return None

    table_id = table[0][0]
    execute_query("INSERT INTO orders (table_id, status) VALUES (%s, %s);", (table_id, 'preparing'))
    order_id = fetch_all("SELECT id FROM orders ORDER BY id DESC LIMIT 1;")[0][0]
    execute_query("UPDATE tables SET status = 'occupied' WHERE id = %s;", (table_id,))

    for item_id, qty in items:
        execute_query(
            "INSERT INTO order_details (order_id, item_id, quantity) VALUES (%s, %s, %s);",
            (order_id, item_id, qty)
        )
    return order_id

def update_order_status(order_id, new_status):
    table_id = fetch_all("SELECT table_id FROM orders WHERE id = %s;", (order_id,))
    if not table_id:
        print("❌ Order not found.")
        return
    execute_query("UPDATE orders SET status = %s WHERE id = %s;", (new_status, order_id))
    if new_status == 'paid':
        execute_query("UPDATE tables SET status = 'available' WHERE id = %s;", (table_id[0][0],))
        table_num = fetch_all("SELECT table_number FROM tables WHERE id = %s;", (table_id[0][0],))[0][0]
        print(f"🪑 Table #{table_num} is now AVAILABLE again.")

def get_order_details(order_id):
    order_info = fetch_all("""
        SELECT o.status, t.table_number
        FROM orders o
        JOIN tables t ON o.table_id = t.id
        WHERE o.id = %s;
    """, (order_id,))
    if not order_info:
        return None
    details = fetch_all("""
        SELECT m.name, od.quantity, m.price, (od.quantity * m.price) AS total
        FROM order_details od
        JOIN menu_items m ON od.item_id = m.id
        WHERE od.order_id = %s;
    """, (order_id,))
    return order_info[0], details
