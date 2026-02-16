import re


def extract_emails_from_post(post_text: str) -> list[str]:
    """
    Extract all email addresses found in the LinkedIn post text.
    Returns a list of email addresses.
    """
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    emails = re.findall(email_pattern, post_text)
    return list(set(emails))


def extract_post_summary(post_text: str) -> str:
    """
    Clean and prepare the post text for AI processing.
    Removes excessive whitespace and normalizes the text.
    """
    # Remove multiple consecutive newlines
    cleaned = re.sub(r'\n{3,}', '\n\n', post_text.strip())
    # Remove excessive spaces
    cleaned = re.sub(r' {2,}', ' ', cleaned)
    return cleaned
