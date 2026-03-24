*** Settings ***
Documentation       Playwright template.

Library             Browser
Library             BrowserStackExecutor.py




*** Test Cases ***
Sample Test 1
    New Browser        chromium    headless=No
    New Context        viewport={'width': 1920, 'height': 1080}
    New Page           https://bstackdemo.com/

    Click              xpath=//*[@id="1"]/div[4]

    ${assert}=         Run Keyword And Warn On Failure
    ...                Get Element Count
    ...                xpath=//*[@id="__next"]/div/div/div[2]/div[2]/div[2]
    ...                ==
    ...                1
    SetStatus          ${assert[0]}    ${assert[1]}
    Close Browser
