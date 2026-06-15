import unittest
import numpy as np

class TestRegressionStructure(unittest.TestCase):
    def test_array_dimensions(self):
        """Verifies that custom data matrices share identical dimensional scaling limits."""
        X_test = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
        y_test = np.array([150.0, 300.0, 450.0, 600.0, 750.0])
        
        # Matrix length validation check
        self.assertEqual(X_test.shape[0], y_test.shape[0])

if __name__ == '__main__':
    unittest.main()