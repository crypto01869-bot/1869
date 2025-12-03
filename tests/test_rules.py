# tests/test_rules.py
from backend.rules.card_values import card_value
from backend.rules.third_card_rules import hand_total, is_natural, player_draws, banker_draws, resolve_hand

def test_card_values():
    assert card_value("A") == 1
    assert card_value("5") == 5
    assert card_value("10") == 0
    assert card_value("K") == 0

def test_hand_total_and_natural():
    assert hand_total(["K", "9"]) == 9
    assert is_natural(["K", "9"]) is True
    assert is_natural(["3", "4"]) is False

def test_player_draw_rule():
    assert player_draws(["2", "3"]) is True  # total 5
    assert player_draws(["4", "4"]) is False  # total 8

def test_banker_draw_rules_simple():
    # banker total 0 should draw
    assert banker_draws(["K", "K"]) is True  # total 0 -> draw
    # banker total 7 should stand
    assert banker_draws(["4", "3"]) is False  # total 7 -> stand
