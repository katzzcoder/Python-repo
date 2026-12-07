# Convert each temperature from Celsius to Fahrenheit.
# Formula: Fahrenheit = (Celsius * 9 / 5) + 32
# Input:  [0, 10, 25, 30, 100]
# Output: [32, 50, 77, 86, 212]

farenheit_temperature =[]
def temperature_coverter(celcius_temperature):
    for t in celcius_temperature:
        ft = (t * 9 / 5) + 32
        farenheit_temperature.append(ft)
    return farenheit_temperature
temperature_coverter([0, 10, 25, 30, 100]) 
print(farenheit_temperature)
