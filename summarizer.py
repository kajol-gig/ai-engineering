def summarizer_text(text):
    sentences = text.split('.')
    sentences = [s.strip() for s in sentences if s.strip()]
    summary = sentences[:3]
    result = ".".join(summary)
    return result