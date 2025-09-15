import requests
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Deck:
    def __init__(self):
        self.base_url = "https://deckofcardsapi.com/api/deck"
        self.deck_id = None

    def is_api_up(self):
        try:
            logger.info("Checking API status at %s", self.base_url)
            response = requests.get(self.base_url, timeout=10)
            logger.info("API response status: %d", response.status_code)
            return response.status_code == 200
        except requests.exceptions.RequestException as e:
            logger.error("API request failed: %s", str(e))
            return False

    def create_deck(self):
        try:
            logger.info("Creating new deck")
            response = requests.get(f"{self.base_url}/new/", timeout=10)
            if response.status_code == 200:
                self.deck_id = response.json()["deck_id"]
                logger.info("Deck created with ID: %s", self.deck_id)
                return True
            else:
                logger.error("Failed to create deck, status: %d", response.status_code)
                return False
        except requests.exceptions.RequestException as e:
            logger.error("Deck creation request failed: %s", str(e))
            return False

    def shuffle_deck(self):
        if not self.deck_id:
            return False
        try:
            logger.info("Shuffling deck %s", self.deck_id)
            response = requests.get(f"{self.base_url}/{self.deck_id}/shuffle/", timeout=10)
            logger.info("Shuffle response status: %d", response.status_code)
            return response.status_code == 200
        except requests.exceptions.RequestException as e:
            logger.error("Shuffle request failed: %s", str(e))
            return False

    def deal_cards(self, count):
        if not self.deck_id:
            return []
        try:
            logger.info("Dealing %d cards from deck %s", count, self.deck_id)
            response = requests.get(f"{self.base_url}/{self.deck_id}/draw/?count={count}", timeout=10)
            if response.status_code == 200:
                cards = response.json()["cards"]
                logger.info("Dealt %d cards", len(cards))
                return cards
            else:
                logger.error("Deal request failed, status: %d", response.status_code)
                return []
        except requests.exceptions.RequestException as e:
            logger.error("Deal request failed: %s", str(e))
            return []

    def calculate_score(self, cards):
        score = 0
        aces = 0
        for card in cards:
            value = card["value"]
            if value in ["KING", "QUEEN", "JACK"]:
                score += 10
            elif value == "ACE":
                aces += 1
            else:
                score += int(value)
        
        # Handle aces: Use 11 unless it busts, then use 1
        for _ in range(aces):
            if score + 11 <= 21:
                score += 11
            else:
                score += 1
        return score