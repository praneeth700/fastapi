import sqlite3


connection = sqlite3.connect("record.db")


cursor=connection.cursor()

cursor.execute(""" 
    create table IF NOT EXISTS books(
        id text primary key,
        name text,
        author text,
        price integer,
        discount integer
    )

""")


cursor.execute("""
    delete from books
    where id="1"
    """
)

print(cursor.fetchall())





connection.commit()

connection.close()

