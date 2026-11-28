# Python Selenium method collection

All the Python Selenium methods you reach for, at a glance, grouped by module.
Updated for Selenium 4; every name in these tables is checked against the
latest Selenium release in CI, so the docs fail loudly when Selenium changes.

- [WebDriver](webdriver-methods.md)
  - [Finding elements](webdriver-methods.md#finding-elements) and [relative locators](webdriver-methods.md#relative-locators)
  - [General](webdriver-methods.md#general)
  - [Windows and tabs](webdriver-methods.md#windows-and-tabs)
  - [Switching context](webdriver-methods.md#switching-context)
  - [Navigation](webdriver-methods.md#navigation)
  - [Cookies](webdriver-methods.md#cookies)
  - [Timeouts](webdriver-methods.md#timeouts)
  - [Screenshots](webdriver-methods.md#screenshots)
  - [Removed in Selenium 4](webdriver-methods.md#removed-in-selenium-4)
- [WebElement](element-methods.md)
- [Waits and select boxes](waits.md)
- [Alerts](alert-methods.md)
- [Action chains](Action_Chains_Methods.md)

## Quick start

```sh
pip install selenium
```

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()  # Selenium Manager downloads a matching driver
driver.get("https://example.com")
print(driver.find_element(By.TAG_NAME, "h1").text)
driver.quit()
```

Selenium 4.6 and later find or download the browser driver for you, so there
is no `executable_path` and no separate driver download.

## Check the docs yourself

```sh
pip install -U selenium
python tools/check_methods.py
```

Feedback and pull requests are welcome.
