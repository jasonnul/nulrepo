print("🚌 🚋 Welcome to the Transport for London bus fare calculator 🚄 🛳️")
print("===================================================================")

bus_fare_adult = 1.85

# ask the user for their name and the number of adult travellers
user_name = input("Hi, what is your name? ")
print("Hi,",user_name)
adult_travellers = int(input("How many adults are travelling in total? "))
while adult_travellers == 0:
    adult_travellers = int(input("This app needs at least one adult traveller, please try again. How many adults are travelling in total? "))

# calculate the costs
travel_cost = bus_fare_adult * adult_travellers
max_cost = 5.55 * adult_travellers
travel_bus = int(input("How many buses are you taking? "))

# inform the user how much the cost will be
if travel_bus == 0:
    print(user_name, ", you are taking no buses so the cost is £0.00, have a lovely walk! 👞👟👠👡👢")

elif travel_bus < 3:
    print(user_name, travel_bus,"journey will be under the daily price cap per person and will cost £",round(travel_cost,2)," in total")
    if travel_bus == 1:
        print(user_name,"have a lovely bus ride 🚌")
    elif travel_bus == 2:
        print(user_name,"enjoy your bus rides 🚌🚌")

        
elif travel_bus == 3:
    print("This comes to the daily cap of £5.55 per person, so will cost £",round(travel_cost,2),"in total")
    print(user_name,"enjoy your bus rides 🚌🚌🚌")

else:
    print("This will be above the daily price cap, so you will be charged no more than £5.55 per person.",user_name,"the total cost for this journey will be £",round(max_cost,2))
    print("🚌🚌🚌🚌🚌 This sounds like a busy day on the buses for you,",user_name,"! 🚌🚌🚌🚌🚌")

print("Thank you for using the TfL bus fare calculator today! 👋😊")