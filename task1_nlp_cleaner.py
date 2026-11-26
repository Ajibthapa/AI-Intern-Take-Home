
import json
import re
from collections import Counter
from pathlib import Path


# Project paths
DATA_DIR = Path(__file__).parent / "data"
INPUT_FILE = DATA_DIR / "support_tickets.json"
OUTPUT_FILE = DATA_DIR / "cleaned_tickets.json"


# Common English stop words
STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to",
    "from", "or", "can", "how", "what", "after", "a",
    "an", "are", "in", "of", "for", "it", "this",
    "that", "with", "me", "you", "your", "be", "all",
    "have", "has", "was", "were", "get", "many"
}


def clean_tickets(tickets):
    """Remove duplicates and invalid tickets, then clean query text."""

    cleaned_tickets = []
    seen_ticket_ids = set()

    for ticket in tickets:
        ticket_id = ticket.get("ticket_id")

        # Skip duplicate ticket IDs (keep the first occurrence)
        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)

        query = ticket.get("query")

        # Skip missing, empty, or whitespace-only queries
        if not isinstance(query, str) or not query.strip():
            continue

        # Remove HTML tags and normalize whitespace
        query = re.sub(r"<[^>]+>", " ", query)
        query = " ".join(query.split())

        # Create a cleaned record without modifying the original
        cleaned_ticket = ticket.copy()
        cleaned_ticket["query"] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets


def preprocess_text(text):
    """Convert text into lowercase tokens without punctuation or stop words."""

    # Convert to lowercase
    text = text.lower()

    # Keep only alphanumeric words
    tokens = re.findall(r"\b[a-z0-9]+\b", text)

    # Remove common English stop words
    tokens = [word for word in tokens if word not in STOP_WORDS]

    return tokens


def analyze_tickets(cleaned_tickets):
    """Calculate category counts and frequent keywords."""

    category_counts = Counter()
    keyword_counts = Counter()

    tokenized_tickets = []

    for ticket in cleaned_tickets:
        category = ticket.get("category", "Unknown")
        category_counts[category] += 1

        # Preprocess the cleaned query
        tokens = preprocess_text(ticket["query"])
        keyword_counts.update(tokens)

        # Add tokens to the saved record
        tokenized_ticket = ticket.copy()
        tokenized_ticket["tokens"] = tokens

        tokenized_tickets.append(tokenized_ticket)

    # Get the five most frequent keywords
    top_keywords = keyword_counts.most_common(5)

    # Save cleaned and tokenized records
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(tokenized_tickets, file, indent=4, ensure_ascii=False)

    # Display summary statistics
    print("\n===== TICKET ANALYSIS =====")

    print("\nValid tickets per category:")
    for category, count in category_counts.items():
        print(f"{category}: {count}")

    print("\nTop 5 most frequent keywords:")
    for keyword, count in top_keywords:
        print(f"{keyword}: {count}")

    print(f"\nTotal valid tickets: {len(cleaned_tickets)}")
    print(f"Output saved to: {OUTPUT_FILE}")

    return category_counts, top_keywords


def main():
    """Load the dataset and execute the cleaning pipeline."""

    try:
        with INPUT_FILE.open("r", encoding="utf-8") as file:
            tickets = json.load(file)

        cleaned_tickets = clean_tickets(tickets)

        analyze_tickets(cleaned_tickets)

    except FileNotFoundError:
        print(f"Error: Dataset not found at {INPUT_FILE}")

    except json.JSONDecodeError as error:
        print(f"Error: Invalid JSON dataset: {error}")


if __name__ == "__main__":
    main()
