def trip():
    destination = str(input("destination? "))
    distance = str(input("How far is it? "))
    mpg = float(input("What is your car's miles per gallon? "))
    gas_costs = float(input("What is the current cost of gas per gallon? "))
    motel_cost = float(input("What is the cost of a motel per night? "))
    nights = int(input("How many nights will you be staying? "))

    gallons_needed = float(distance) / mpg
    total_gas_cost = gallons_needed * gas_costs
    total_motel_cost = motel_cost * nights
    total_trip_cost = total_gas_cost + total_motel_cost
    print("The total cost of your trip to " + destination + " will be: $" + str(total_trip_cost))

trip()

