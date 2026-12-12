def noteEntity(item) -> dict:
    return {
        "_id": str(item["_id"]),
        "title": item["titel"],
        "desc": item["desc"],
        "important": item["important"],
    }

def notesEntity(items) -> list:
    return [noteEntity(item) for item in items]