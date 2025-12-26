

winner = active_players[0]

scoreboard = _load_json(SCOREBOARD_FILE, {"games": []})

scoreboard["games"].append({
    "finished_at": datetime.now().isoformat(),
    "winner": winner.get("name", "Unknown"),
    "final_players": players
})

_save_json(SCOREBOARD_FILE, scoreboard)
