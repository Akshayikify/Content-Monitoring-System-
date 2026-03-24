def calc_score(keyword,content):
    keyword_lower=keyword.lower()
    title=content.title.lower()
    body=content.body.lower()
    if keyword_lower in title:
        if keyword_lower==title:
            return 100
        return 70
    elif keyword_lower in body:
        return 40
    return 0