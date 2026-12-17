import pickle
import unittest
import hashlib
from parameterized import parameterized
"""   
@parameterized.expand([
        [0, 10, False],
        [15, 15, True],
        [125, 125, True],
        [-1, 4000, True]
    ])

    @parameterized.expand([
        ([[1,2], [3,4]], 2), 
        ([[[1,2], [3,4], [5,6]]], 3),
        ([[[[1], [2]]], [6]], 4),
        ([[[[[1,2],[3,4]]]]], 5),
        ([[[[[[1]]]]]], 6),
    ])

"""
class TestPickleOrdering(unittest.TestCase):

    def test_dict_elements_in_different_order(self):
        dict1 = {"Day" : 1, "Year" : 2}
        dict2 = {"Year" : 2, "Day" : 1}
        
        serialized1 = pickle.dumps(dict1)
        serialized2 = pickle.dumps(dict2)

        result1 = hash(serialized1)
        result2 = hash(serialized2)
        
        #print(result1, " compared ", result2)
        self.assertNotEqual(result1, result2, "Dictionary elements of different ordering have same hash")

    def test_distinction_of_list_and_tuple(self):       # SHOULD BE part of basic data strucutre tests, not ordering
        data_list = [5, 7]
        data_tuple = (5, 7)

        result1 = hash(pickle.dumps(data_list))
        result2 = hash(pickle.dumps(data_tuple))

        self.assertNotEqual(result1, result2, "Tuple and list with same elements in same order have same hash")
        


    def test_attribute_insertion_order(self):
        # put struct[a, b] first a then b, and then b then a
        # to test if execution order is important
        a = 5
        b = 7

        data_structure1 = [None, None]
        data_structure1[0] = a
        data_structure1[1] = b
        serialized1 = pickle.dumps(data_structure1)

        data_structure2 = [None, None]
        data_structure2[1] = b
        data_structure2[0] = a
        serialized2 = pickle.dumps(data_structure1)

        self.assertEqual(serialized1, serialized2, "Order of insertion in array of two elements gives different hashes")

class TestNestedDataStructures(unittest.TestCase):

    @parameterized.expand([
        ([[]], 2,),
        ([[[[[]]]]], 5),
    ])
    def test_empty_nested_list_is_different_from_one_empty_list(self, nested_list, depth):
        original_list = []
        
        result1 = hash(pickle.dumps(original_list))
        result2 = hash(pickle.dumps(nested_list))

        msg = "Empty lists of nested level 1 and level" + str(depth) + " are hash-equal"
        self.assertNotEqual(result1, result2, msg)

    @parameterized.expand([
        2, 5, 50, 100,
    ])
    def test_identical_nested_lists_give_same_hash(self, depth):
        nested_list = self.generate_nested_list(depth)
        copied_list = self.generate_nested_list(depth)
        
        result1 = hash(pickle.dumps(copied_list))
        result2 = hash(pickle.dumps(nested_list))

        msg = "Two identical list of nested level" + str(depth) + " are not hash-equal"
        self.assertEqual(result1, result2)
    
    @parameterized.expand([
        (100, 200,),
        (200, 500,),
    ])
    def test_nested_list_recursion_depth(self, start_depth, end_depth):
        has_failed = False
        for depth in range(start_depth, end_depth + 1):
            nested_list = self.generate_nested_list(depth)
            #print(i)
            try:
                pickle.dumps(nested_list)
            except RecursionError:
                has_failed = True
                break

        #msg="Recursion depth " + str(i) + " did not raise RecursionError"
        self.assertFalse(has_failed, msg="List recursion depth " + str(depth) + " raised RecursionError")

    
    def test_nested_ordering(self):
        # [ [5, 7], [10, 8] ]
        # [ [10, 8], [5, 7] ]
        pass

    # Helper function
    def generate_nested_list(self, depth):
        nested_list = [depth]
        for i in range(1, depth):
            nested_list = [nested_list]
        return nested_list



class TestPickleHash(unittest.TestCase):

    def test_is_hash_same_for_object_and_serialized(self):
        data = "hello"
        serialized = pickle.dumps(data)

        result1 = hash(data)
        result2 = hash(serialized)

        #result3 = hashlib.sha256(data.encode('utf-8')).hexdigest()
        #result4 = hashlib.sha256(serialized).hexdigest()

        #print(result1, " compared ", result2)
        #print(result3, " compared ", result4)

        # They are not same
        self.assertNotEqual(result1, result2, "Hash from object and hash from serialized object should be different")

if __name__ == "__main__":
    unittest.main()
    #PickleHashTests.is_hash_same_for_object_and_serialized()
    #PickleOrderingTests.dict_elements_in_different_order()
