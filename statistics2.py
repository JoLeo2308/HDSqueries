from dbManager import games_of
import datetime

player_id = "69c5800d4bbe4a9ff9a8a0c5"

games = games_of(player_id)
name = games[0][3] if games[0][4] == player_id else games[0][5]

date = datetime.datetime(2026, 9, 1)
timestamp = date.timestamp() * 1000

gamesByMoves = games.copy()
gamesByMoves = list(filter(lambda game: (game[13] > 3 and game[14] != player_id and game[15] != "surrender"
                                         and game[15] != "disconnect" and game[15] != "timeout"
                                         and timestamp < game[2] and game[12]), gamesByMoves))
gamesByMoves.sort(key=lambda game: game[13], reverse=True)
gamesByMoves = gamesByMoves[len(gamesByMoves)-100:]

gamesByLength = games.copy()
gamesByLength = list(filter(lambda game: (game[13] > 3 and game[14] != player_id and game[15] != "surrender"
                                         and game[15] != "disconnect" and game[15] != "timeout"
                                         and timestamp < game[2] and game[12]), gamesByLength))
gamesByLength.sort(key=lambda game: game[1], reverse=True)
gamesByLength = gamesByLength[len(gamesByLength)-100:]

print("--- GAMES SORTED BY MOVE COUNT ---")
for game in gamesByMoves:
    gameLink = "https://hexo.did.science/games/" + game[0]
    print("Length: ", game[13], " moves | Link: ", gameLink)
