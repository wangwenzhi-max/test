import unittest

class TestBubbleSort(unittest.TestCase):
    def bubble_sort(self, arr):
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr

    def test_bubble_sort(self):
        self.assertEqual(self.bubble_sort([64, 34, 25, 12, 22, 11, 90]), [11, 12, 22, 25, 34, 64, 90])
        self.assertEqual(self.bubble_sort([]), [])
        self.assertEqual(self.bubble_sort([1]), [1])
        self.assertEqual(self.bubble_sort([2, 1]), [1, 2])

if __name__ == '__main__':
    unittest.main()