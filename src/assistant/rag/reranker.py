def top_chunks(scored_chunks, limit=2):
    ranked = sorted(scored_chunks, key=lambda item: item[0], reverse=True)
    return [chunk for _, chunk in ranked[:limit]]
