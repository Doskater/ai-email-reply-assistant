"""Generate professional reply drafts for demo customer emails."""

from pathlib import Path

import pandas as pd
from pandas.api.types import is_object_dtype, is_string_dtype


INPUT_FILE = Path("emails.csv")
OUTPUT_DIR = Path("sample_output")
REPLY_DRAFTS_FILE = OUTPUT_DIR / "reply_drafts.csv"
REPORT_FILE = OUTPUT_DIR / "report.txt"

HIGH_PRIORITY_TERMS = ("urgent", "asap", "emergency", "immediately")
EMAIL_TYPE_KEYWORDS = {
    "pricing": ("price", "pricing", "quote", "cost", "rates", "package"),
    "support": ("support", "issue", "problem", "error", "not working", "trouble"),
    "booking": ("book", "booking", "appointment", "schedule", "reservation", "available"),
    "refund": ("refund", "cancel", "cancellation", "money back", "return"),
}


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize CSV column names."""
    df = df.copy()
    df.columns = [
        column.strip().lower().replace(" ", "_")
        for column in df.columns
    ]
    return df


def clean_text_fields(df: pd.DataFrame) -> pd.DataFrame:
    """Trim whitespace from string columns and normalize selected fields."""
    df = df.copy()
    text_columns = [
        column
        for column in df.columns
        if is_object_dtype(df[column]) or is_string_dtype(df[column])
    ]

    for column in text_columns:
        df[column] = df[column].fillna("").astype(str).str.strip()

    for column in ("category", "urgency"):
        if column in df.columns:
            df[column] = df[column].str.lower()

    return df


def classify_email(row: pd.Series) -> str:
    """Classify email type using simple local keyword matching."""
    subject = row.get("subject", "")
    message = row.get("message", "")
    category = row.get("category", "")
    text = f"{subject} {message} {category}".lower()

    for email_type, keywords in EMAIL_TYPE_KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            return email_type

    return "general"


def assign_priority(row: pd.Series) -> str:
    """Assign priority from urgency, category, and message content."""
    urgency = row.get("urgency", "").lower()
    category = row.get("category", "").lower()
    message = row.get("message", "").lower()

    if urgency == "high" or any(term in message for term in HIGH_PRIORITY_TERMS):
        return "high"
    if urgency == "medium" or category in ("support", "refund"):
        return "medium"
    return "low"


def mock_ai_reply(row: pd.Series) -> str:
    """Create a deterministic local reply draft without external APIs."""
    name = row.get("customer_name", "there") or "there"
    email_type = row.get("email_type", "general")
    priority = row.get("priority", "low")

    acknowledgements = {
        "pricing": "Thank you for reaching out about our pricing options.",
        "support": "Thank you for letting us know about the issue you are experiencing.",
        "booking": "Thank you for your interest in scheduling a booking with us.",
        "refund": "Thank you for contacting us about your refund request.",
        "general": "Thank you for getting in touch with us.",
    }
    next_steps = {
        "pricing": "A team member can send over the most relevant package details and answer any questions about the best fit for your needs.",
        "support": "Please share any screenshots, error messages, or recent changes so our support team can investigate quickly.",
        "booking": "Please send your preferred dates and times, and we will confirm the earliest available option.",
        "refund": "Please provide your order number or booking reference so we can review the request and explain the next steps.",
        "general": "A team member will review your message and follow up with the right information shortly.",
    }

    priority_note = ""
    if priority == "high":
        priority_note = " We understand this is time-sensitive and will prioritize the review."

    return (
        f"Hi {name},\n\n"
        f"{acknowledgements[email_type]}{priority_note} "
        f"{next_steps[email_type]}\n\n"
        "Best regards,"
    )


def build_report(df: pd.DataFrame) -> str:
    """Build a plain-text processing summary."""
    priority_counts = df["priority"].value_counts().sort_index()
    email_type_counts = df["email_type"].value_counts().sort_index()
    high_priority_count = int((df["priority"] == "high").sum())

    lines = [
        "AI Email Reply Assistant Report",
        "================================",
        f"Total emails processed: {len(df)}",
        "",
        "Count by priority:",
    ]
    lines.extend(
        f"- {priority}: {count}"
        for priority, count in priority_counts.items()
    )
    lines.extend(["", "Count by email_type:"])
    lines.extend(
        f"- {email_type}: {count}"
        for email_type, count in email_type_counts.items()
    )
    lines.extend(["", f"Number of high priority emails: {high_priority_count}"])

    return "\n".join(lines) + "\n"


def main() -> None:
    """Read demo emails, generate reply drafts, and save outputs."""
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT_FILE}")

    df = pd.read_csv(INPUT_FILE)
    df = clean_columns(df)
    df = df.dropna(how="all")
    df = clean_text_fields(df)

    df["email_type"] = df.apply(classify_email, axis=1)
    df["priority"] = df.apply(assign_priority, axis=1)
    df["reply_draft"] = df.apply(mock_ai_reply, axis=1)

    output_columns = [
        "email_id",
        "customer_name",
        "customer_email",
        "subject",
        "email_type",
        "priority",
        "reply_draft",
    ]

    OUTPUT_DIR.mkdir(exist_ok=True)
    df[output_columns].to_csv(REPLY_DRAFTS_FILE, index=False)
    REPORT_FILE.write_text(build_report(df), encoding="utf-8")

    print(f"Processed {len(df)} emails.")
    print(f"Reply drafts saved to {REPLY_DRAFTS_FILE}")
    print(f"Report saved to {REPORT_FILE}")


if __name__ == "__main__":
    main()
