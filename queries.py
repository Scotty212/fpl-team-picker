import sqlite3

db = sqlite3.connect('fpl.db')

rows = db.execute('SELECT players.name, players.form FROM players ORDER BY form DESC LIMIT 5').fetchall()

for player, form in rows:
    print(player, form)

