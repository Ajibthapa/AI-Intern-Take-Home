
import logging
import requests


# API configuration
API_URL = "https://jsonplaceholder.typicode.com/posts"
TIMEOUT = 10


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def get_fallback_documents():
    """Return two mock documents if the API request fails."""

    logger.warning("Using fallback documents.")

    mock_posts = [
        {
            "doc_id": 1001,
            "title": "Python Basics",
            "content": "Python is a programming language used for automation and AI development."
        },
        {
            "doc_id": 1002,
            "title": "Introduction to APIs",
            "content": "An API allows different software applications to communicate with each other."
        }
    ]

    documents = []

    for post in mock_posts:
        document = {
            "doc_id": post["doc_id"],
            "title": post["title"],
            "content": post["content"],
            "word_count": len(post["content"].split())
        }

        documents.append(document)

    return documents


def fetch_posts():
    """Fetch the first five posts and transform them into clean documents."""

    logger.info("Starting API request: %s", API_URL)

    try:
        # Send GET request with a 10-second timeout
        response = requests.get(API_URL, timeout=TIMEOUT)

        # Raise an exception for unsuccessful HTTP responses
        response.raise_for_status()

        # Convert the response into JSON
        posts = response.json()

        if not isinstance(posts, list):
            raise ValueError("Unexpected API response: expected a list.")

        # Extract and transform the first five posts
        documents = []

        for post in posts[:5]:
            content = post["body"].replace("\n", " ").strip()

            document = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": content,
                "word_count": len(post["body"].split())
            }

            documents.append(document)

        logger.info(
            "API request successful. Retrieved %d documents.",
            len(documents)
        )

        return documents

    except requests.exceptions.Timeout:
        logger.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logger.error("Unable to connect to the API.")

    except requests.exceptions.HTTPError as error:
        logger.error("HTTP error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logger.error("API request failed: %s", error)

    except (ValueError, KeyError, TypeError) as error:
        logger.error("Invalid API response: %s", error)

    # Return fallback data if the API request fails
    return get_fallback_documents()


def main():
    """Execute the API client and display the retrieved documents."""

    documents = fetch_posts()

    print("\n===== API CLIENT RESULTS =====")

    for document in documents:
        print(document)

    print(f"\nTotal documents retrieved: {len(documents)}")


if __name__ == "__main__":
    main()
