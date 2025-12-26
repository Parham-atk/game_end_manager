

data = _load_json(PLAYERS_FILE, {
    "players": [],
    "game_status": "running"
})

players: List[Dict] = data.get("players", [])

if not players:
    return False
