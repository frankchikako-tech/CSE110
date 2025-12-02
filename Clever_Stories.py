# I asked the user these questions
print()
adjective = input("Enter an adjective: ")
animal = input("Enter a name of an animal: ")
verb_1 = input("Enter a verb: ")
exclamation =input ("Enter an exclamation: ")
verb_2 = input("Enter a new verb: ")
verb_3 = input("Enter a new verb: ")
# i created a variable for the story
story = (
    f"The other day, I was really in trouble. It all started when I saw a very "
     f"{adjective} {animal} {verb_1} down the hallway."
     f"\"{exclamation.capitalize()}!\" I yelled. But all I could think to do was to "
     f"{verb_2} over and over. Miraculously, that caused it to stop, but not before "
      f"it tried to {verb_3} right in front of my family."
)

print()
print(story)
print()