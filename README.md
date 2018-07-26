# Design HashSet in Python

Resolve hash collisions by separate chaining in a fixed number of buckets.

## Worked test case

```python
import unittest
from solution import Table

class Example(unittest.TestCase):
    def test_example(self):
        table = Table(1)
        for k in [1, 2, 1]:
            table.add(k)
        self.assertTrue(table.remove(1))
        self.assertFalse(table.contains(1))
        self.assertTrue(table.contains(2))
```

## Big O complexity

For constant-cost keys, expected O(1 + n/b) time per operation under uniform hashing, worst O(n). O(n + b) space for n entries and b buckets.

## Run the tests

```sh
python3 -m unittest -v
```
