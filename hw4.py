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

def filterGreaterThan(type: str, field:str, number:int) -> None:
    global dataList
    newList = dataList.copy()
    if (type != "Education" or "Ethnicity" or "Income"): # checks if type does not match the given types
        print("Invalid Filter, try filtering by 'Education', 'Ethnicity', or 'Income'")
    if number <= 0 or number >= 100: # checks if the percents are less than or equal to 0 and greater than or equal to 100
        print("Invalid percentage, please use a number between 1 and 99") 
    else:
        if type == "Education":
            newList = hw3.education_greater_than(newList, field, number)
            if newList == []:
                print("The field you were trying to filter is incorrect, please input a field that is case correct")
            else:
                print(dataList)
 
 # TODO implement Ethnicity and Income Types


def main() -> None:
    with open(sys.argv[1]) as userFile: #opens file
        for line in userFile: # reads each input line by line
            res = re.split(r'[.:\n]', line) #splits the string at : and . and \n
            print(res)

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



