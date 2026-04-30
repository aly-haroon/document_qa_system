import fitz  # PyMuPDF
import re


def extract_text(pdf_path):
    # open doc
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()
    return full_text


def split_sentences(text):
    # sentence split
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


def search(sentences, query, top_n=5):
    # keyword match
    keywords = query.lower().split()
    scored = []

    for sentence in sentences:
        lower = sentence.lower()
        score = sum(1 for kw in keywords if kw in lower)
        if score > 0:
            scored.append((score, sentence))

    # sort by relevance
    scored.sort(key=lambda x: x[0], reverse=True)
    return [s for _, s in scored[:top_n]]


def answer(pdf_path, query):
    text = extract_text(pdf_path)
    sentences = split_sentences(text)
    results = search(sentences, query)

    if not results:
        return "No relevant content found for your query."

    return "\n\n".join(f"- {r}" for r in results)


def main():
    print("=== Document QA System ===\n")

    # get path
    pdf_path = input("Enter PDF file path: ").strip()

    try:
        # test open
        fitz.open(pdf_path)
    except Exception:
        print("Could not open the file. Check the path and try again.")
        return

    print("PDF loaded. Type your questions below. Enter 'quit' to exit.\n")

    while True:
        query = input("Your question: ").strip()
        if query.lower() in ("quit", "exit", "q"):
            print("Goodbye.")
            break
        if not query:
            continue

        print("\nAnswer:")
        print(answer(pdf_path, query))
        print()


if __name__ == "__main__":
    main()
