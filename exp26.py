from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int):
        if key not in self.cache:
            print("Key not found.")
            return -1
        
        self.cache.move_to_end(key)
        print(f"Value: {self.cache[key]}")
        return self.cache[key]

    def put(self, key: int, value: int):
        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            removed_key, removed_value = self.cache.popitem(last=False)
            print(f"Evicted (LRU): {removed_key} -> {removed_value}")

        print("Inserted/Updated successfully.")

    def display(self):
        if not self.cache:
            print("Cache is empty.")
        else:
            print("Current Cache State:")
            for k, v in self.cache.items():
                print(f"{k} -> {v}")


# =========================
# INTERACTIVE SYSTEM
# =========================

capacity = int(input("Enter cache capacity: "))
cache = LRUCache(capacity)

while True:
    print("\nChoose operation:")
    print("1. Put(key, value)")
    print("2. Get(key)")
    print("3. Display Cache")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        key = int(input("Enter key: "))
        value = int(input("Enter value: "))
        cache.put(key, value)

    elif choice == "2":
        key = int(input("Enter key: "))
        cache.get(key)

    elif choice == "3":
        cache.display()

    elif choice == "4":
        print("Exiting LRU Cache.")
        break

    else:
        print("Invalid choice. Try again.")