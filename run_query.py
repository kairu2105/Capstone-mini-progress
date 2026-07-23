import sqlite3
conn = sqlite3.connect("mydata.db")
cur = conn.cursor()
cur.execute("SELECT Sex, Pclass, COUNT(*), AVG(Survived) FROM mytable GROUP BY Sex, Pclass")
for row in cur.fetchall():
    print(row)
conn.close()