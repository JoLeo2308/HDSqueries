import requests
from dbManager import add_games, setup_db
from desiredIds import desiredIds


def add_player_games(player_id):
    stats_url = "https://hexo.did.science/api/profiles/" + player_id + "/statistics"

    response = requests.get(stats_url).json()
    games_played = response["statistics"]["totalGames"]["played"]

    full_pages = games_played // 100
    extra_games = games_played - full_pages

    for page in range(1, full_pages + 1):
        games_url = "https://hexo.did.science/api/profiles/" + player_id + "/games?pageSize=100&page=" + str(page)
        response = requests.get(games_url).json()
        add_games(response)

    games_url = ("https://hexo.did.science/api/profiles/" + player_id + "/games?pageSize=" +
                 str(extra_games) + "&page=" + str(full_pages + 1))
    response = requests.get(games_url).json()
    add_games(response)


setup_db()
playerCount = 0
for id in desiredIds:
    playerCount += 1
    print("Now fetching games of player ", playerCount)
    add_player_games(id)
