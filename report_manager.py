from db import fetch_all
from datetime import date

def get_daily_sales_report():
    today = date.today()
    total_orders = fetch_all("SELECT COUNT(*) FROM orders WHERE DATE(order_time) = %s;", (today,))[0][0]
    paid_orders = fetch_all("SELECT COUNT(*) FROM orders WHERE DATE(order_time) = %s AND status = 'paid';", (today,))[0][0]
    unpaid = total_orders - paid_orders
    total_sales = fetch_all("""
        SELECT COALESCE(SUM(od.quantity * m.price), 0)
        FROM orders o
        JOIN order_details od ON o.id = od.order_id
        JOIN menu_items m ON od.item_id = m.id
        WHERE DATE(o.order_time) = %s AND o.status = 'paid';
    """, (today,))[0][0]
    return {
        'date': today,
        'total_orders': total_orders,
        'paid_orders': paid_orders,
        'unpaid_orders': unpaid,
        'total_sales': total_sales
    }
