def create_flag(existing_flag,content):
    if not existing_flag:
        return True
    if existing_flag.status!='irrelevant':
        return True
    if not existing_flag.last_reviewed_at:
        return True
    if content.last_updated>existing_flag.last_reviewed_at:
        return True
    return False