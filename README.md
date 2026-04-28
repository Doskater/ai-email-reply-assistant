# AI Email Reply Assistant

A small Python portfolio project that demonstrates an AI-assisted workflow for drafting customer email replies. It uses a local mock AI function, so no real API key or external service is required.

## Business Problem

Small businesses often receive repetitive customer emails about pricing, support, bookings, refunds, and general questions. Manually sorting these messages and writing first-draft replies takes time and can delay urgent responses.

## Solution

This command-line tool reads demo customer emails from `emails.csv`, cleans the data, classifies each email, assigns a priority, and generates a professional reply draft. The output can help a business owner or assistant review and respond faster while keeping a human approval step.

## Features

- Reads customer requests from a CSV file.
- Cleans column names and text fields.
- Normalizes category and urgency values.
- Classifies emails as `pricing`, `support`, `booking`, `refund`, or `general`.
- Assigns `high`, `medium`, or `low` priority.
- Generates professional reply drafts with a local mock AI function.
- Saves reply drafts to `sample_output/reply_drafts.csv`.
- Saves a summary report to `sample_output/report.txt`.

## Tech Stack

- Python
- pandas
- CSV input and output
- Local deterministic mock AI logic

## Install Dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If pandas is already installed globally, you can also run the script directly with `python3`.

## Run the Script

```bash
python3 generate_replies.py
```

The script creates:

- `sample_output/reply_drafts.csv`
- `sample_output/report.txt`

## Example Output

Console output:

```text
Processed 6 emails.
Reply drafts saved to sample_output/reply_drafts.csv
Report saved to sample_output/report.txt
```

Example reply draft:

```text
Hi Riley Chen,

Thank you for letting us know about the issue you are experiencing. We understand this is time-sensitive and will prioritize the review. Please share any screenshots, error messages, or recent changes so our support team can investigate quickly.

Best regards,
```

Example report:

```text
AI Email Reply Assistant Report
================================
Total emails processed: 6

Count by priority:
- high: 1
- low: 3
- medium: 2

Count by email_type:
- booking: 1
- general: 1
- pricing: 1
- refund: 1
- support: 2

Number of high priority emails: 1
```

## Screenshots

![Reply drafts CSV preview](screenshots/reply-drafts.png)

![Report preview](screenshots/report.png)

## Possible Real-World Extensions

- Connect to Gmail API.
- Connect to OpenAI API.
- Save drafts directly to Gmail.
- Integrate with CRM.
- Add human approval before sending.
