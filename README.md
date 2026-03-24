# BrowserStack SDK — Playwright with Robot Framework

Run your existing Playwright + Robot Framework tests on BrowserStack Automate using the BrowserStack SDK — with minimal configuration changes and built-in Accessibility testing support.

---

## Prerequisites

Ensure your test environment has the `robotframework-browser` dependency installed and imported in all test and resource files:

```robot
*** Settings ***
Library    Browser
```

---

## Installation

Install the BrowserStack SDK via pip:

```bash
python3 -m pip install browserstack-sdk
```

---

## Configuration

Set up the `browserstack.yml` configuration file using your BrowserStack credentials:

```bash
browserstack-sdk setup --username "YOUR_USERNAME" --key "YOUR_ACCESS_KEY"
```

This generates a `browserstack.yml` file in your project root. A typical configuration looks like:

```yaml
userName: "YOUR_USERNAME"
accessKey: "YOUR_ACCESS_KEY"

browsers:
  - browser: chrome
    os: Windows
    osVersion: 11
    browserVersion: latest

buildName: "My Playwright Robot Build"
projectName: "My Project"
```

---

## Running Tests

Execute your Robot Framework tests via the BrowserStack SDK using the following command:

```bash
browserstack-sdk robot <path-to-tests>/<test_name>.robot
```

**Example:**

```bash
browserstack-sdk robot tests/login_tests.robot
```

Your tests will now run on BrowserStack Automate and results will be visible in your [BrowserStack Automate dashboard](https://automate.browserstack.com).

---

## Accessibility Testing

BrowserStack supports automated Accessibility testing for Desktop browsers. To enable it, add the following flag to your `browserstack.yml`:

```yaml
accessibility: true
```

### Requirements for Accessibility Testing

| Requirement | Details                      |
| ----------- | ---------------------------- |
| Platform    | Desktop only (Mac & Windows) |
| Browser     | Chrome 100 and above         |
| Plan        | Paid plans only              |

> **Important:** Accessibility testing currently runs only on Desktop (Mac & Windows) with Chrome 100 and above on Automate..

---

## Full Example: `browserstack.yml` with Accessibility

```yaml
userName: "YOUR_USERNAME"
accessKey: "YOUR_ACCESS_KEY"

browsers:
  - browser: chrome
    os: Windows
    osVersion: 11
    browserVersion: latest

buildName: "Accessibility Test Build"
projectName: "My Project"

accessibility: true
```

---

## Summary

| Step                 | Command / Action                                      |
| -------------------- | ----------------------------------------------------- |
| Install SDK          | `python3 -m pip install browserstack-sdk`             |
| Configure            | `browserstack-sdk setup --username "..." --key "..."` |
| Run tests            | `browserstack-sdk robot <path>/<test>.robot`          |
| Enable Accessibility | Add `accessibility: true` in `browserstack.yml`       |

---

## Support

For questions or to start your POC for Accessibility testing, please contact [BrowserStack Support](https://www.browserstack.com/contact).
