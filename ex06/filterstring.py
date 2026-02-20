import sys
from ft_filter import ft_filter


def main():
    """
    Accepts 2 arguments:
    1. string
    2. integer

    Returns - list with words that are longer than the integer
    """
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")

        string = sys.argv[1]
        integer = int(sys.argv[2])

        if not isinstance(string, str) or not isinstance(integer, int):
            raise AssertionError("the arguments are bad")
        filtered_string = \
            list(ft_filter(lambda x: len(x) > integer, string.split()))
        print(filtered_string)
    except ValueError as e:
        print("ValueError:", e)
    except AssertionError as e:
        print("AssertionError:", e)


if __name__ == "__main__":
    main()
