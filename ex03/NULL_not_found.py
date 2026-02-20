import math

def isNaN(value):
  return value != value

def NULL_not_found(object: any) -> int:

  type_names = {
    None: "Nothing",
    math.nan: "Cheese",
    '0': "Zero",
    '': "Empty",
    False: "Fake"
  }
  otherNan = float("NaN")
  flag = 0
  type_n = type_names.get(object, "Type not Found")
  if type_n == "Type not Found":
    flag = 1
  
  if type(object) == type(None):
    print(f"Nothing: {object} {type(object)}")
  elif isNaN(object) and type(object) == float:
    print(f"Cheese: {object} {type(object)}")
  elif object == 0 and type(object) == int:
    print(f"Zero: {object} {type(object)}")
  elif object == '':
    print(f"Empty: {object} {type(object)}")
  elif type(object) == str and type_n != "Type not Found":
    print(f"{object}: {type(object)}")
  elif not object and type(object) == bool:
    print(f"Fake: {object} {type(object)}")
  else:
    print("Type not found")
  
  if flag == 1:
    return(1)
  return(0)
