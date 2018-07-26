import unittest

from solution import Table


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        table = Table(1)
        for k in [1, 2, 1]:
            table.add(k)
        self.assertTrue(table.remove(1))
        self.assertFalse(table.contains(1))
        self.assertTrue(table.contains(2))

    def test_case_2(self):
        self.assertFalse(Table().remove(0))


if __name__ == "__main__":
    unittest.main()
