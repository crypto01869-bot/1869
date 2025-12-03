# backend/rules/card_values.py
# Simple card value helpers for baccarat

def card_value(card: str) -> int:
    """
    card: string like 'A', '2', ..., '10', 'J', 'Q', 'K'
    returns integer value used in baccarat (A=1, 2-9 face, 10/J/Q/K=0)
    """
    rank = card.upper()
    if rank == "A":
        return 1
    if rank in {"J", "Q", "K", "10"}:
        return 0
    try:
        v = int(rank)
        if 2 <= v <= 9:
            return v
    except ValueError:
        pass
    raise ValueError(f"Invalid card rank: {card}")
