# qa-automation-suite

[![QA Automation CI](https://github.com/Harsh14-s/qa-automation-suite/actions/workflows/ci.yml/badge.svg)](https://github.com/Harsh14-s/qa-automation-suite/actions/workflows/ci.yml)

End-to-end QA automation framework combining **Playwright** UI tests, **API** contract/functional tests, and **GitHub Actions** CI execution in a single repository.

## Why This Repo Exists

Built to demonstrate production-style test automation across UI, API, and CI layers—complementing existing functional (`pytest`) and performance/load (`k6`) testing workflows with automated browser verification and continuous integration reporting.

## Tech Stack

- **UI & API Automation:** Playwright (Python / Pytest-Playwright)
- **Assertions & Test Runner:** `pytest`
- **CI/CD:** GitHub Actions (automated test runs on push & pull requests)
- **Reporting:** Playwright HTML Report & JUnit XML artifacts

## Repository Structure

```text
qa-automation-suite/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI pipeline
├── tests/
│   ├── ui/                     # End-to-end browser flows (POM-based)
│   │   └── test_smoke_ui.py
│   └── api/                    # REST API status, schema & edge-case checks
│       └── test_health_api.py
├── pages/                      # Page Object Model (POM) classes
│   └── base_page.py
├── utils/                      # API client helpers, test data & fixtures
├── conftest.py                 # Shared pytest fixtures (browser, API context)
├── pytest.ini                  # Markers, timeouts, and report configuration
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
└── README.md