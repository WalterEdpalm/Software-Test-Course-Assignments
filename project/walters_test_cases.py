import unittest
import pickle

class TestDataConsistency(unittest.TestCase):
    def temp_test_data_preservation(self):
        #arrange - need data
        org_dict = {"name": "Joe", "age": 30,"game": "Barotrauma"}
        transformed_dict = org_dict
        
        #act
        transformed_dict = pickle.dumps(transformed_dict)
        transformed_dict = pickle.loads(transformed_dict)

        #assert - compare python objects
        self.assertEqual(org_dict,transformed_dict)
    
    def test_data_preservation(self):
        #arrange
        datatypes = [
            str("Hello"),
            int(40),
            float(30.5),
            complex(10j),
            list(("1","2","3")),
            tuple(("1","2","3")),
            range(6),
            dict(game="Barotrauma",role="Captain"),
            set(("1","2","3")),
            frozenset(("1","2","3")),
            bool(2),
            bytes(29),
            bytearray(14),
            None
        ]
        #act
        for i in range(0,len(datatypes)):
            with self.subTest(msg=type(datatypes[i])):
                serialized_value = pickle.dumps(datatypes[i])
                #assert
                self.assertEqual(datatypes[i],pickle.loads(serialized_value))

        




if __name__ == '__main__':
    unittest.main()