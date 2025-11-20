class RevisionAgent:
    def __init__(self):
        # simple in-memory store (session only)
        if not hasattr(RevisionAgent, "_store"):
            RevisionAgent._store = []
        self.store = RevisionAgent._store

    def add(self, word, meaning):
        self.store.append({"word": word, "meaning_en": meaning})

    def get_all(self):
        return list(self.store)
