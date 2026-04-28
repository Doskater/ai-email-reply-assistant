# Project: AI Email Reply Assistant

Build a small portfolio project that demonstrates an AI-assisted workflow for customer email replies.

Goal:
Create a Python command-line tool that reads customer email requests from a CSV file, classifies each email, assigns priority, and generates a professional reply draft using a local mock AI function.

This is a portfolio demo for small business automation. Do not use a real OpenAI API key in this version.

Tech requirements:
- Use Python.
- Use pandas.
- No external APIs.
- No database.
- Keep the project simple, clean, and easy to run from the command line.

Input file:
- emails.csv

Input columns:
- email_id
- customer_name
- customer_email
- subject
- message
- category
- urgency

The input CSV should include realistic demo emails from small business customers:
- pricing question
- support issue
- booking request
- refund request
- general inquiry
- urgent request

Script requirements:
Create a script called generate_replies.py that:

1. Reads emails.csv.
2. Cleans column names:
   - strip spaces
   - lowercase
   - replace spaces with underscores
3. Removes fully empty rows.
4. Strips extra spaces from all text fields.
5. Normalizes category and urgency to lowercase.
6. Classifies email type based on subject/message:
   - pricing
   - support
   - booking
   - refund
   - general
7. Assigns priority:
   - high if urgency is high or message contains urgent, asap, emergency, immediately
   - medium if urgency is medium or category is support/refund
   - low otherwise
8. Generates a professional reply draft using a local mock AI function.
   The reply should:
   - greet the customer by name
   - acknowledge their request
   - sound professional and helpful
   - include a suggested next step
   - end with "Best regards,"
9. Saves output to sample_output/reply_drafts.csv with columns:
   - email_id
   - customer_name
   - customer_email
   - subject
   - email_type
   - priority
   - reply_draft
10. Generates sample_output/report.txt with:
   - total emails processed
   - count by priority
   - count by email_type
   - number of high priority emails

Project files:
- generate_replies.py
- emails.csv
- requirements.txt
- README.md
- sample_output/reply_drafts.csv
- sample_output/report.txt

README should include:
- project overview
- business problem
- solution
- features
- tech stack
- how to install dependencies
- how to run the script
- example output
- screenshots section with placeholder image links:
  - screenshots/reply-drafts.png
  - screenshots/report.png
- possible real-world extensions:
  - connect to Gmail API
  - connect to OpenAI API
  - save drafts directly to Gmail
  - integrate with CRM
  - add human approval before sending

Also create:
- .gitignore for Python, .venv, __pycache__, .DS_Store, and local generated files if needed.
- screenshots folder with .gitkeep.

Important:
- Do not include real personal data.
- Use safe demo emails only.
- Make the project portfolio-ready.
- After creating the project, run the script once and place example outputs in sample_output/.
