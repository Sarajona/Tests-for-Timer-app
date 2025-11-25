# USER STORY:
# As a User,
# I want to be able to set up and remove timers
# so that I can time more than one thing at the same time

# ACCEPTANCE CRITERIA:
# A1. The user should be able to create a timer widget with a header, a start button and a reset button
# A2. The user should be able to create a note widget with a text box that says "Click to change text"
# A3. The user should be able to remove both timer and note widgets
# A4. The user should be able to move a widget up in the vertical list of timers
#

# TEST SCENARIO:
# 1. Navigate to https://lejonmanen.github.io/timer-vue/
# 2. Click on "Add timer"
# 3. Verify that a timer has been created with a header that says "Break", a start button and a reset button [A1]
# 4. Click on "Add note"
# 5. Verify that a text box widget has been created with a text that says "Click to change text" [A2]
# 6. Click on the arrow button on the bottom widget
# 7. Verify that the widget has moved one place up [A3]
# 8. Click on the delete button on the timer widget
# 9. Verify that the timer widget is gone [A4]
# 10. Click on the delete button on the note widget
# 11. Verify that the note widget is gone [A4]

from playwright.sync_api import Page, expect

def navigate_to_website(page: Page):
    page.goto("https://lejonmanen.github.io/timer-vue/")

def test_create_and_delete_widgets(page: Page):
    # 1. Navigate to website
    navigate_to_website(page)
    page.set_default_timeout(100)

    #2. Click on "Add timer"
    page.get_by_role("button").get_by_text("Add timer").click()

    #3. Verify that a timer has been created with a header, a start button and a reset button [A1]
    start_button = page.get_by_role("button").get_by_text("Start")
    expect(start_button).to_be_visible()

    reset_button = page.get_by_role("button").get_by_text("Reset")
    expect(reset_button).to_be_visible()

    expect(page.get_by_role("heading", name="Break")).to_be_visible()

    # 4. Click on "Add note"
    page.get_by_role("button").get_by_text("Add note").click()

    # 5. Verify that a text box widget has been created with a text that says "Click to change text" [A2]
    note_widget = page.get_by_text("Click to change text")
    expect(note_widget).to_be_visible()

    # 6. Click on the arrow button on the note widget
    widgets = page.locator("div.widget")
    lower_widget = widgets.nth(-1)
    lower_widget.locator("svg.svg-up-arrow").click()

    # 7. Verify that the widget has moved one place up [A3]
    note_widget = widgets.nth(0).get_by_text("Click to change text")
    expect(note_widget).to_be_visible()

    # 8. Click on the delete button on the timer widget
    remove_button = page.locator("div.icon.close")
    remove_button.nth(-1).click()

    # 9. Verify that the timer widget is gone [A4]
    timer = page.locator("div.timer.paused")
    expect(timer).not_to_be_visible()

    # 10. Click on the delete button on the note widget
    remove_button = page.locator("div.icon.close")
    remove_button.nth(-1).click()

    # 11. Verify that the note widget is gone [A4]
    note_widget =page.locator("div.note")
    expect(note_widget).not_to_be_visible()

