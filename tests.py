import sqlite3

# --- RESETS THE DATABASES ---

connection = sqlite3.connect("active_players_games.db")
cursor = connection.cursor()

cursor.execute("DROP TABLE games")
connection.commit()
connection.close()

connection = sqlite3.connect("rated_games.db")
cursor = connection.cursor()

cursor.execute("DROP TABLE games")
connection.commit()
connection.close()
