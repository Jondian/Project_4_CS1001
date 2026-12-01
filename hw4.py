import hw3
import sys
import data
import build_data

dataList = build_data.get_data()

def display() -> None:
    print(dataList)

def populationTotal() -> None:
    print(hw3.population_total(dataList))

def populationField()
    
def main() -> None:
    with open(sys.argv[1]) as userFile:
        for line in userFile:
            print(line)   

if __name__ == '__main__':
    if len(sys.argv) == 2:
        main()
    else:
        if len(sys.argv) == 1:
            print("Please Provide an Ops File")
        elif len(sys.argv) > 2:
            print("Too many Arguements, Please provide just the Ops file")



