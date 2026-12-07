from dbManager import games_of
from desiredIds import desiredIds

for id in desiredIds:
    games = games_of(id)
    name = games[0][3] if games[0][4] == id else games[0][5]

    totalGames = len(games)
    gamesWon = 0
    ratedGames = 0
    ratedGamesWon = 0

    for game in games:
        if game[14] == id:
            gamesWon += 1
        if game[12]:
            ratedGames += 1
            if game[14] == id: ratedGamesWon += 1

    print("--- STATISTICS FOR  " + name + " --- ")
    print("Total games: ", totalGames)
    print("Games won: ", gamesWon, " | Winrate: ", round((gamesWon / totalGames) * 100, 1), "%")
    print("Rated games: ", ratedGames)
    print("rated Games won: ", ratedGamesWon, " | Winrate: ", round((ratedGamesWon / ratedGames) * 100, 1), "%")
    print()
