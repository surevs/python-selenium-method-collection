# Alerts

Module `selenium.webdriver.common.alert`, class `Alert`.

```python
alert = driver.switch_to.alert
# or wait for it:
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
alert = WebDriverWait(driver, 5).until(EC.alert_is_present())
```

<!-- check: selenium.webdriver.common.alert.Alert -->
| Method | Description | Usage |
|---|---|---|
| `text` | Text of the alert. | `alert.text` |
| `accept` | Clicks OK. | `alert.accept()` |
| `dismiss` | Clicks Cancel. | `alert.dismiss()` |
| `send_keys` | Types into a `prompt()` dialog. | `alert.send_keys("hello")` |
