class HashSet:

    def __init__(self, max_size=10):
        self.max_size = max_size
        self.table = [None] * max_size
        self.deleted = [False] * max_size
        self.count = 0

    def add(self, item):
        # kijk of de collectie vol is
        if self.count >= self.max_size:
            raise ValueError("HashSet is vol")

        # startindex
        index = hash(item) % self.max_size

        # loopt tot een vakje bezet is (None of deleted)
        while self.table[index] is not None and not self.deleted[index]:
            if self.table[index] == item:
                return -1
            print(index)
            index = (index + 1) % self.max_size

        # zet index op de gevonden lege plaats, haalt V-vlag weg, verhoogt count met 1 en geeft index terug
        self.table[index] = item
        self.deleted[index] = False
        self.count += 1
        return index

    def index_of(self, item):
        # startindex
        index = hash(item) % self.max_size

        for _ in range(self.max_size):
            if self.table[index] == item and not self.deleted[index]:
                return index
            if self.table[index] is None:
                return -1

            print(index)
            index = (index + 1) % self.max_size

        return -1

    def delete(self, item):
        index = self.index_of(item)
        if index == -1:
            return False

        self.deleted[index] = True
        self.count -= 1
        return True


    





