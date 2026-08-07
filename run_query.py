import sqlite3
conn = sqlite3.connect("mydata.db")
cur = conn.cursor()
cur.execute("SELECT Name, Sex, Age, RANK() OVER (PARTITION BY Sex ORDER BY Age DESC) AS age_rank FROM mytable ORDER BY Sex, age_rank LIMIT 15")
for row in cur.fetchall():
    print(row)