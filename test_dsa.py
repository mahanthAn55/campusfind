import unittest
from dsa import *

R = lambda i, n: {"id": i, "name": n, "category": "Keys", "location": "Library", "date": "2026-12-01"}

class TestLinkedList(unittest.TestCase):
    def test_all(self):
        l = LinkedList(); self.assertIsNone(l.remove(1))
        for i in (1, 2, 3): l.append(R(i, "k"))
        self.assertTrue(l.update(2, {"name": "x"})); self.assertEqual(l.find(2)["name"], "x")
        for i in (1, 3): self.assertEqual(l.remove(i)["id"], i)
        l.append(R(4, "k")); self.assertEqual([r["id"] for r in l.to_list()], [2, 4])

class TestHashTable(unittest.TestCase):
    def test_collisions(self):
        h = HashTable(1); h.put("a", 1); h.put("b", 2); h.put("a", 3)
        self.assertEqual((h.get("a"), h.get("b"), h.get("z")), (3, 2, None))
        self.assertTrue(h.remove("a")); self.assertFalse(h.remove("a")); self.assertEqual(h.get("b"), 2)

class TestStackQueue(unittest.TestCase):
    def test_order(self):
        s, q = Stack(), Queue()
        self.assertIsNone(s.pop()); self.assertIsNone(q.dequeue())
        for i in (1, 2): s.push(i); q.enqueue(i)
        self.assertEqual((s.pop(), q.dequeue()), (2, 1))

class TestSearchSort(unittest.TestCase):
    def test_search(self):
        data = [R(1, "Blue bottle"), R(2, "ID card")]
        self.assertEqual(len(linear_search(data, "BOTTLE")[0]), 1)
        self.assertEqual(linear_search(data, "zzz")[0], [])
    def test_sorts(self):
        data = [R(1, "c"), R(2, "a"), R(3, "b")]
        for f in (bubble_sort, insertion_sort):
            self.assertEqual([r["name"] for r in f(data, "name")[0]], ["a", "b", "c"])
            self.assertEqual(data[0]["name"], "c"); self.assertEqual(f([], "name")[0], [])

if __name__ == "__main__": unittest.main()
