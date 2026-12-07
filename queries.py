import sqlite3

db = sqlite3.connect('fpl.db')

def top_players(n):
    rows = db.execute("SELECT name, form FROM players ORDER BY form DESC LIMIT ?", (n,)).fetchall()
    for player, form in rows:
        print(player, form)


def players_by_team(team):
    rows = db.execute("SELECT players.value, players.name FROM players JOIN teams ON players.team_id = teams.id WHERE teams.name = ?", (team,)).fetchall()      
    for value, name in rows:
        print(name, value)

players_by_team('Arsenal')
    
db.close()
