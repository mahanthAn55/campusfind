"""Core DSA. YOU write every TODO here (course rule). A record is a dict:
id, name, category, description, location, date (YYYY-MM-DD), type ('lost'/'found'), status."""

class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next

class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, record):          # add at the end
        new_node = Node(record)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result          # values in order, as a Python list
    def find(self, item_id):
        current = self.head

        while current is not None:
            if current.value["id"] == item_id:
                return current.value

            current = current.next

        return None
    def update(self, item_id, changes):
        record = self.find(item_id)

        if record is None:
            return False

        record.update(changes)

        return True
    def remove(self, item_id):
        previous = None
        current = self.head

        while current is not None:
            if current.value["id"] == item_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                return current.value

            previous = current
            current = current.next

        return None

class HashTable:
    """No dict inside: use a list of buckets and handle collisions."""

    def __init__(self, size=101):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def put(self, key, value):
        index = hash(key) % self.size

        for pair in self.buckets[index]:
            if pair[0] == key:
                pair[1] = value
                return

        self.buckets[index].append([key, value])

    def get(self, key, default=None):
        index = hash(key) % self.size

        for pair in self.buckets[index]:
            if pair[0] == key:
                return pair[1]

        return default

    def remove(self, key):
        index = hash(key) % self.size

        for i, pair in enumerate(self.buckets[index]):
            if pair[0] == key:
                del self.buckets[index][i]
                return True

        return False

class Stack:
    # LIFO
    def __init__(self):
        self.top = None

    def push(self, x):
        new_node = Node(x)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None

        value = self.top.value
        self.top = self.top.next
        return value
class Queue:
    # FIFO
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, x):
        new_node = Node(x)

        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return None

        value = self.front.value
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return value

def linear_search(records, term):
    matches = []
    comparisons = 0
    term = str(term).lower()

    for record in records:
        comparisons += 1

        name = str(record.get("name", "")).lower()
        category = str(record.get("category", "")).lower()

        if term in name or term in category:
            matches.append(record)

    return matches, comparisons
def bubble_sort(records, key):
    result = records.copy()
    comparisons = 0

    for i in range(len(result)):
        for j in range(0, len(result) - i - 1):
            comparisons += 1

            a = str(result[j].get(key, "")).lower()
            b = str(result[j + 1].get(key, "")).lower()

            if a > b:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result, comparisons

def insertion_sort(records, key):
    result = records.copy()
    comparisons = 0

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0:
            comparisons += 1

            if str(result[j].get(key, "")).lower() > str(current.get(key, "")).lower():
                result[j + 1] = result[j]
                j -= 1
            else:
                break

        result[j + 1] = current

    return result, comparisons
def find_matches(lost, found_index):
    matches = []

    candidates = found_index.get(lost.get("category"), [])

    lost_name = str(lost.get("name", "")).lower()
    lost_location = str(lost.get("location", "")).lower()
    lost_date = str(lost.get("date", ""))

    for record in candidates:
        reasons = []

        found_name = str(record.get("name", "")).lower()
        found_location = str(record.get("location", "")).lower()
        found_date = str(record.get("date", ""))

        if lost_name in found_name or found_name in lost_name:
            reasons.append("Similar name")

        if lost_location and lost_location == found_location:
            reasons.append("Same location")

        if lost_date and lost_date == found_date:
            reasons.append("Same date")

        if reasons:
            matches.append((record, reasons))

    return matches
