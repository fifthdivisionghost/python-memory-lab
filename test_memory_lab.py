import unittest

import functions
import references


class MemoryTests(unittest.TestCase):
    def test_references(self):
        self.assertEqual(references.aliasing(), ([10, 20, 30], [10, 20, 30], True))
        self.assertEqual(references.rebinding(), ([10, 20], [99]))
        self.assertEqual(references.shallow_vs_deep(), ([[100, 2], [3, 4]], [[1, 2], [3, 4]]))
        self.assertEqual(references.shared_rows(), ([[7, 0], [7, 0]], [[7, 0], [0, 0]]))

    def test_functions(self):
        self.assertEqual(functions.add_item(1), [1])
        self.assertEqual(functions.add_item(2), [2])
        original = [1]
        self.assertEqual(functions.with_item(original, 2), [1, 2])
        self.assertEqual(original, [1])
        self.assertEqual(functions.total(1, 2, start=5), 8)
        self.assertEqual(functions.describe(a=1, b=2), "a=1, b=2")


if __name__ == "__main__":
    unittest.main()
