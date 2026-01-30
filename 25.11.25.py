import sqlite3
conn = sqlite3.connect(r"G:\python\test.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS boba(
    "имя" TEXT,
    "фамилия" TEXT,
    "серия_номера" INTEGER,
    "дата_рождения" TEXT
)
""")
cursor.execute("INSERT INTO boba VALUES ('Барбос','Дикий','11213','12.11.99')" ,)
conn.commit()
conn.close()
