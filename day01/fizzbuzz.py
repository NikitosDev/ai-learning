def fizzbuzz(value: int) -> str:
    if value % 5 == 0 and value % 3 == 0:
        return "FizzBuzz"
    elif value % 5 == 0:
        return "Buzz"
    elif value % 3 == 0:
        return "Fizz"
    else:
        return str(value)


if __name__ == "__main__":
    for i in range(1, 101):
        print(fizzbuzz(i))

    assert fizzbuzz(7) == "7", "Exception number"
    assert fizzbuzz(10) == "Buzz", "5 % 5 = 0"
    assert fizzbuzz(9) == "Fizz", "3 % 3 = 0"
    assert fizzbuzz(15) == "FizzBuzz", "(15 % 3 && 15 % 5) = 0"
