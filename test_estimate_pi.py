import unittest
import os
from unittest.mock import mock_open, patch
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
        f = open(temp_path,"r")
        file_msg_1 = f.read()
        f.close()
        
        PiFileWriter.write(temp_file_msg2,temp_path)

        f = open(temp_path,"r")
        file_msg_2 = f.read()
        f.close()

        #assert
        self.assertNotEqual(file_msg_1,file_msg_2)
        
        file_msg_1
        #cleanup
        os.remove("temp.txt") 
        pass

    def test_mock_write_file(self):
        # test if the open() function is called with the correct name

        # setup data for mocking
        file_content = "test content"
        filepath = "output.txt"
        encoding = "utf8"

        # create a specific mock for the open() file function
        mock = mock_open()

        # since the function open() is a built-in function in python
        # patch is used to be directed to get the specific open() function we want to mock
        # that is why patch('builtin.open') shows which function to mock (could probably be compared with os.open() which is another function)
        # and patch(mock) tells which mock is used
        with patch("builtins.open", mock):
            # here, we call the write function
            # but once open() is called, it calls the mock instead
            PiFileWriter.write(file_content, filepath)

            # now we check if the open() function was called with the same defined parameters
            mock.assert_called_once_with(filepath, "w", encoding=encoding)




if __name__ == '__main__':
    unittest.main()
