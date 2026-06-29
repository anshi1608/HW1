temperature = int(input("Enter the temperature in Celsius: "))
rain = input("Will it rain? (yes/no): ").lower().strip()

if rain == 'yes':
    print("Bring an umbrella! ☔")

if temperature > 25:
    print("Wear a T-shirt and shorts.")
elif 25< temperature >10:9

    print("Wear a jumper and jeans.")
else:
    print("Wear a warm coat, hat, and scarf!")