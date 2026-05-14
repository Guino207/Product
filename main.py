import sqlite3
import os
import time

def apresentation():
    conn = sqlite3.connect("product.db")
    cursor = conn.cursor()

    print("Welcome to Product Inside")
    print("1 - Sign Up")
    print("2 - Sign In")
    print("Make your choose for surface in our system")

    choose = int(input())

    if choose == 1:
        def Create():
            name = input("Put your name: ")
            number = int(input("Put your number: "))
            senha = input("Put your password: ")
            password = input("Confirm your password: ")

            def validation(senha,password):
                if senha != password:
                    print("Wrong,your password is not correct!")

                else:
                    cursor.execute("""
CREATE TABLE IF NOT EXISTS user(
                                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                                   name TEXT NOT NULL,
                                   number INTEGER UNIQUE NOT NULL,
                                   password TEXT NOT NULL
                                   )
""") 
                    conn.commit()

                    cursor.execute("SELECT * FROM user")

                    for row in cursor.fetchall():
                        print(row[0] ,"boas")


    