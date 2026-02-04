import os

from pymupdf4llm import to_markdown  # type: ignore[import-not-found]

from src.storage.mongodb import get_db  # type: ignore[attr-defined]

REPORTS_DIR = "reports"
KEYWORDS = ["suspicious", "illegal", "conspiracy", "dissent"]


def main() -> None:
    db = get_db()
    collection = db.reports
    collection.create_index([("text", "text")])

    for file in os.listdir(REPORTS_DIR):
        if not file.endswith(".pdf"):
            continue

        path = os.path.join(REPORTS_DIR, file)
        text = to_markdown(path)

        chunks = [text[i : i + 500] for i in range(0, len(text), 400)]

        for chunk in chunks:
            collection.insert_one({"text": chunk})

    for word in KEYWORDS:
        print(f"\nResults for '{word}':")
        for doc in collection.find({"$text": {"$search": word}}).limit(3):
            print(doc["text"][:300])


if __name__ == "__main__":
    main()

