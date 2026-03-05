def build_context(results):
    context = ""
    for r in results:
        context += f"""
        Title: {r['title']}
        Content: {r['content']}
        URL: {r['url']}
        \n\n
        """
    return context