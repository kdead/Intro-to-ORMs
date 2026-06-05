# Relational Databases Assignment

## Overview

A Python script that demonstrates how to create and manage a relational database using SQLAlchemy and SQLite.

## Technologies Used

- Python
- SQLAlchemy
- SQLite

## Database Structure

Three related tables:

- **Users** — stores customer name and email
- **Products** — stores product name and price
- **Orders** — links users to products with quantity and shipped status

## How to Run

1. Install dependencies:
   pip install sqlalchemy

2. Run the script:
   python shop_db.py

3. To reset and rerun fresh:
   del shop.db (Windows)
   python shop_db.py

## Features

- Full CRUD operations (Create, Read, Update, Delete)
- Table relationships using foreign keys
- Query all users, products, and orders
- Update product prices
- Delete users and their associated orders
- Bonus: track shipped/unshipped orders
- Bonus: count total orders per user
