
from data import CountyDemographics

# calculates the total 2014 population
# input --> list of county objects
# output --> total population as an integer
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total += county.population["2014 Population"]
    return int(total)

# filters counties by state abbreviation
# input --> list of counties and state abbreviation
# output --> list of matching county objects
def filter_by_state(counties: list[CountyDemographics],
                    state: str) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.state == state:
            result.append(county)
    return result

# calculates the population for an education category
# input --> list of counties and education key
# output --> estimated sub-population as a float
def population_by_education(counties: list[CountyDemographics],
                            key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.education:
            total += (county.population["2014 Population"]
                      * county.education[key] / 100)
    return total

# calculates the population for an ethnicity category
# input --> list of counties and ethnicity key
# output --> estimated sub-population as a float
def population_by_ethnicity(counties: list[CountyDemographics],
                            key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.ethnicities:
            total += (county.population["2014 Population"]
                      * county.ethnicities[key] / 100)
    return total

# calculates the population below the poverty level
# input --> list of county objects
# output --> estimated population below poverty as a float
def population_below_poverty_level(
        counties: list[CountyDemographics]) -> float:
    total = 0.0
    for county in counties:
        total += (county.population["2014 Population"]
                  * county.income["Persons Below Poverty Level"]
                  / 100)
    return total

# calculates the overall percentage for an education category
# input --> list of counties and education key
# output --> overall education percentage as a float
def percent_by_education(counties: list[CountyDemographics],
                         key: str) -> float:
    total = population_total(counties)

    if total == 0:
        return 0.0

    sub_population = population_by_education(counties, key)
    return sub_population / total * 100

# calculates the overall percentage for an ethnicity category
# input --> list of counties and ethnicity key
# output --> overall ethnicity percentage as a float
def percent_by_ethnicity(counties: list[CountyDemographics],
                         key: str) -> float:
    total = population_total(counties)

    if total == 0:
        return 0.0

    sub_population = population_by_ethnicity(counties, key)
    return sub_population / total * 100

# calculates the overall percentage below the poverty level
# input --> list of county objects
# output --> overall poverty percentage as a float
def percent_below_poverty_level(
        counties: list[CountyDemographics]) -> float:
    total = population_total(counties)

    if total == 0:
        return 0.0

    sub_population = population_below_poverty_level(counties)
    return sub_population / total * 100

# filters counties with education percentages above a threshold
# input --> list of counties, education key, and threshold
# output --> list of matching county objects
def education_greater_than(
        counties: list[CountyDemographics],
        key: str,
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            if county.education[key] > threshold:
                result.append(county)
    return result

# filters counties with education percentages below a threshold
# input --> list of counties, education key, and threshold
# output --> list of matching county objects
def education_less_than(
        counties: list[CountyDemographics],
        key: str,
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            if county.education[key] < threshold:
                result.append(county)
    return result

# filters counties with ethnicity percentages above a threshold
# input --> list of counties, ethnicity key, and threshold
# output --> list of matching county objects
def ethnicity_greater_than(
        counties: list[CountyDemographics],
        key: str,
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] > threshold:
                result.append(county)
    return result

# filters counties with ethnicity percentages below a threshold
# input --> list of counties, ethnicity key, and threshold
# output --> list of matching county objects
def ethnicity_less_than(
        counties: list[CountyDemographics],
        key: str,
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] < threshold:
                result.append(county)
    return result

# filters counties with poverty percentages above a threshold
# input --> list of counties and threshold
# output --> list of matching county objects
def below_poverty_level_greater_than(
        counties: list[CountyDemographics],
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] > threshold:
            result.append(county)
    return result

# filters counties with poverty percentages below a threshold
# input --> list of counties and threshold
# output --> list of matching county objects
def below_poverty_level_less_than(
        counties: list[CountyDemographics],
        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] < threshold:
            result.append(county)
    return result