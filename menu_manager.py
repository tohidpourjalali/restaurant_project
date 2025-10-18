from db import fetch_all, execute_query

def add_menu_item(name, price):
    execute_query("INSERT INTO menu_items (name, price) VALUES (%s, %s);", (name, price))

def edit_menu_item_price(item_id, new_price):
    execute_query("UPDATE menu_items SET price = %s WHERE id = %s;", (new_price, item_id))

def show_menu():
    items = fetch_all("SELECT id, name, price FROM menu_items ORDER BY id;")
    print("\n========= 📋 MENU =========")
    print("ID  Name        Price")
    print("-" * 30)
    for item in items:
        print(f"{item[0]:<3} {item[1]:<12} {int(item[2]):,}")
    print("=" * 30)
