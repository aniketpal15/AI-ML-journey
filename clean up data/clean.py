import json
word_numbers = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10
}




def printdata(data_path):
    with open(data_path,"r") as f:
        py_obj = json.load(f)
        print(py_obj)



def cleandata(data_path):
    py_obj ={}
    with open(data_path,"r") as f:
        py_obj = json.load(f)
        for detail in py_obj:

            #for no name
            if( "name" not in detail):
                detail["name"] = None
            if detail["name"] == "" or detail["name"] == None:
                detail["name"] = "No Name"

            #for rating
            if( "rating" not in detail):
                detail["rating"] = None
            if isinstance(detail["rating"], str) and detail["rating"].strip().lower() in word_numbers:
                detail["rating"] = word_numbers[detail["rating"].strip().lower()]
            if detail["rating"] in (None, ""):
                detail["rating"] = "0"

            
            #for feedback
            if( "feedback" not in detail):
                detail["feedback"] = None


            # for age
            if( "age" not in detail):
                detail["age"] = None
            if detail["age"] == "":
                detail["age"] = None

    with open(data_path,"w") as f:
        json.dump(py_obj,f,indent=4,sort_keys = True)
            
            

def seeddata(data_path):
    new_data =[
    {"name": "", "rating": "5 ", "feedback": "Great product !! ", "age": "25"},
    {"name": "Bob", "rating": "four", "feedback": "ok but late Delivery", "age": "30"},
    {"name": " Charlie", "rating": "two", "feedback": "BAD EXPERIENCE "},
    {"name": "Diana", "feedback": "Loved it!", "rating": "5", "age": "28"},
    {"name": "Eve", "rating": "3.5", "feedback": "Average - could be better", "age": "20"},
    {"name": "Alice", "rating": "5", "feedback": "Great product again!", "age": "25"}
]
    with open(data_path,"w") as f:
        json.dump(new_data,f,indent=4,sort_keys = True)
                

printdata("clean up data/data.json")
print()
cleandata("clean up data/data.json")
print()
printdata("clean up data/data.json")
print()
seeddata("clean up data/data.json")
print()
printdata("clean up data/data.json")
