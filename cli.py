from menu_manager import show_menu, add_menu_item, edit_menu_item_price
from table_manager import show_tables_status, add_table, remove_table
from order_manager import add_order, update_order_status, get_order_details
from report_manager import get_daily_sales_report

def manage_tables_menu():
    while True:
        print("\n--- Table Management ---")
        print("1. Add a new table")
        print("2. Remove a table")
        print("3. Back")
        choice = input("Choice: ")
        if choice == "1":
            num = int(input("Table number: "))
            add_table(num)
        elif choice == "2":
            num = int(input("Table number: "))
            remove_table(num)
        elif choice == "3":
            break

def main_menu():
    while True:
        print("\n" + "="*45)
        print("        🍽️  Restaurant Management System")
        print("="*45)
        print("1. Show Menu")
        print("2. Show Table Status")
        print("3. Add New Order")
        print("4. Update Order Status")
        print("5. View Order Details")
        print("6. Daily Sales Report")
        print("7. Manage Tables")
        print("8. Exit")
        choice = input("Option: ")

        if choice == "1": show_menu()
        elif choice == "2": show_tables_status()
        elif choice == "3":
            table = int(input("Table number: "))
            items = []
            while True:
                show_menu()
                item_id = int(input("Item ID (0=done): "))
                if item_id == 0: break
                qty = int(input("Quantity: "))
                items.append((item_id, qty))
            add_order(table, items)
        elif choice == "4":
            oid = int(input("Order ID: "))
            print("1.received 2.preparing 3.ready 4.paid")
            status = ['received','preparing','ready','paid'][int(input("Status: "))-1]
            update_order_status(oid, status)
        elif choice == "5":
            oid = int(input("Order ID: "))
            result = get_order_details(oid)
            if result:
                (status, table), details = result
                print(f"\n========= 🧾 Order #{oid} =========")
                total = 0
                for name, qty, price, t in details:
                    print(f"{name:<12} {qty:<4} {int(price):<9,} {int(t):,}")
                    total += t
                print(f"Total: {int(total):,}, Status: {status}, Table: #{table}")
        elif choice == "6":
            r = get_daily_sales_report()
            print(f"\nDate: {r['date']}\nTotal Orders: {r['total_orders']}\nPaid: {r['paid_orders']}\nSales: {int(r['total_sales']):,}")
        elif choice == "7": manage_tables_menu()
        elif choice == "8": break
