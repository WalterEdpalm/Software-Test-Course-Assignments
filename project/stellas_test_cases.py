import pickle
import unittest
import hashlib
import sys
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

Hashlib explaination
sha256() creates hash objects
hexdigest() returns string with hexadecimal digits to read
encode() strings to hash them first
"""
class TestConsistency(unittest.TestCase):
    def test_distinction_of_list_and_tuple(self):
        data_list = [5, 7]
        data_tuple = (5, 7)

        result1 = hash_sha256(pickle.dumps(data_list))
        result2 = hash_sha256(pickle.dumps(data_tuple))

        self.assertNotEqual(result1, result2, "Tuple and list with same elements in same order have same hash")
        

class TestPickleOrdering(unittest.TestCase):

    def test_dict_elements_ordering(self):
        dict1 = {"Day" : 1, "Year" : 2}
        dict2 = {"Year" : 2, "Day" : 1}
        
        serialized1 = pickle.dumps(dict1)
        serialized2 = pickle.dumps(dict2)

        result1 = hash_sha256(serialized1)
        result2 = hash_sha256(serialized2)
        
        #print(result1, " compared ", result2)
        self.assertNotEqual(result1, result2, "Dictionary elements of different ordering have same hash")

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
    def test_hash_of_empty_nested_and_single_list(self, nested_list, depth):
        original_list = []
        
        result1 = hash_sha256(pickle.dumps(original_list))
        result2 = hash_sha256(pickle.dumps(nested_list))

        msg = "Empty lists of nested level 1 and level" + str(depth) + " are hash-equal"
        self.assertNotEqual(result1, result2, msg)

    @parameterized.expand([
        2, 5, 50, 100,
    ])
    def test_identical_nested_lists_hash(self, depth):
        nested_list = self.generate_nested_list(depth)
        copied_list = self.generate_nested_list(depth)
        
        result1 = hash_sha256(pickle.dumps(copied_list))
        result2 = hash_sha256(pickle.dumps(nested_list))

        msg = "Two identical list of nested level" + str(depth) + " are not hash-equal"
        self.assertEqual(result1, result2)
    

    def test_pickle_recursion_depth_within_system_limit(self):
        # If the pickle.dumps() do not raise a RecursionError
        system_nesting_limit = sys.getrecursionlimit()
        error_raised = False

        for depth in range(1, system_nesting_limit + 1):
            nested_list = self.generate_nested_list(depth)
            #print(i)
            try:
                pickle.dumps(nested_list)
            except RecursionError:
                error_raised = True
                break

        msg="RecursionError not raised from pickle.dumps() when using list of recursion depth " + str(depth) + ". System max recursion depth is " + str(system_nesting_limit)
        
        self.assertTrue(error_raised, msg=msg)
    
    def test_nested_ordering(self):
        data1 = [ [5, 7], [10, 8] ]
        data2 = [ [10, 8], [5, 7] ]

        result1 = hash_sha256(pickle.dumps(data1))
        result2 = hash_sha256(pickle.dumps(data2))

        self.assertNotEqual(result1, result2, msg="Nested lists with different element ordering is gives same hash")



    def test_self_referencing_list_preserve_hash(self):
        data_a = [4, 5]
        data_a.append(data_a)

        serialized = pickle.dumps(data_a)
        first_hash = hash_sha256(serialized)

        deserialized = pickle.loads(serialized)

        reserialized = pickle.dumps(deserialized)
        second_hash = hash_sha256(reserialized)

        self.assertEqual(first_hash, second_hash, msg="Hash from serialized list appending a reference to itself, and reserialized same list, result in different hash values")

    def test_self_referencing_list_preserve_reference(self):
        data_a = [4, 5]
        data_a.append(data_a)

        serialized = pickle.dumps(data_a)
        deserialized = pickle.loads(serialized)

        print(deserialized)
        #self.assertEqual(deserialized[0:2], [4, 5]], "Deserialized list with appended reference to itself did not preserve value of appended data")
        self.assertIs(deserialized[-1], deserialized, "Deserialized list with appended reference to itself do not preserve its reference")


    def test_multireference_list_append(self):
        data_a = [5]
        data_b = []
        data_c = []

        data_b.append(data_a)
        data_b.append(data_a)
        data_b.append(data_a)

        data_c.append(data_a)
        data_c.append(data_a)
        data_c.append(data_a)

        result1 = hash_sha256(pickle.dumps(data_b))
        result2 = hash_sha256(pickle.dumps(data_c))

        self.assertEqual(result1, result2, msg="Hash from two identical lists with multiple refrerences to same object result in different hash values")


    # Helper function
    def generate_nested_list(self, depth):
        nested_list = [depth]
        for i in range(1, depth):
            nested_list = [nested_list]
        return nested_list



class TestOwnIdeas():

    def test_is_hash_same_for_object_and_serialized(self):
        data = "hello"
        serialized = pickle.dumps(data)

        result1 = hash_sha256(data)
        result2 = hash_sha256(serialized)

        #result3 = hashlib.sha256(data.encode('utf-8')).hexdigest()
        #result4 = hashlib.sha256(serialized).hexdigest()

        #print(result1, " compared ", result2)
        #print(result3, " compared ", result4)

        # They are not same
        self.assertNotEqual(result1, result2, "Hash from object and hash from serialized object should be different")
    
    # REMOVE, DOES NOT USE ANY HASH FOR COMPARING VALUES
    def test_preservance_of_self_referencing_list(self):
        data_a = [4, 5]
        data_a.append(data_a)

        serialized_a = pickle.dumps(data_a)
        deserialized_a = pickle.loads(serialized_a)

        self.assertIs(deserialized_a[2], deserialized_a)


# General helper methods
def hash_sha256(to_hash):
    hash = hashlib.sha256(to_hash).hexdigest()
    return hash

if __name__ == "__main__":

    unittest.main()
    #PickleHashTests.is_hash_same_for_object_and_serialized()
    #PickleOrderingTests.dict_elements_in_different_order()
