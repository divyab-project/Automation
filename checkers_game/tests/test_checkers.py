import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from checkers_game.pages.checkers_page import CheckersPage
import os

@pytest.fixture
def driver():
    # Use manually downloaded ChromeDriver in checkers_game folder
    chromedriver_path = "C:/Users/Balaji/Divya_Code/checkers_game/chromedriver.exe"
    if not os.path.exists(chromedriver_path):
        raise RuntimeError("ChromeDriver not found at C:/Users/Balaji/Divya_Code/checkers_game/chromedriver.exe. Download ChromeDriver version 140.x from https://chromedriver.chromium.org/downloads and place in C:/Users/Balaji/Divya_Code/checkers_game.")
    
    # Set up headless Chrome
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  # Use new headless mode
    chrome_options.add_argument("--disable-gpu")  # Recommended for headless on Windows
    chrome_options.add_argument("--window-size=1920,1080")  # Set window size
    service = Service(executable_path=chromedriver_path)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()

def test_checkers_game(driver):
    page = CheckersPage(driver)
    
    # Step 1 & 2: Navigate and confirm site is up
    page.navigate_to_game()
    assert page.is_site_up(), "Checkers site is not up"

    # Step 3: Make five legal moves, including capturing a blue piece
    moves = [
        ((75, 225), (125, 175)),  # Legal move 1
        ((125, 225), (175, 175)), # Legal move 2
        ((175, 225), (225, 125)), # Capture blue piece
        ((225, 225), (275, 175)), # Legal move 4
        ((275, 225), (325, 175))  # Legal move 5
    ]
    
    for i, (from_pos, to_pos) in enumerate(moves, 1):
        page.make_move(from_pos, to_pos)
        # Step 4: Confirm "Make a move" prompt
        assert page.is_move_prompt_displayed(), f"Move prompt not displayed after move {i}"

    # Step 5 & 6: Restart and confirm
    page.restart_game()
    assert page.is_board_reset(), "Game did not reset successfully" 