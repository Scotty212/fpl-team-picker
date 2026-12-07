import sqlite3
from data import clubs 
from data import all_players

db = sqlite3.connect('fpl.db')

with open('schema.sql') as f:
    db.executescript(f.read())

for team_id, name in clubs.items():
    db.execute("INSERT INTO teams (id, name) VALUES (?, ?)", (team_id, name))

for p in all_players:
    db.execute("INSERT INTO players(name, id, price, value, starts_frac, score, points, goals_scored, assists, minutes, position, form, starts, team_id) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (p['name'], p['id'], p['price'], p['value'], p['starts_frac'], p['score'], p['points'], p['goals_scored'], p['assists'], p['minutes'], p['position'], p['form'], p['starts'], p['team_id'],))
db.commit()
db.close()

# SELECT players.name, players.price FROM players JOIN teams ON players.team_id = teams.id WHERE teams.name LIKE 'Arsenal';