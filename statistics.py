from dbManager import games_between_players


player1Id = "69e2ea8ae084a135a2f62edf"
name1 = "hayes"
player2Id = "69bd64c6729f0372f3a15738"
name2 = "joris"

games = games_between_players(player1Id, player2Id)

player1Wins = 0
player2Wins = 0
draws = 0
totalEloChange = 0

ratedGames = 0
tournamentGames = 0
totalTime = 0
totalMoves = 0

for game in games:
    if not game[14]: draws += 1
    elif game[14] == player1Id: player1Wins += 1
    else: player2Wins += 1

    if game[12] and game[14]:
        if game[14] == player1Id:
            totalEloChange += game[7]
        else:
            totalEloChange -= game[7]

    if game[12]: ratedGames += 1
    if game[16]: tournamentGames += 1

    totalTime += game[1]
    totalMoves += game[13]

totalGames = len(games)

print("Statistics for " + name1 + " and " + name2)
print("Total games: ", totalGames)
print("Wins (" + name1 + " - draws - " + name2 + "): " + str(player1Wins) + "-" + str(draws) + "-" + str(player2Wins))
print("Elo change (for " + name1 + "): ", totalEloChange)
print("Rated games: ", ratedGames, " | Tournament games: ", tournamentGames)
print("Average Move Length: ", totalMoves // totalGames)
print("Average Length in seconds: ", (totalTime // totalGames) / 1000)
