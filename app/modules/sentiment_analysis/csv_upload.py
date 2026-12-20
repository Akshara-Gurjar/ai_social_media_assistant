"""CSV parsing and validation for batch sentiment analysis."""

import csv
import io

MAX_CSV_BYTES = 2 * 1024 * 1024
MAX_COMMENTS = 100
MIN_COMMENT_LENGTH = 2
MAX_COMMENT_LENGTH = 5000


def parse_comments_csv(content: bytes) -> list[str]:
    """Return validated comments from a CSV containing a `comment` column."""
    if not content:
        raise ValueError("The uploaded CSV file is empty.")
    if len(content) > MAX_CSV_BYTES:
        raise ValueError("CSV file exceeds the 2 MB size limit.")

    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError("CSV must use UTF-8 encoding.") from exc

    try:
        reader = csv.DictReader(io.StringIO(decoded))
        if not reader.fieldnames:
            raise ValueError("CSV must contain a header row with a 'comment' column.")

        normalized_headers = {header.strip().lower() for header in reader.fieldnames if header}
        if "comment" not in normalized_headers:
            raise ValueError("Required CSV column 'comment' was not found.")

        comment_header = next(
            header for header in reader.fieldnames
            if header and header.strip().lower() == "comment"
        )
        comments = []
        for row_number, row in enumerate(reader, start=2):
            value = (row.get(comment_header) or "").strip()
            if not value:
                continue
            if len(value) < MIN_COMMENT_LENGTH:
                raise ValueError(f"Comment on CSV row {row_number} must contain at least 2 characters.")
            if len(value) > MAX_COMMENT_LENGTH:
                raise ValueError(f"Comment on CSV row {row_number} exceeds 5000 characters.")
            comments.append(value)
            if len(comments) > MAX_COMMENTS:
                raise ValueError("CSV can contain a maximum of 100 non-empty comments.")

    except csv.Error as exc:
        raise ValueError("The uploaded CSV file could not be read.") from exc

    if not comments:
        raise ValueError("CSV must contain at least one non-empty comment.")
    return comments
