import hw3
import sys
import data
import build_data
import re

dataList = build_data.get_data()

educationList = ["Bachelor's Degree or Higher","High School or Higher"]
EthnicityList = ["American Indian and Alaska Native Alone", "Asian Alone", "Black Alone", "Hispanic or Latino", "Native Hawaiian and Other Pacific Islander Alone", "Two or More Races", "White Alone", "White Alone, not Hispanic or Latino",  ]
povertyList = ["Persons Below Poverty Level"] 

def display() -> None:
    print(dataList)

def populationTotal() -> None:
    print(hw3.population_total(dataList))

def filterState(state: str) -> None:
    global dataList
    dataList = hw3.filter_by_state(dataList, "CA" )
    print("Filter: state == "+ state +" ("+ str(len(dataList)) +" entries)")

def filterGreaterThan(type: str, field:str, number:float) -> None:
    global dataList
    newList = dataList.copy()

    match type: # use match cases if match is equal to the case

        case 'Education':
            if field not in educationList:
                raise ValueError("Invalid education field, try 'High School or Higher' or ' Bachelor's Degree or Higher'")
            dataList = hw3.education_greater_than(newList, field, number)

        case 'Ethnicities':
            if field not in EthnicityList:
                raise ValueError("Invalid ethnicity field, try something like 'Asian Alone' or 'White Alone' ")
            dataList = hw3.ethnicity_greater_than(newList, field, number)

        case 'Income':
            if field not in povertyList:
                raise ValueError("Invalid Poverty Field, try 'Persons Below Poverty Level'")
            dataList = hw3.below_poverty_level_greater_than(newList, field, number)
            
        case _: # if for whatever reason, the type is not any of cases above
                raise ValueError("Invalid Filter, try filtering by 'Education', 'Ethnicity', or 'Income'")

    print("Filter:" + field + " gt "+ str(number)+ "("+ str(len(dataList)) +" entries)")


def filterLessThan(type: str, field:str, number:float) -> None:
    global dataList

    match type: # use match cases for each type of filter

        case 'Education':
            if field not in educationList:
                raise ValueError("Invalid education field, try 'High School or Higher' or ' Bachelor's Degree or Higher'")
            dataList = hw3.education_less_than(dataList, field, number)


        case 'Ethnicities':
            if field not in EthnicityList:
                raise ValueError("Invalid ethnicity field, try something like 'Asian Alone' or 'White Alone' ")
            dataList = hw3.ethnicity_less_than(dataList, field, number)


        case 'Income':
            if field not in povertyList:
                raise ValueError("Invalid Poverty Field, try 'Persons Below Poverty Level'")
            dataList = hw3.below_poverty_level_less_than(dataList, number)

        case _: # if for whatever reason, the type is not any of cases above
            raise ValueError("Invalid Filter, try filtering by 'Education', 'Ethnicies', or 'Income'")

    print("Filter:" + field + " gt "+ str(number)+ "("+ str(len(dataList)) +" entries)")

def percent(type:str, field:str) -> None:
   
    # Finds the percent of populations based on the given type (Education, Ethnicities, or Income)and the given Field (See List at lines 9-11 for supported inputs)
    match type:

        case "Education":
            if field not in educationList:
                raise ValueError("Invalid education field, try 'High School or Higher' or ' Bachelor's Degree or Higher'")
            
            print("2014 "+ field + " percentage:" + str(hw3.percent_by_education(dataList, field)))
        
        case "Ethnicities":
            if field not in EthnicityList:
                raise ValueError("Invalid ethnicity field, try something like 'Asian Alone' or 'White Alone'")
            
            print("2014 "+ field + " percentage:" + str(hw3.percent_by_ethnicity(dataList, field)))
        case "Income":
            if field not in povertyList:
                raise ValueError("Invalid Poverty Field, try 'Persons Below Poverty Level'")

            print("2014 "+ field + " percentage: " + str(hw3.percent_below_poverty_level(dataList)))
        
        case _ : # if for whatever reason, the type is not any of cases above
            raise ValueError("Invalid Filter, try filtering by 'Education', 'Ethnicies', or 'Income'")

def population(type: str, field: str) -> None :
        # Finds the percent of populations based on the given type (Education, Ethnicities, or Income)and the given Field (See List at lines 9-11 for supported inputs)
    
    if hw3.population_total(dataList) == 0:
        raise ZeroDivisionError("Total Population is Zero, maybe you filtered out all the counties in the data?")
    match type:

        case "Education":
            if field not in educationList:
                raise ValueError("Invalid education field, try 'High School or Higher' or ' Bachelor's Degree or Higher'")
            
            print("2014 "+ field + " population: " + str(hw3.population_by_education(dataList, field)))
        
        case "Ethnicities":
            if field not in EthnicityList:
                raise ValueError("Invalid ethnicity field, try something like 'Asian Alone' or 'White Alone'")
            
            print("2014 "+ field + " population: " + str(hw3.population_by_ethnicity(dataList, field)))
        case "Income":
            if field not in povertyList:
                raise ValueError("Invalid Poverty Field, try 'Persons Below Poverty Level'")

            print("2014 "+ field +" population: " + str(hw3.population_below_poverty_level(dataList)))
        
        case _ : # if for whatever reason, the type is not any of cases above
            raise ValueError("Invalid Filter, try filtering by 'Education', 'Ethnicies', or 'Income'")
 
 
def main() -> None:
    with open(sys.argv[1], "r") as userFile: #opens file
        for line in userFile: # reads each input line by line
            inputParameters = re.split(r'[.:\nz]', line) #splits the string at : and . and \n
            if len(inputParameters) > 5:
                print("Too Many arguements! please reduce the amount of arguements in the ops file.")
                continue
           
            match inputParameters[0]: # use match case to check which operation to execute
                
                case 'display':
                    display()
                
                case 'population-total':
                    populationTotal()
                
                case 'population':
                    try:
                        population(inputParameters[1],inputParameters[2])
                    except ValueError:
                        print("Please check spelling or valid inputs")
                
                case 'percent':
                    try:
                        percent(inputParameters[1],inputParameters[2])
                    except ValueError:
                        print("Please check spelling or valid inputs")
                
                case 'filter-state':
                    filterState(str(inputParameters[1]))
                
                case 'filter-lt':
                    try:
                        filterLessThan(inputParameters[1],inputParameters[2],int(inputParameters[3]))
                    except ValueError:
                        print("Please Provide valid inputs")
                    except TypeError:
                        print("Please provide Integer/String")
                
                case 'filter-gt':
                    try:
                        filterGreaterThan(inputParameters[1],inputParameters[2],int(inputParameters[3]))
                    except ValueError:
                        print("Please Provide valid inputs")
                    except TypeError:
                        print("Please provide Integer/String")
                    
                    
                
                case _:
                    raise ("Operation Type Invalid: please check spelling and punctuation")


if __name__ == '__main__':
    if len(sys.argv) == 2:
        try:
            main()
        
        except FileNotFoundError as esc:
            print("Cannot Find File, please provide a valid file.")

    else:
        if len(sys.argv) == 1:
            print("Please Provide an Ops File")
        elif len(sys.argv) > 2:
            print("Too many Arguements, Please provide just the Ops file")



