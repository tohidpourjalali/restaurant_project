# 🍽️ Restaurant Management System

A command-line restaurant management system built with **Python** and **PostgreSQL**.

## 📌 Features

- Manage menu items (add, edit price, view)
- Manage tables (add, remove, check status)
- Create new orders for available tables
- Update order status (`received` → `preparing` → `ready` → `paid`)
- View detailed order with total price
- Generate daily sales report

## 🛠️ Technologies Used

- **Python 3.x**
- **PostgreSQL**
- **psycopg2-binary** (PostgreSQL adapter for Python)

## 🛠️ Setup

1. Create a PostgreSQL database named `restaurant_db`.
2. Run `schema.sql` to create tables.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
