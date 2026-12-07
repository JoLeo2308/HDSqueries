import sqlite3
from desiredIds import desiredIds


def setup_db():
    connection = sqlite3.connect("active_players_games.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS games(
            id CHAR(36) PRIMARY KEY,
            lengthMs INTEGER,
            startedAt INTEGER,
            
            player1Name VARCHAR(20),
            player1Id CHAR(24),
            player2Name VARCHAR(20),
            player2Id CHAR(24),
            
            eloChange INTEGER,
            
            mode VARCHAR(20),
            turnTime INTEGER,
            mainTime INTEGER,
            incrementTime INTEGER,
            
            rated BOOLEAN,
            moveCount INTEGER,
            winningPlayer CHAR(64),
            reason VARCHAR(20),
            
            tournament BOOLEAN
        )
    """)

    connection.close()

    connection = sqlite3.connect("rated_games.db")
    cursor = connection.cursor()

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS games(
                id CHAR(36) PRIMARY KEY,
                finishedAt INTEGER,

                player1Name VARCHAR(20),
                player1Id CHAR(24),
                player2Name VARCHAR(20),
                player2Id CHAR(24),

                eloChange INTEGER,

                rated BOOLEAN,
                winningPlayer CHAR(24)
            )
        """)

    connection.close()


def transform_json(item):
    mode = item["gameOptions"]["timeControl"]["mode"]
    turn_time = item["gameOptions"]["timeControl"]["turnTimeMs"] if mode == "turn" else None
    main_time = item["gameOptions"]["timeControl"]["mainTimeMs"] if mode == "match" else None
    increment_time = item["gameOptions"]["timeControl"]["incrementMs"] if mode == "match" else None

    player1player_id = item["players"][0]["playerId"]

    player1profile_id = item["players"][0]["profileId"]
    player2profile_id = item["players"][1]["profileId"]

    winning_player_id = item["gameResult"]["winningPlayerId"]
    winning_player = None if winning_player_id is None else (
                    player1profile_id if winning_player_id == player1player_id else
                    player2profile_id)

    tournament = False if item["tournament"] is None else True

    return (
        item["id"],
        item["finishedAt"] - item["startedAt"],
        item["startedAt"],

        item["players"][0]["displayName"],
        player1profile_id,
        item["players"][1]["displayName"],
        player2profile_id,

        item["players"][0]["eloChange"],

        mode,
        turn_time,
        main_time,
        increment_time,

        item["gameOptions"]["rated"],
        item["moveCount"],
        winning_player,
        item["gameResult"]["reason"],

        tournament,
    )


def filter_game(item):
    if item["players"][0]["profileId"] in desiredIds and (
       item["players"][1]["profileId"] in desiredIds):
        return True
    return False


def add_games(gamesJson):
    connection = sqlite3.connect("active_players_games.db")
    cursor = connection.cursor()

    games = [transform_json(game) for game in gamesJson["games"] if filter_game(game)]

    cursor.executemany("""
        INSERT OR IGNORE INTO games VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, games)

    print("Amount of new games: ", cursor.rowcount)

    connection.commit()
    connection.close()


def games_between_players(player1_id, player2_id):
    connection = sqlite3.connect("active_players_games.db")
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM games
                   WHERE (player1Id = ? AND player2Id = ?) OR (player1Id = ? AND player2Id = ?)""",
                   (player1_id, player2_id, player2_id, player1_id))

    return cursor.fetchall()


def games_of(player_id):
    connection = sqlite3.connect("active_players_games.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM games WHERE player1Id = ? OR player2Id = ?", (player_id, player_id))

    return cursor.fetchall()


def add_rated_games(games):
    connection = sqlite3.connect("rated_games.db")
    cursor = connection.cursor()

    cursor.executemany("INSERT OR IGNORE INTO games VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", games)

    connection.commit()
    connection.close()


def get_player_ids():
    connection = sqlite3.connect("rated_games.db")
    cursor = connection.cursor()

    cursor.execute("SELECT player1Id, player2Id FROM games")

    return cursor.fetchall()
