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

    def test_file_overwriting(self):
        #arrange
        temp_file_msg1 = "1"
        temp_file_msg2 = "2"
        temp_path = "temp.txt" 

        #act
        with open(temp_path,"w") as file1:
            file1.write(temp_file_msg1)
        file_msg_1 = open(temp_path,"r").read()
        
        PiFileWriter.write(temp_file_msg2,temp_path)

        file_msg_2 = open(temp_path,"r").read()

        #assert
        self.assertNotEqual(file_msg_1,file_msg_2)
        #cleanup
        os.remove("temp.txt") 
        pass
    

if __name__ == '__main__':
    unittest.main()
