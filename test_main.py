# USER STORY:
# As a User,
# I want to be able to set up and remove timers
# so that I can time more than one thing at the same time

# ACCEPTANCE CRITERIA:
# A1. The user should be able to set up a new timer by clicking on the "Add timer" button
# A2. When a timer is set up it should be shown on the website as a widget with standard value 15:00 minutes
#       - First timer widget should be placed at the top of the website
#       - every new timer is then placed below the last one in a list
# A3. There should be a button with a trash can icon on every timer widget that is set up
# A4. When the user clicks on the trash can icon the widget should be removed

# TEST SCENARIO:
# 1. Navigate to https://lejonmanen.github.io/timer-vue/
# 2. Click on "Add timer"
# 3. Verify that timer is shown as 15 minutes
# 4. Set up more timers widgets
# 5. Verify that each new timer widget is placed below the last
# 6. Click on trash icon button of one of the widgets
# 7. Verify that the widget is removed

import re
from playwright.sync_api import Page, expect

def navigate_to_website(page: Page):
    page.goto("https://lejonmanen.github.io/timer-vue/")

def test_setup_timer(page: Page):
    #Go to website
    navigate_to_website(page)

    #Click on "Add timer"
    page.get_by_role("button").get_by_text(re.compile("add timer", re.IGNORECASE)).click()

    #Verify that there is 1 timer and that it displays 15 minutes
    timers = page.locator(".timer")
    expect(timers).to_have_count(1)
    expect(timers.first.locator(".time")).to_have_text("15:00")

def test_setup_more_timers(page: Page):
    #Go to website
    navigate_to_website(page)

    #Add more timers
    add = page.get_by_role("button").get_by_text(re.compile("add timer", re.IGNORECASE))
    add.click()
    add.click()
    add.click()

    #Verify that there are three timers
    timers = page.locator(".timer")
    expect(timers).to_have_count(3)
    expect(timers.nth(0).locator(".time")).to_have_text("15:00")
    expect(timers.nth(1).locator(".time")).to_have_text("15:00")
    expect(timers.nth(2).locator(".time")).to_have_text("15:00")

def test_remove_timer(page: Page):
    #Go to website
    navigate_to_website(page)

    #Add two timers
    add = page.get_by_role("button").get_by_text(re.compile("add timer", re.IGNORECASE))
    add.click()
    add.click()

    #Verify that there are two timers
    timers = page.locator(".timer")
    expect(timers).to_have_count(2)

    #Click on trash icon
    timers.nth(0).locator(".icon.close").click()

    #Verify that there is 1 timer
    expect(page.locator(".timer")).to_have_count(1)
