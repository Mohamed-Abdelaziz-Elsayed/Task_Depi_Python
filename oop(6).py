class TemperatureConverter:
    def __init__(self, temperature=0):
        self.temperature = temperature

    def set_temperature(self, temperature):
        self.temperature = temperature

    def celsius_to_fahrenheit(self):
        return (self.temperature * 9/5) + 32

    def fahrenheit_to_celsius(self):
        return (self.temperature - 32) * 5/9

    def celsius_to_kelvin(self):
        return self.temperature + 273.15

    def kelvin_to_celsius(self):
        return self.temperature - 273.15

    def fahrenheit_to_kelvin(self):
        return (self.temperature - 32) * 5/9 + 273.15

    def kelvin_to_fahrenheit(self):
        return (self.temperature - 273.15) * 9/5 + 32


temp = TemperatureConverter()

temp.set_temperature(25)
print("25°C to Fahrenheit:", temp.celsius_to_fahrenheit())

temp.set_temperature(77)
print("77°F to Celsius:", temp.fahrenheit_to_celsius())

temp.set_temperature(100)
print("100°C to Kelvin:", temp.celsius_to_kelvin())

temp.set_temperature(373.15)
print("373.15K to Celsius:", temp.kelvin_to_celsius())
