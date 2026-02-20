import sys

def whatis():
  try:
    try:
      if len(sys.argv) < 2:
        exit()
      toint = int(sys.argv[1])
    except ValueError:
      raise AssertionError("Argument is not an integer")
    if len(sys.argv) != 2:
      raise AssertionError("More than one argument is provided")
    if toint % 2 == 0:
      print("I'm Even.")
    else:
      print("I'm Odd.")
  except AssertionError as e:
    print(AssertionError.__name__ + ":", e)

if __name__ == '__main__':
  whatis()