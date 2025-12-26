


def _is_bankrupt(player: Dict) -> bool:
    """
    Check bankrupt status of a player.
    Missing key means the player is still active.
    """
    return bool(player.get("bankrupt", False))
