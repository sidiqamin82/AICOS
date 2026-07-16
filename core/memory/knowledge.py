class KnowledgeMemory:

    def __init__(self):

        self._items = []

    def add(self, item):

        self._items.append(item)

    def get(self, index):

        return self._items[index]

    def all(self):

        return list(self._items)

    def remove(self, index):

        self._items.pop(index)

    def clear(self):

        self._items.clear()

    def size(self):

        return len(self._items)