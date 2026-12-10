print("=== Smart School Day Planner ===")
print("Answer 3 quick questions and I will plan your day!\n")

day = input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather = input("What is the weather? (sunny / rainy / cloudy): ").strip().lower()
homework = input("Is your homework done? (yes / no): ").strip().lower()

print()
print(f"=== Your Plan for {day} ===")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("Day type: Weekends - enjoy your free time!")
elif day == "Tuesday":
    print("Day type: best day ever by the way")
elif day == "Friday":
    print("WOO HOO!! Last day of the week!!")
elif day in ("Monday", "Wednesday", "Thursday"):
    print("Day type: ehh boring normal day")
else:
    print("Day type: day not recognised. please check your spelling!!")

if weather == "sunny" and homework == "yes":
    print("After school: Head to the park and go play!")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip: Pack an umbrella just in case!")

if not (homework == "yes"):
    print("Homework: Not done yet. Go do your homework!!!")

if weather == "rainy" and not (homework == "yes"):
    print("Best thing to do: STAY INSIDE AND DO HOMEWORK! 😾")
elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):
    print("Best thing to do: go shopping! 🛍️")
elif day in ("Saturday", "Sunday") and weather == "sunny":
    print("Best thing to do: go have some fun!!")
else:
    print("Best thing to do: chillax 😎")

print()
print("Your plan is completed!! Have a wonderful day!!")
