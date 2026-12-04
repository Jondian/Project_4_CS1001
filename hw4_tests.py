import hw4
import unittest
import hw3_tests
import hw3
# TODO: Add function tests for hw4 functions.
testList = hw4.dataList.copy()
class TestCases(unittest.TestCase):

# THESE TEST SHOULD RETURN NONE

    def test_display(self):
        self.assertEqual(None,hw4.display())

    def test_popTotal(self):
        self.assertEqual(None,hw4.populationTotal())
    

# test filters
#filter state
    def test_FilterStateReturnNoneAndMutatedataList(self):
        hw4.dataList = testList.copy()
        self.assertEqual(None ,hw4.filterState("CA"))
        self.assertEqual(58, len(hw4.dataList))

#filter greater than
    def test_GreaterThanReturnNoneAndMutatedataList(self):
        hw4.dataList = testList.copy()
        self.assertEqual(None, hw4.filterGreaterThan("Education","High School or Higher",95))
        self.assertEqual(45, len(hw4.dataList))

    def test_GreaterThanRaisesValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.filterGreaterThan("Education","Hamburger",32)

    def test_GreaterThanRaiseAnotherValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.filterGreaterThan("Kleptomaniac","Jerry", 23)
        
#filter less than
    def test_LessThanReturnNoneAndMutateDataList(self):
        hw4.dataList = testList.copy()
        self.assertEqual(None, hw4.filterLessThan("Ethnicities","Black Alone", 1))
        self.assertEqual(984, len(hw4.dataList))

    def test_FilterLessThanRaisesValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.filterLessThan("Education","Hamburger",32)

    def test_FilterLessThanRaiseDifferentError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.filterLessThan("Kleptomaniac","Jerry", 23)

   
#population
    def test_PopulationReturnNoneAndNotMutateList(self):
        hw4.dataList = testList.copy()
        hw4.filterLessThan("Education","Bachelor's Degree or Higher",9)
        listAfterFilter = hw4.dataList.copy()
        self.assertEqual(None,hw4.population("Education","Bachelor's Degree or Higher"))
        self.assertEqual(hw4.dataList, listAfterFilter)
        self.assertAlmostEqual(118121.659,hw3.population_by_education(hw4.dataList, "Bachelor's Degree or Higher"), 3)

    def test_PopulationRaisesValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.population("Education", "Caelitps")

    def test_PopulationThanRaiseDifferentError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.population("Kleptomaniac","Jerry")

#percent
    def test_PercentReturnNoneAndNotMutateList(self):
        hw4.dataList = testList.copy()
        hw4.filterLessThan("Education", "Bachelor's Degree or Higher",9)
        listAfterFilter = hw4.dataList.copy()
        self.assertEqual(None, hw4.percent("Education", "Bachelor's Degree or Higher"))
        self.assertEqual(hw4.dataList, listAfterFilter)
        self.assertAlmostEqual(8.152, hw3.percent_by_education(hw4.dataList,"Bachelor's Degree or Higher"),2)

    def test_PercentRaisesValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.percent("Education", "Caelitisa")

    def test_PercentRaisesDifferentValueError(self):
        hw4.dataList = testList.copy()
        with self.assertRaises(ValueError):
            hw4.percent("Bobby", "Caelitisa")
if __name__ == '__main__':
    unittest.main()