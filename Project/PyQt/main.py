import sqlite3

database = sqlite3.connect("users.db")
database.cursor()


database.close()