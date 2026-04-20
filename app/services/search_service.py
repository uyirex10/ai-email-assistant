from app.caching.cache import Cache


class SearchService:
    def __init__(self):
        self.cache = Cache()

    def search(self, keyword=None, category=None, priority=None):
        """
        Search emails using filters.
        """
        return self.cache.search(
            keyword=keyword,
            category=category,
            priority=priority
        )