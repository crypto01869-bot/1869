# backend/rules/third_card_rules.py
from typing import List, Tuple, Dict
from .card_values import card_value

def hand_total(cards: List[str]) -> int:
    s = sum(card_value(c) for c in cards)
    return s % 10

def is_natural(cards: List[str]) -> bool:
    t = hand_total(cards)
    return t in (8, 9)

def player_draws(player_cards: List[str]) -> bool:
    # Player draws a third card if total <= 5
    return hand_total(player_cards) <= 5

# Banker third-card rules encoded as table:
# Returns True if banker should draw given banker_total and optional player_third_card (or None)
BANKER_RULES: Dict[int, Dict] = {
    # banker_total: rule (if player_third is None -> draw if total <= X)
    0: {"draw_if_player_third": None, "draw_if_total_le": 5},
    1: {"draw_if_player_third": None, "draw_if_total_le": 5},
    2: {"draw_if_player_third": None, "draw_if_total_le": 5},
    3: {"draw_if_player_third": {"not": 8}, "draw_if_total_le": None},
    4: {"draw_if_player_third": {"in": [2,3,4,5,6,7]}, "draw_if_total_le": None},
    5: {"draw_if_player_third": {"in": [4,5,6,7]}, "draw_if_total_le": None},
    6: {"draw_if_player_third": {"in": [6,7]}, "draw_if_total_le": None},
    7: {"draw_if_player_third": None, "draw_if_total_le": None},  # stands
    8: {"draw_if_player_third": None, "draw_if_total_le": None},  # natural handled earlier
    9: {"draw_if_player_third": None, "draw_if_total_le": None},
}

def banker_draws(banker_cards: List[str], player_third_card: str = None) -> bool:
    b_total = hand_total(banker_cards)
    # Naturals handled by caller
    rule = BANKER_RULES.get(b_total, {})
    if rule.get("draw_if_total_le") is not None:
        return b_total <= rule["draw_if_total_le"]
    cond = rule.get("draw_if_player_third")
    if cond is None:
        return False
    if "not" in cond:
        # draw unless player_third_card equals the forbidden value
        if player_third_card is None:
            return True
        return card_value(player_third_card) != cond["not"]
    if "in" in cond:
        if player_third_card is None:
            return False
        return card_value(player_third_card) in cond["in"]
    return False

def resolve_hand(player_cards: List[str], banker_cards: List[str]) -> Tuple[str, Dict]:
    """
    Returns outcome: 'player'|'banker'|'tie' and diagnostics dict with draws and totals.
    Implements naturals and third-card rules deterministically.
    """
    diag = {"player_initial": player_cards.copy(), "banker_initial": banker_cards.copy()}
    # Check naturals
    if is_natural(player_cards) or is_natural(banker_cards):
        p_total = hand_total(player_cards)
        b_total = hand_total(banker_cards)
        outcome = "player" if p_total > b_total else "banker" if b_total > p_total else "tie"
        diag.update({"player_total": p_total, "banker_total": b_total, "player_drew": False, "banker_drew": False})
        return outcome, diag

    # Player draw decision
    player_drew = player_draws(player_cards)
    player_third = None
    if player_drew:
        # In simulation we expect caller to provide the third card; for rule engine we return that player should draw
        player_third = "DRAW"  # placeholder marker
    # Banker decision depends on player third card value if drawn
    banker_drew = False
    banker_third = None
    # For deterministic resolution in tests, caller will simulate third cards; here we return draw flags
    diag.update({"player_total": hand_total(player_cards), "banker_total": hand_total(banker_cards),
                 "player_drew": player_drew, "banker_drew": banker_drew, "player_third": player_third})
    # Outcome determination requires actual third cards; leave outcome as 'pending' for caller to finalize
    return "pending", diag
