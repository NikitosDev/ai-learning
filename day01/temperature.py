from enum import StrEnum


class TemperatureUnitSystem(StrEnum):
    FAHRENHEIT = "F"
    CELSIUS = "C"


def temperature_converter(value: str) -> str:

    parsing_result = value_parsing(value)

    if parsing_result[0] is None and parsing_result[1] is None:
        return "You entered incorrect data. Please enter like: 36.6F or 36.6C"
    elif parsing_result[1] is None:
        return "You entered incorrect temperature value"
    elif parsing_result[0] is None:
        return "You entered incorrect unit system"

    temp_value = parsing_result[1]

    match parsing_result[0]:
        case TemperatureUnitSystem.FAHRENHEIT:
            result = (temp_value - 32) * 5 / 9
            return f"{result:.1f}{TemperatureUnitSystem.CELSIUS.value}"
        case TemperatureUnitSystem.CELSIUS:
            result = (temp_value * 9 / 5) + 32
            return f"{result:.1f}{TemperatureUnitSystem.FAHRENHEIT.value}"


def value_parsing(value: str) -> tuple[TemperatureUnitSystem | None, float | None]:
    final_str = value.strip().upper()
    unit_system_value = final_str[-1]
    temp_value_index = len(final_str) - 1
    temp_value_str = final_str[:temp_value_index]

    try:
        unit_system = TemperatureUnitSystem(unit_system_value)
    except ValueError:
        unit_system = None

    try:
        temp_value = float(temp_value_str)
    except ValueError:
        temp_value = None

    return (unit_system, temp_value)


if __name__ == "__main__":
    while True:
        text = input("Enter temp: ")

        if text == "q":
            print("Bye!")
            break

        if len(text.strip()) > 0:
            result = temperature_converter(text)
            print(result)

        print("Done! Try Again!")
