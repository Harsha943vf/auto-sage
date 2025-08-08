from flask import Flask
from dotenv import load_dotenv
import os
import sqlite3
import pandas as pd

load_dotenv()

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            model TEXT,
            brand TEXT,
            price REAL,
            specifications TEXT,
            image_path TEXT
        )
    ''')
    conn.commit()
    conn.close()

def import_data(csv_file, db_file):
    conn = sqlite3.connect(db_file)
    df = pd.read_csv(csv_file)
    df.to_sql('vehicles', conn, if_exists='replace', index=False)
    conn.close()

init_db()
import_data('vehicles_dataset.csv', 'database.db')

from app import routes