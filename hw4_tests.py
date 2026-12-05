import unittest
import hw4
from hw3_tests import reduced_data

class TestCases(unittest.TestCase):
    # test split_field
    def test_split_field_1(self):
        self.assertEqual(
            hw4.split_field("Education.High School or Higher"), ("Education", "High School or Higher"))
    def test_split_field_2(self):
        self.assertEqual(
            hw4.split_field("Ethnicities.Hispanic or Latino"), ("Ethnicities", "Hispanic or Latino"))
    def test_split_field_3(self):
        with self.assertRaises(ValueError):
            hw4.split_field("Education.Invalid")

    # test parse_operation
    def test_parse_operation_1(self):
        self.assertEqual(
            hw4.parse_operation("filter-state:CA"), ["filter-state", "CA"])
    def test_parse_operation_2(self):
        self.assertEqual(
            hw4.parse_operation(
                "filter-gt:Education.High School or Higher:80"), ["filter-gt", "Education.High School or Higher", 80.0])
    def test_parse_operation_3(self):
        self.assertEqual(
            hw4.parse_operation("  filter-state : CA  "), ["filter-state", "CA"])
    def test_parse_operation_4(self):
        self.assertEqual(hw4.parse_operation("   "), [])
    def test_parse_operation_5(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("invalid")
    def test_parse_operation_6(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation(
                "filter-gt:Education.High School or Higher:burrito")
    def test_parse_operation_7(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("filter-state:")
    def test_parse_operation_8(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("display:extra")
    def test_parse_operation_9(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("percent:Income.Invalid")

    # test filter_field
    def test_filter_field_1(self):
        self.assertEqual(
            hw4.filter_field(reduced_data, "Education.Bachelor's Degree or Higher", "gt", 31.5), [reduced_data[3]])
    def test_filter_field_2(self):
        self.assertEqual(
            hw4.filter_field(reduced_data, "Income.Persons Below Poverty Level", "lt", 12.1), [reduced_data[6]])

    def test_filter_field_3(self):
        self.assertEqual(
            hw4.filter_field(reduced_data, "Ethnicities.Hispanic or Latino", "gt", 20.0), [reduced_data[2], reduced_data[3]])

    def test_filter_field_4(self):
        self.assertEqual(
            hw4.filter_field(reduced_data, "Income.Persons Below Poverty Level", "lt", 0.0), [])
    def test_filter_field_5(self):
        original = list(reduced_data)
        first = hw4.filter_field(reduced_data, "Ethnicities.Hispanic or Latino", "gt", 20.0)
        second = hw4.filter_field(first, "Income.Persons Below Poverty Level", "lt", 19.1)
        self.assertEqual(second, [reduced_data[2]])
        self.assertEqual(reduced_data, original)

    # test population_field
    def test_population_field_1(self):
        self.assertAlmostEqual(
            hw4.population_field([reduced_data[2]], "Education.Bachelor's Degree or Higher"), 87911.145)
    def test_population_field_2(self):
        self.assertAlmostEqual(
            hw4.population_field([reduced_data[2]], "Ethnicities.Hispanic or Latino"), 61398.26)
    def test_population_field_3(self):
        self.assertAlmostEqual(
            hw4.population_field([reduced_data[2]], "Income.Persons Below Poverty Level"), 39908.869)
    def test_population_field_4(self):
        self.assertEqual(
            hw4.population_field([], "Education.High School or Higher"), 0.0)

    # test percent_field
    def test_percent_field_1(self):
        self.assertAlmostEqual(
            hw4.percent_field([reduced_data[2]], "Education.Bachelor's Degree or Higher"), 31.5)
    def test_percent_field_2(self):
        self.assertAlmostEqual(
            hw4.percent_field([reduced_data[2]], "Ethnicities.Hispanic or Latino"), 22.0)
    def test_percent_field_3(self):
        self.assertAlmostEqual(
            hw4.percent_field([reduced_data[2], reduced_data[3]], "Income.Persons Below Poverty Level"), (79558.559 / 486673) * 100)
    def test_percent_field_4(self):
        with self.assertRaises(ValueError):
            hw4.percent_field([], "Income.Persons Below Poverty Level")

if __name__ == "__main__":
    unittest.main()