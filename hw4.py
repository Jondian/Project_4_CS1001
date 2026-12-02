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



