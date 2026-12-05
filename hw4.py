import sys
import build_data
import hw3
from data import CountyDemographics

FIELDS = {
    "Education": ["Bachelor's Degree or Higher", "High School or Higher"],
    "Ethnicities": ["American Indian and Alaska Native", "Asian", "Black", "Hispanic or Latino", "Native Hawaiian and Other Pacific Islander", "Two or More Races", "White"],
    "Income": ["Persons Below Poverty Level"]
}

# separates and validates a demographic field
# input --> demographic field as a string
# output --> category and key as a tuple
def split_field(field: str) -> tuple[str, str]:
    parts = field.split(".")
    if len(parts) != 2:
        raise ValueError("Invalid field: " + field)
    category = parts[0]
    key = parts[1]
    if category not in FIELDS:
        raise ValueError("Unsupported field: " + field)
    if key not in FIELDS[category]:
        raise ValueError("Unsupported field: " + field)
    return category, key

# parses and validates a line from the operations file
# input --> line as a string
# output --> list containing the operation and its arguments
# returns an empty list for a blank line
def parse_operation(line: str) -> list:
    if line.strip() == "":
        return []
    parts = []
    for part in line.split(":"):
        parts.append(part.strip())
    operation = parts[0]
    if operation == "display" or operation == "population-total":
        if len(parts) != 1:
            raise ValueError("Incorrect number of arguments")
    elif operation == "filter-state":
        if len(parts) != 2:
            raise ValueError("Incorrect number of arguments")
        if parts[1] == "":
            raise ValueError("Missing state abbreviation")
    elif operation == "filter-gt" or operation == "filter-lt":
        if len(parts) != 3:
            raise ValueError("Incorrect number of arguments")
        split_field(parts[1])
        try:
            parts[2] = float(parts[2])
        except ValueError:
            raise ValueError("Invalid numeric argument")
    elif operation == "population" or operation == "percent":
        if len(parts) != 2:
            raise ValueError("Incorrect number of arguments")
        split_field(parts[1])
    else:
        raise ValueError("Unknown operation: " + operation)
    return parts

# filters counties based on a demographic field
# input --> counties, field, comparison, and threshold
# output --> list of matching county objects
def filter_field(
        counties: list[CountyDemographics],
        field: str,
        comparison: str,
        threshold: float) -> list[CountyDemographics]:
    category, key = split_field(field)
    if comparison != "gt" and comparison != "lt":
        raise ValueError("Invalid comparison")
    if category == "Education":
        if comparison == "gt":
            return hw3.education_greater_than(counties, key, threshold)
        else:
            return hw3.education_less_than(counties, key, threshold)
    elif category == "Ethnicities":
        if comparison == "gt":
            return hw3.ethnicity_greater_than(counties, key, threshold)
        else:
            return hw3.ethnicity_less_than(counties, key, threshold)
    else:
        if comparison == "gt":
            return hw3.below_poverty_level_greater_than(counties, threshold)
        else:
            return hw3.below_poverty_level_less_than(counties, threshold)

# calculates the estimated population for a demographic field
# input --> list of counties and demographic field
# output --> estimated population as a float
def population_field(
        counties: list[CountyDemographics],
        field: str) -> float:
    category, key = split_field(field)
    if category == "Education":
        return hw3.population_by_education(counties, key)
    elif category == "Ethnicities":
        return hw3.population_by_ethnicity(counties, key)
    else:
        return hw3.population_below_poverty_level(counties)

# calculates the overall percentage for a demographic field
# input --> list of counties and demographic field
# output --> overall percentage as a float
def percent_field(
        counties: list[CountyDemographics],
        field: str) -> float:
    category, key = split_field(field)
    if hw3.population_total(counties) == 0:
        raise ValueError(
            "Percentage undefined because total population is zero")
    if category == "Education":
        return hw3.percent_by_education(counties, key)
    elif category == "Ethnicities":
        return hw3.percent_by_ethnicity(counties, key)
    else:
        return hw3.percent_below_poverty_level(counties)

# executes an operation and displays its result
# input --> list of counties and parsed operation
# output --> current list of county objects
def execute_operation(
        counties: list[CountyDemographics],
        parts: list) -> list[CountyDemographics]:
    operation = parts[0]
    if operation == "display":
        for county in counties:
            print(county.county, county.state)
            print("Age:", county.age)
            print("Education:", county.education)
            print("Ethnicities:", county.ethnicities)
            print("Income:", county.income)
            print("Population:", county.population)
            print()
    elif operation == "filter-state":
        state = parts[1]
        counties = hw3.filter_by_state(counties, state)
        print(f"Filter: state == {state} ({len(counties)} entries)")
    elif operation == "filter-gt":
        field = parts[1]
        threshold = parts[2]
        counties = filter_field(counties, field, "gt", threshold)
        print(f"Filter: {field} gt {threshold} ({len(counties)} entries)")
    elif operation == "filter-lt":
        field = parts[1]
        threshold = parts[2]
        counties = filter_field(counties, field, "lt", threshold)
        print(f"Filter: {field} lt {threshold} ({len(counties)} entries)")
    elif operation == "population-total":
        total = hw3.population_total(counties)
        print(f"2014 population: {total}")
    elif operation == "population":
        field = parts[1]
        total = population_field(counties, field)
        print(f"2014 {field} population: {total}")
    elif operation == "percent":
        field = parts[1]
        percentage = percent_field(counties, field)
        print(f"2014 {field} percentage: {percentage}")
    return counties

# reads and processes operations from a file
# input --> filename and list of county objects
# output --> final list of county objects
def process_operations(
        filename: str,
        counties: list[CountyDemographics]) -> list[CountyDemographics]:
    current = list(counties)
    line_number = 0
    with open(filename, "r") as file:
        for line in file:
            line_number += 1
            try:
                parts = parse_operation(line)
                if len(parts) != 0:
                    current = execute_operation(current, parts)
            except ValueError as error:
                print(f"Error on line {line_number}: {error}")
    return current

# runs the demographics program
# input --> command-line arguments
# output --> printed operation results
def main() -> None:
    if len(sys.argv) != 2:
        print("Error: expected one operations file argument")
        return
    filename = sys.argv[1]
    counties = build_data.get_data()
    print("Initial number of entries:", len(counties))
    try:
        process_operations(filename, counties)
    except OSError:
        print("Error: could not read file " + filename)


if __name__ == "__main__":
    main()