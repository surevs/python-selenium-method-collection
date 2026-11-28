# Waits and select boxes

## Explicit waits

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

wait = WebDriverWait(driver, timeout=10)
button = wait.until(EC.element_to_be_clickable((By.ID, "save")))
```

<!-- check: selenium.webdriver.support.wait.WebDriverWait -->
| Method | Description | Usage |
|---|---|---|
| `until` | Polls until the condition returns something truthy, then returns it; raises `TimeoutException` otherwise. | `wait.until(EC.title_is("Home"))` |
| `until_not` | Polls until the condition returns something falsy. | `wait.until_not(EC.visibility_of(spinner))` |

`WebDriverWait(driver, timeout, poll_frequency=0.5, ignored_exceptions=None)`.
Any callable that takes the driver works as a condition:
`wait.until(lambda d: d.find_element(By.ID, "total").text != "")`.

<!-- check: selenium.webdriver.support.expected_conditions -->
### Expected conditions

Conditions ending in `_located` take a locator tuple such as `(By.ID, "save")`;
the others take an element.

| Condition | Waits until | Usage |
|---|---|---|
| `presence_of_element_located` | the element is in the DOM | `EC.presence_of_element_located((By.ID, "x"))` |
| `visibility_of_element_located` | the element is in the DOM and visible | `EC.visibility_of_element_located((By.ID, "x"))` |
| `visibility_of` | a found element is visible | `EC.visibility_of(el)` |
| `invisibility_of_element_located` | the element is hidden or gone | `EC.invisibility_of_element_located((By.ID, "spinner"))` |
| `element_to_be_clickable` | the element is visible and enabled | `EC.element_to_be_clickable((By.ID, "save"))` |
| `staleness_of` | an element is detached from the DOM | `EC.staleness_of(old_row)` |
| `text_to_be_present_in_element` | the element's text contains a string | `EC.text_to_be_present_in_element((By.ID, "msg"), "Saved")` |
| `title_is` | the title equals a string | `EC.title_is("Home")` |
| `title_contains` | the title contains a string | `EC.title_contains("Home")` |
| `url_contains` | the URL contains a string | `EC.url_contains("/dashboard")` |
| `url_to_be` | the URL equals a string | `EC.url_to_be("https://example.com/")` |
| `number_of_windows_to_be` | that many windows are open | `EC.number_of_windows_to_be(2)` |
| `new_window_is_opened` | a window opened beyond the given handles | `EC.new_window_is_opened(handles)` |
| `frame_to_be_available_and_switch_to_it` | a frame exists, then switches to it | `EC.frame_to_be_available_and_switch_to_it("editor")` |
| `alert_is_present` | an alert is open, then returns it | `EC.alert_is_present()` |
| `any_of` | any of several conditions holds | `EC.any_of(EC.title_is("A"), EC.title_is("B"))` |
| `all_of` | all of several conditions hold | `EC.all_of(c1, c2)` |
| `none_of` | none of several conditions holds | `EC.none_of(c1, c2)` |

## Select boxes

```python
from selenium.webdriver.support.select import Select

country = Select(driver.find_element(By.ID, "country"))
country.select_by_visible_text("India")
```

<!-- check: selenium.webdriver.support.select.Select -->
| Method | Description | Usage |
|---|---|---|
| `options` | All `<option>` elements. | `country.options` |
| `first_selected_option` | The selected option. | `country.first_selected_option.text` |
| `all_selected_options` | Every selected option (multi-select). | `country.all_selected_options` |
| `select_by_visible_text` | Selects by the option's text. | `country.select_by_visible_text("India")` |
| `select_by_value` | Selects by `value` attribute. | `country.select_by_value("IN")` |
| `select_by_index` | Selects by position, from 0. | `country.select_by_index(0)` |
| `deselect_all` | Clears a multi-select. | `tags.deselect_all()` |
| `deselect_by_visible_text` | Deselects by text. | `tags.deselect_by_visible_text("Draft")` |
| `deselect_by_value` | Deselects by value. | `tags.deselect_by_value("draft")` |
| `deselect_by_index` | Deselects by position. | `tags.deselect_by_index(0)` |
