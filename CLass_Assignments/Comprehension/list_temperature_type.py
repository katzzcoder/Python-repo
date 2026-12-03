# Given a list of temperatures, classify each temperature based on the following conditions:
# - If the temperature is greater than or equal to 30, assign "Hot".
# - Otherwise, assign "Normal".

temperatures = [22, 35, 28, 40, 30, 18, 32]

temp_classification = ['Hot' if t >=30 else 'Normal' for t in temperatures]

print(temp_classification)

