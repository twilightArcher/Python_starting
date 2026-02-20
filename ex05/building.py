import sys


def calculate_sings(text):
    characters = 0
    up_letters = 0
    low_letters = 0
    punct = 0
    spaces = 0
    digits = 0
    for char in text:
        if char.isupper():
            up_letters += 1
        elif char.islower():
            low_letters += 1
        elif char.isdigit():
            digits += 1
        elif char == " ":
            spaces += 1
        elif char in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~":
            punct += 1
        characters += 1
    print(f"The text contains {characters} characters:")
    print(f"{up_letters} upper letters")
    print(f"{low_letters} lower letters")
    print(f"{punct} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


def main():
    try:
        if len(sys.argv) < 2:
            try:
                s = input("What is the text to count?\n")
                s += "\n"
            except EOFError:
                pass
        elif len(sys.argv) == 2:
            s = sys.argv[1]
        elif len(sys.argv) > 2:
            raise AssertionError("More than one argument is provided")
        calculate_sings(s)

    except AssertionError as e:
        print(AssertionError.__name__ + ":", e)


if __name__ == '__main__':
    main()
