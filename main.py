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
            number = input("Put your number: ")
            senha = input("Put your password: ")
            password = input("Confirm your password: ")

            def validation():
                if senha != password:
                    print("Wrong,your password is not correct!")
                    exit()

                else:
                    cursor.execute("""
CREATE TABLE IF NOT EXISTS usera(
                                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                                   name TEXT NOT NULL,
                                   number INTEGER NOT NULL,
                                   password TEXT NOT NULL
                                   )
""") 
                    conn.commit()

                    cursor.execute("INSERT INTO usera(name,number,password) VALUES(?,?,?)" ,(name,number,password))
                    conn.commit()

                    cursor.execute("SELECT * FROM usera")

                    conn.commit()


                    def About():
                        print("What do you do?")
                        print("1 - Show our product")
                        print("2 - Add new product")

                        choosen = int(input())


                        if choosen == 1:
                            def Product():
                                def create_produtct():
                                    cursor.execute("""
CREATE TABLE IF NOT EXISTS product(
                                                   ID INTEGER PRIMARY KEY AUTOINCREMENT,
                                                   name TEXT NOT NULL,
                                                   preco INTEGER NOT NULL,
                                                   descrition TEXT NOT NULL
                                                   )
""")
                                    conn.commit()

                                def view_product():
                                    create_produtct()

                                    cursor.execute("INSERT INTO product(name,preco,descrition) VALUES('Televisa',145000,'Bom produto vindo diretamente da china em bom estado')")
                                    cursor.execute("INSERT INTO product(name,preco,descrition) VALUES('Computador',385000,'Elite bok com capacidade de suportar o que precisas')")
                                    cursor.execute("INSERT INTO product(name,preco,descrition) VALUES('Tefone',100000,'Ultimo grito do ZTE')")

                                    conn.commit()

                                    cursor.execute("SELECT * FROM product")

                                    for rows in cursor.fetchall():
                                        print("The name: " ,rows[1])
                                        print("The preco: " ,rows[2])
                                        print("The descrition: " ,rows[3])

                                view_product()

                            Product()






                About()
            validation()
    Create()
apresentation()




    