class TemperatureConverter:
    def __init__(self, celsius):
        # Instance data belongs to this particular converter object.
        self.celsius = celsius

    def to_fahrenheit(self):
        # This instance method uses the object's Celsius value.
        return self.celsius * 9 / 5 + 32

    @staticmethod
    def to_celsius(fahrenheit):
        # This static method only needs the value passed to it.
        return (fahrenheit - 32) * 5 / 9


def main():
    # Create an object and call its instance method.
    converter = TemperatureConverter(25)
    print(f"25°C in Fahrenheit: {converter.to_fahrenheit()}°F")

    # Call the static method directly on the class; no object is needed.
    print(f"77°F in Celsius: {TemperatureConverter.to_celsius(77)}°C")


if __name__ == "__main__":
    main()
