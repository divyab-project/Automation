import pytest
from card_game.models.deck import Deck

@pytest.fixture
def deck():
    return Deck()

def test_card_game(deck):
    # Step 1 & 2: Confirm API is up
    assert deck.is_api_up(), "Deck of Cards API is not up"

    # Step 3: Create a new deck
    assert deck.create_deck(), "Failed to create a new deck"

    # Step 4: Shuffle the deck
    assert deck.shuffle_deck(), "Failed to shuffle the deck"

    # Step 5: Deal three cards to each player
    player1_cards = deck.deal_cards(3)
    player2_cards = deck.deal_cards(3)
    assert len(player1_cards) == 3, "Player 1 did not receive 3 cards"
    assert len(player2_cards) == 3, "Player 2 did not receive 3 cards"

    # Step 6 & 7: Check for blackjack
    player1_score = deck.calculate_score(player1_cards)
    player2_score = deck.calculate_score(player2_cards)

    if player1_score == 21:
        print("Player 1 has Blackjack!")
    if player2_score == 21:
        print("Player 2 has Blackjack!")
    if player1_score != 21 and player2_score != 21:
        print("No player has Blackjack.")