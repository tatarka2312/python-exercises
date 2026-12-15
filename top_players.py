def rank_players(players):
    if not players:
        return None
    return sorted(players, key=lambda player: (-player["score"], player["name"]))


players = [
    {"name": "Max", "score": 120},
    {"name": "Anna", "score": 150},
    {"name": "Bob", "score": 150},
    {"name": "Leo", "score": 90},
]

for test_players in [players, []]:
    result = rank_players(test_players)

    if result is None:
        print("No players")
    else:
        print(result)
