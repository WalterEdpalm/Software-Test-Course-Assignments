import unittest
import os
from estimate_pi import estimate_pi, PiFileWriter

class TestEstimatePi(unittest.TestCase):
    def test_estimate_pi(self):
        pi_expected = 3.141592653589793
        pi_actual = estimate_pi(1000000)
        self.assertAlmostEqual(pi_expected, pi_actual, delta=0.01)

    def test_estimate_pi_return(self):
        # Test if n = 0 will raise ZeroDivisionError
        with self.assertRaises(ZeroDivisionError):
            estimate_pi(0)

class TestPiFileWriter(unittest.TestCase):
    def test_file_creation(self):
        #arrange
        string = "3.1415"
        temp_path = "temp.txt"
        #act
        PiFileWriter.write(string,temp_path)
        #assert
        self.assertTrue(os.path.exists('temp.txt'))
        #cleanup
        os.remove("temp.txt") 
        pass

if __name__ == '__main__':
    unittest.main()
