# Deployment Guide

This guide explains how to deploy LeadHunter-Bot MVP to the Streamlit Community Cloud.

## Streamlit Community Cloud Deployment

Streamlit Community Cloud is the easiest way to deploy your Streamlit application for free.

### Prerequisites

1.  A GitHub account.
2.  Your LeadHunter-Bot code pushed to a public or private GitHub repository.
3.  A Streamlit Community Cloud account (you can sign in with GitHub).

### Steps

1.  **Log in to Streamlit Community Cloud:** Go to [share.streamlit.io](https://share.streamlit.io/) and log in.
2.  **Create a New App:** Click on the "New app" button.
3.  **Connect Repository:**
    *   **Repository:** Select your GitHub repository containing the LeadHunter-Bot code.
    *   **Branch:** Select the main branch (e.g., `main` or `feat/mvp-implementation`).
    *   **Main file path:** Enter `app.py`.
4.  **Advanced Settings (Environment Variables):** Before clicking "Deploy!", click on "Advanced settings...". Here, you will configure your environment variables (Secrets).
    *   Add the necessary environment variables in the TOML format provided. For example:
        ```toml
        MOCK_SCRAPER = "false"
        USE_PROXIES = "false"
        ```
    *   *Note: In a production environment, you want `MOCK_SCRAPER` to be false to enable live web scraping.*
5.  **Deploy:** Click "Deploy!". Streamlit will automatically install the dependencies from `requirements.txt` (this may take a few minutes as it installs Playwright and Chromium).
6.  **Playwright Dependencies Configuration (Important):** Streamlit Cloud runs on Linux and may require extra configuration to install Chromium properly. We provide a `packages.txt` file (if not created, create one in the root of your repo) with the necessary linux system libraries:
    ```
    libglib2.0-0
    libnss3
    libnspr4
    libatk1.0-0
    libatk-bridge2.0-0
    libcups2
    libdrm2
    libxkbcommon0
    libxcomposite1
    libxdamage1
    libxfixes3
    libxrandr2
    libgbm1
    libasound2
    ```
    Alternatively, ensure your Streamlit setup runs `playwright install chromium` as a pre-start step if necessary (though for Streamlit Community Cloud, adding `playwright install chromium` in a script or via Docker/`packages.txt` is crucial).

### Required Environment Variables

You must configure the following environment variables (either in Streamlit Cloud secrets or your own host):

| Variable | Description | Default |
| :--- | :--- | :--- |
| `MOCK_SCRAPER` | Set to `true` to use local mock HTML files (useful for testing). Set to `false` for live Playwright scraping. | `false` |
| `USE_PROXIES` | Reserved flag. Set to `true` to enable proxy rotation (requires proxy configuration logic implementation). | `false` |
