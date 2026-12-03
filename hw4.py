import hw3
import sys
import data
import build_data
import re

dataList = build_data.get_data()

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
                dataList = hw3.education_greater_than(newList, field, number)

        case 'Ethnicity':
                dataList = hw3.ethnicity_greater_than(newList, field, number)

        case 'Income':
                dataList = hw3.below_poverty_level_greater_than(newList, field, number)
            
        case _: # if for whatever reason, the type is not any of cases above
                print("Invalid Filter, try filtering by 'Education', 'Ethnicity', or 'Income'")

    print("Filter:" + field + " gt "+ str(number)+ "("+ str(len(dataList)) +" entries)")


def filterLessThan(type: str, field:str, number:float) -> None:
    global dataList

    match type: # use match cases for each type of filter

        case 'Education':
            if field != ("High School or Higher" or "Bachelor's Degree or Higher"): # if education does not filter with the specified fields, raise a value error
                raise ValueError("Invalid education field, try 'High School or Higher' or ' Bachelor's Degree or Higher'")
            dataList = hw3.education_less_than(dataList, field, number)


        case 'Ethnicity':
            if field == str(2):
                raise ValueError("Invalid ethnicity field, try something like 'Asian Alone' or 'White Alone' ")
            dataList = hw3.ethnicity_less_than(dataList, field, number)


        case 'Income':
            if field != "Persons Below Poverty Level":
                raise ValueError("Invalid Poverty Field, try 'Persons Below Poverty Level'")
            dataList = hw3.below_poverty_level_less_than(dataList, number)

        case _: # if for whatever reason, the type is not any of cases above
            raise ValueError("Invalid Filter, try filtering by 'Education', 'Ethnicity', or 'Income'")

    print("Filter:" + field + " gt "+ str(number)+ "(" + str(len(dataList)) + " entries)")

def main() -> None:
    with open(sys.argv[1]) as userFile: #opens file
        for line in userFile: # reads each input line by line
            inputParameters = re.split(r'[.:\n]', line) #splits the string at : and . and \n
            print(inputParameters)
            
            match inputParameters[0]: # use match case to check which operation to execute
                
                case 'display':
                    display()
                
                case 'population-total':
                    populationTotal()
                
                case 'population':
                    print(inputParameters[0])
                
                case 'percent':
                    print(inputParameters[0])
                
                case 'filter-state':
                    filterState(str(inputParameters[1]))
                
                case 'filter-lt':
                    filterLessThan(inputParameters[1],inputParameters[2],int(inputParameters[3]))
                
                case 'filter-gt':
                    try:
                        filterGreaterThan(inputParameters[1],inputParameters[2],int(inputParameters[3]))
                    except ValueError:
                        "Please Provide an integer"
                
                case _:
                    print("Operation Type Invalid: please check spelling and punctuation")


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



