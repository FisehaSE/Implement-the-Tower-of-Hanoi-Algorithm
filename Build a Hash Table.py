class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, key):
        if not isinstance(key, str):
            raise TypeError("Key must be a string")

        hash_sum = 0
        for char in key:
            hash_sum += ord(char)
        return hash_sum

    def add(self, key, value):
        key_hash = self.hash(key)
        if key_hash not in self.collection:
            self.collection[key_hash] = {}
        self.collection[key_hash][key] = value

    def remove(self, key):
        key_hash = self.hash(key)
        if key_hash in self.collection:
            nested = self.collection[key_hash]
            if key in nested:
                del nested[key]
                if len(nested) == 0:
                    del self.collection[key_hash]

    def lookup(self, key):
        # Step 1: hash the key
        key_hash = self.hash(key)

        # Step 2: check if hash bucket exists
        if key_hash in self.collection:
            nested = self.collection[key_hash]

            # Step 3: check if the specific key exists in nested dict
            if key in nested:
                return nested[key]

        # Step 4: if not found, return None
        return None