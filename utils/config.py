

import sqlite3

# db=sqlite3.connect("database.db")
# con=db.cursor()
# con.execute("CRATE TABLE IF NOT EXISTS Users(id INTEGER PRIMARIY KEY , name VARCHAR , age INTAGER)")
# db.close()


db=sqlite3.connect("database.db")
con=db.cursor()
con.execute("INSERT INTO Users(name , age)VALUES (? ,?);", ('John',22))
db.commit()
db.close()