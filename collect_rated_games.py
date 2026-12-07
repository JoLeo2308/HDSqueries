import requests
from dbManager import add_rated_games, setup_db, get_player_ids

setup_db()

checkedIds = set()
newIds = {"69bd64c6729f0372f3a15738"}  # starting ID, currently joris


def filter_json(item):
    if (item["players"][0]["profileId"] not in checkedIds
       and item["players"][1]["profileId"] not in checkedIds
       and item["gameOptions"]["rated"]  # remove this line to look for non-rated games too
       and item["players"][0]["eloChange"]):  # remove this line to also look for games where the elo didn't change
        return True
    return False


def transform_json(item):
    player1player_id = item["players"][0]["playerId"]

    player1profile_id = item["players"][0]["profileId"]
    player2profile_id = item["players"][1]["profileId"]

    winning_player_id = item["gameResult"]["winningPlayerId"]
    winning_player = None if winning_player_id is None else (
                    player1profile_id if winning_player_id == player1player_id else
                    player2profile_id)

    return (
        item["id"],
        item["finishedAt"],

        item["players"][0]["displayName"],
        player1profile_id,
        item["players"][1]["displayName"],
        player2profile_id,

        item["players"][0]["eloChange"],

        item["gameOptions"]["rated"],
        winning_player
    )


def add_player_games(player_id):
    name_url = "https://hexo.did.science/api/profiles/" + player_id
    response = requests.get(name_url).json()
    print("Now fetching games of " + response["user"]["username"])

    stats_url = "https://hexo.did.science/api/profiles/" + player_id + "/statistics"

    response = requests.get(stats_url).json()
    games_played = response["statistics"]["totalGames"]["played"]

    full_pages = games_played // 100
    total_pages = full_pages + 1
    extra_games = games_played - full_pages

    for page in range(1, total_pages):
        games_url = "https://hexo.did.science/api/profiles/" + player_id + "/games?pageSize=100&page=" + str(page)
        response = [transform_json(game) for game in requests.get(games_url).json()["games"] if filter_json(game)]
        add_rated_games(response)
        print("Added page ", page, "/", total_pages)

    games_url = ("https://hexo.did.science/api/profiles/" + player_id + "/games?pageSize=" +
                 str(extra_games) + "&page=" + str(total_pages))
    response = [transform_json(game) for game in requests.get(games_url).json()["games"] if filter_json(game)]
    add_rated_games(response)
    print("Added page ", total_pages, "/", total_pages)


def compute_new_names():
    print("Searching for new names")
    ids = [player_id for game in get_player_ids() for player_id in game if len(player_id) > 10]

    for player_id in ids:
        if player_id not in checkedIds:
            newIds.add(player_id)

    print("Found ", len(newIds), " new names\n")

    if len(newIds) == 0:
        return False
    return True


def update_checked_names():
    checkedIds.update(newIds)
    newIds.clear()
    print("\nChecked ", len(checkedIds), " so far\n")


def find_all_games():
    running = True
    while running:
        for player_id in newIds:
            add_player_games(player_id)
        update_checked_names()
        running = compute_new_names()


find_all_games()
