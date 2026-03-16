# 🏁 Pit Stop Timing Optimizer 🔧
#
# 1. Ask the user for the total race time in seconds.
# 2. Ask how many pit stops were made.
# 3. Ask for the average pit stop duration (in seconds).
#
# Then:
# - Calculate the total pit stop time.
# - Calculate the percentage of the race spent in the pits.
# - Round the percentage to 2 decimal places.
#
# Finally, print all of the following:
# - Total pit stop time in seconds
# - Percentage of race time spent in pits
# - A final message if pit time > 5% of the race: "You need a new pit crew. 🛠️"

total_time=input("Toal race time ?")
pit_stops=input("How many pitstops ?")
duration=input("Average duration in seconds ?")

total_time_pitstop= float(pit_stops)*float(duration)
percentage=float(total_time_pitstop)/float(total_time)*100

rounded_percentage=round(percentage, 2)

print(f"The total time for pitstops was {total_time_pitstop} seconds, thats {rounded_percentage} % of the total race time!")

if total_time_pitstop > float(total_time)*0.05:
    print("You need a new pit crew. 🛠️")
else:
    print("Your crew is fast!!!!!!")











#print(percentage)
