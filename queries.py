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

def players_per_team(team):
    row = db.execute('SELECT teams.name, COUNT(*) FROM players JOIN teams ON players.team_id = teams.id WHERE teams.name = ?', (team,)).fetchone()
    name, count = row
    print(name, count)

players_per_team('Liverpool')

###
#Groups teams by player count
#SELECT teams.name, COUNT(*) FROM players JOIN teams ON players.team_id = teams.id GROUP BY teams.name;

#Groups positions by average player price
#SELECT position, AVG(price) FROM players GROUP BY position;

#Groups players by position
#SELECT position, COUNT(*) FROM players GROUP BY position;
###

    
db.close()
