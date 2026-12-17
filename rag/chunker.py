def chunk_text(pages, chunk_size=500, overlap=50):
    chunks = []

    for page in pages:
        words = page["text"].split()
        current = []

        for word in words:
            if current and len(" ".join(current + [word])) > chunk_size:
                chunks.append({"page": page["page"], "text": " ".join(current)})

                # keep the last few words so the next chunk has some context
                kept = []
                for w in reversed(current):
                    if len(" ".join([w] + kept)) > overlap:
                        break
                    kept.insert(0, w)
                current = kept

            current.append(word)

        if current:
            chunks.append({"page": page["page"], "text": " ".join(current)})

    return chunks
