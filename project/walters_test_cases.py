import unittest
import pickle

class TestDataConsistency(unittest.TestCase):
    def test_data_value_preservation(self):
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
            with self.subTest(msg=f'Subtest testing preservation of value {type(datatypes[i])}'):
                serialized_value = pickle.dumps(datatypes[i])
                #assert
                self.assertEqual(datatypes[i],pickle.loads(serialized_value))     
    
    def test_datatype_preservation(self):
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
            with self.subTest(msg=f'Subtest testing preservation of datatype {type(datatypes[i])}'):
                serialized_value = pickle.dumps(datatypes[i])
                #assert
                self.assertEqual(type(datatypes[i]),type(pickle.loads(serialized_value)))     
    
    def test_float_point_accuracy(self):
        #arrange
        float_value = 0.1 + 0.3
        #print(format(float_value, ".64f")) #Check 1.0 + 3.0 and their decimals. 

        #act
        serialized_float_value = pickle.dumps(float_value)
        deserialized_float_value = pickle.loads(serialized_float_value)
        #assert
        self.assertEqual(float_value,deserialized_float_value)




if __name__ == '__main__':
    unittest.main()