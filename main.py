import json
from app.services.email_service import EmailService
from app.services.search_service import SearchService


def load_emails(file_path):
    with open(file_path, "r") as file:
        return json.load(file)


def main():
    service = EmailService()
    search_service = SearchService()

    emails = load_emails("data/emails.json")

    # Process emails
    for email in emails:
        service.process_email(email)

    print("\n=== SEARCH RESULTS (keyword='urgent') ===")
    results = search_service.search(keyword="urgent")

    for r in results:
        print("\n--- EMAIL ---")
        print(r["email"])
        print("--- RESULT ---")
        print(r["result"])


if __name__ == "__main__":
    main()