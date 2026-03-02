# Wealthsimple Switch
This is an internal tool built for financial advisors to help manage and act on client mutual fund migration cases. When a client submits their fund information, the system extracts the relevant details like fund names, market values, book values, and management expense ratios, then uses an AI model to generate a plain English summary so the advisor doesn't have to parse raw data themselves. Advisors log in through a password protected dashboard where they can see all open cases at a glance, review the AI generated summary for each client, and take action by marking cases as contacted or resolved and leaving resolution notes. The dashboard also refreshes automatically every 30 seconds so advisors are always looking at the latest submissions without needing to manually reload the page.

## AI-native mutual fund migration intelligence system built with:

- Streamlit
- Claude (Anthropic API)
- SQLite
- pandas
- pdfplumber

## Setup

1. Clone repo
2. Create `.env` file:

ANTHROPIC_API_KEY=your_key_here

3. Install requirements:

pip install -r requirements.txt

4. Run:

streamlit run app.py