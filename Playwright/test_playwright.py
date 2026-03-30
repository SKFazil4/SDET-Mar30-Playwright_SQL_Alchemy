import os
from playwright.sync_api import Playwright


def test_choose_file(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #step 1
    page.goto("https://demoqa.com/upload-download")

    #step2
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "SDET_plan.pdf")

    page.set_input_files("#uploadFile", file_path)

    input_files = page.locator("#uploadFile").input_value()
    assert "SDET_plan.pdf" in input_files
