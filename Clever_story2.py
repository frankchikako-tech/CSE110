
# I prompt the user
print()
print("Please enter the following: ")
print()
adj = input("adjective: ")
ani = input("animal: ")
verb_1 = input("verb: ")
exc = input("exclamation: ")
verb_2 = input("verb: ")
verb_3 = input("verb: ")
# I made the a variable for the story
story = (f"The other day, I was really in trouble. It all started when I saw a very {adj} {ani} {verb_1} down the hallway.\"{exc.capitalize()}!\" I yelled. But all I could think to do was to {verb_2} over and over. Miraculously, that caused it to stop, not before it tried to {verb_3} right in front of my family.")
print()
print("The story is: ")
print()
print(story)
# I ask if the user wants to play again
play_again = input("\nWould you like to create another story? (yes/no): ").strip().lower()

print("\nThanks for playing!")
