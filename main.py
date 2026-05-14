import sqlite3
import os
import time

def apresentation():
    conn = sqlite3.connect("product.db")
    cursor = conn.cursor()