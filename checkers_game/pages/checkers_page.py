from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CheckersPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.gamesforthebrain.com/game/checkers/"
        self.board_canvas = (By.TAG_NAME, "canvas")
        self.move_prompt = (By.XPATH, "//p[contains(text(), 'Make a move')]")
        self.restart_link = (By.XPATH, "//a[text()='Restart...']")

    def navigate_to_game(self):
        logger.info("Navigating to %s", self.url)
        self.driver.get(self.url)

    def is_site_up(self):
        try:
            logger.info("Checking if canvas is present")
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located(self.board_canvas)
            )
            logger.info("Canvas found, site is up")
            return True
        except Exception as e:
            logger.error("Failed to find canvas: %s", str(e))
            return False

    def make_move(self, from_pos, to_pos):
        logger.info("Making move from %s to %s", from_pos, to_pos)
        canvas = self.driver.find_element(*self.board_canvas)
        action = ActionChains(self.driver)
        action.move_to_element_with_offset(canvas, from_pos[0], from_pos[1]).click().perform()
        action.move_to_element_with_offset(canvas, to_pos[0], to_pos[1]).click().perform()

    def is_move_prompt_displayed(self):
        try:
            logger.info("Checking if move prompt is displayed")
            return WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(self.move_prompt)
            ).is_displayed()
        except Exception as e:
            logger.error("Move prompt not displayed: %s", str(e))
            return False

    def restart_game(self):
        logger.info("Clicking restart link")
        self.driver.find_element(*self.restart_link).click()

    def is_board_reset(self):
        logger.info("Checking if board is reset")
        return self.is_move_prompt_displayed() 