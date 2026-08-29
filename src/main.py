from datetime import date
from utils import add, subtract, multiply

def main():
    print("Raduan Hasan")
    print("Today's date:", date.today())
    print("Add 5 + 3 =", add(5, 3))
    print("Subtract 5 - 3 =", subtract(5, 3))
    print("Multiply 5 * 3 =", multiply(5, 3))

if __name__ == "__main__":
    main()
