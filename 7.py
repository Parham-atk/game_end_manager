

active_players = [
    p for p in players
    if not _is_bankrupt(p)
]

if len(active_players) != 1:
    return False
