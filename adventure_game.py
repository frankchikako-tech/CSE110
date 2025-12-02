# I added more choices and outcomes to the adventure game to make it more engaging and complex.





print("The jungle is quiet as you move thick vines out of the way and see the entrance to the Temple of Vahar, an old building said to hold great treasures and dangerous secrets.")
print("\nThe stone doorway stands in front of you, big and dark, like the open mouth of a huge animal.")

ch1= input("\nIt is time to decide; would ENTER the temple, EXPLORE around it or RETURN home? The choice is yours ").strip().lower()

if ch1== "enter":
    print("\nThe stone door closes loudly behind you. Your torchlight shakes and shows old carvings of ancient gods on the walls.")
    ch11= input("Two paths lies ahead; Do you take the STAIRCASE going down or the CORRIDOR in front of you? ").strip().lower()
    if ch11== "staircase":
        print("\nYou walk down the stairs until you reach a big underground room. Water drips from the ceiling, and strange echoes fill the air.")
        ch112= input("At the bottom, you find two curious features: a glowing CHEST or a shadowy TUNNEL ").strip().lower()
        if ch112== "chest":
            print("\nThe chest sits on a stone altar, glowing faintly blue")
            ch1121= input("Do you OPEN the chest, EXamine it closely or LEAVE it alone? ").strip().lower()
            if ch1121== "open":
                print("\nA bright light flashes. When you can see again, a golden crown is on your head. You are now the new guardian of the temple.")
            elif ch1121== "examine":
                print("\nYou see warning signs on the chest. Suddenly, gears move and a hidden door opens. You escape safely with new knowledge.")
            elif ch1121== "leave":
                print("\nYou walk away, but the room closes around you. You are trapped forever.")
            else:
                print("\nIndecision grips you, and the temple's magic overwhelms you. You become part of its eternal mystery.")               
        elif ch112== "tunnel":
            print("\nYou crawl through the winding tunnel until it opens into a strange underground lake.")
            ch1122= input("Do you SWIM across, WAIT to see if something appears, or THROW a stone into the water? ").strip().lower()
            if ch1122== "swim":
                print("\nHalfway across, glowing fish swirl around you, guiding you safely to a hidden exit. You emerge into sunlight forever changed.")
            elif ch1122== "wait":
                print("\nA skeletal boat silently floats toward you. You board it... and are ferried into a deeper level of the temple, never to return.")
            elif ch1122== "throw":
                print("\nThe splash awakens a massive creature beneath the lake. It rises, eyes glowing. You run, but it’s too late.")
            else:
                print("\nYour hesitation angers the temple spirits. The tunnel collapses, trapping you forever.")
        else:
            print("\nYour uncertainty causes the temple to react. The chamber vanishes, leaving you lost in an endless void.")
    elif ch11== "corridor":
        print("\nThe corridor echoes with distant breathing. You spot flickering shadows and ancient murals.")
        ch113= input("Ahead, two distinct routes apper: a side DOOR carved with symbols, or the main HALL leading deeper into darkness. Which do you choose? ").strip().lower()
        if ch113== "door":
            print("\nYou gently push it open and find a library filled with dusty scrolls.")
            ch1131= input("Do you READ the scrolls, SEARCH the room, or BURN the scrolls ? ").strip().lower()
            if ch1131== "read":
                print("\nYou discover forbidden knowledge about Vahar’s lost civilization. Your mind is filled with visions… and you gain an ability to see glimpses of the future.")
            elif ch1131== "search":
                print("\nBehind a shelf, you find a passage leading to treasure untouched for centuries. You leave rich and triumphant.")
            elif ch1131== "burn":
                print("\nThe flames awaken the spirits guarding the library. They surround you — and your adventure ends in ghostly silence.")
            else:
                print("\nYour uncertainty causes the temple to react. The library vanishes, leaving you lost in an endless void.")
        elif ch113== "hall":
            print("\nThe hall is lined with statues of giant warrior-gods. As you walk, the floor trembles.")
            ch1132= input("Do you TOUCH one of the statues, RUN to the end of the hall, or PRAY to the gods? ").strip().lower()
            if ch1132== "touch":
                print("\nThe statue comes to life, examining you. Finding courage in you, it grants you a gemstone with ancient power.")
            elif ch1132== "run":
                print("\nThe statues animate and chase you, but you burst through the exit just in time, collapsing outside, barely alive.")
            elif ch1132== "pray":
                print("\nheart of the temple The ground glows beneath your feet. The statues bow. A secret passage opens, leading you to the temple’s greatest treasure.")
            else:
                print("\nThe hall shifts and warps, trapping you in an endless maze of stone.")
        else:
            print("\nYour uncertainty causes the temple to react. The hall vanishes, leaving you lost in an endless void.")
    else:
        print("\nYour uncertainty causes the temple to react. The entrance vanishes, leaving you lost in an endless void.")        
elif ch1== "explore":
    print("\n You walk around the temple, pushing through the jungle brush. Suddenly you notice fresh footprints.")
    ch12= input("They lead towards the forest; do you FOLLOW the footprints or IGNORE them and explore elsewhere? ").strip().lower()
    if ch12== "follow":
        print("\nFollowing the tracks, you discover a hiden camp")
        ch121= input("Do SEARCH the camp or WAIT for someone to return? ").strip().lower()
        if ch121== "search":
            print("\nYouIn the abandoned tent, you find maps, journals, and strange artifacts")
            ch1211= input("Do you TAKE the map, READ the journal, or DESTROY the artifacts? ").strip().lower()
            if ch1211== "take":
                print("\nYou gain detailed knowledge of every hidden chamber in the temple, making you the world’s greatest living explorer.")
            elif ch1211== "read":
                print("\nThe journal contains warnings about a curse. As you finish reading, the ground shifts, saving you from stepping into a deadly trap.")
            elif ch1211== "destroy":
                print("\nThe moment you smash the artifacts, spirits awaken. They chase you through the jungle. You do not escape.")
            else:
                print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
        elif ch121== "wait":
            print("\nYou sit by thr fire until three explorers return, surprisedbut friendly.")
            ch1212= input("Do you JOIN their expecdition, ASK about their findings, or LEAVE quietly ? ").strip().lower()
            if ch1212== "join":
                print("Together, you form a successful, lifelong team of adventurers and later find many treasures ")
            elif ch1212== "ask":
                print("Their answers reveal they're hiding something, you uncover a conspiracy about the temple's true purpose.")
            elif ch1212== "leave":
                print("\nYou slip away silently, but one explorer follows you… revealing they were expecting you. Your destiny changes forever.")
            else:
                print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
        else:
            print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
    elif ch12== "ignore":
        print("\nYou walk away from the footprints and head into the vast jungle.")
        ch122= input("Soon, the heat becomes unbearable; do you SHOUT for help or REST under a shaded rock? ").strip().lower()
        if ch122== "shout":
            print("\nYour voice echoes. After a long pause, someone answers.")
            ch1221= input("Do you FOLLOW the voice, STAY where you are or RUN the opposite direction? ").strip().lower()
            if ch1221== "follow":
                print("\nA traveler rescues you and gives you essential survival knowledge for the jungle.")
            elif ch1221== "stay":
                print("\nHours pass, and the heat becomes deadly. You are eventually rescued — barely alive.")
            elif ch1221== "run":
                print("\nYou get lost deeper in the forest. Night falls, and you don't survive the cold.")
            else:
                print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
        elif ch122== "rest":
            print("\nThe offers little relief.")
            ch1222= input("Do you SLEEP for a while, DRINK from a nearby stream or MOVE again before collapsing? ").strip().lower()
            if ch1222== "sleep":
                print("\nYou drift into a dream .... and never wake.")
            elif ch1222== "drink":
                print("\nThe water heals your strength, it's from hidden spring of Vahar. You  regain energy and find your way out of the jungle.")
            elif ch1222== "move":
                print("\nPushing yourself, you stumble onto a hunter's trail and are rescued.")
            else:
                print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
        else:
            print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")
    else:
        print("\nYour hesitation causes the jungle to close in around you, trapping you forever.")                          
elif ch1== "return":
    print("\nYou feel a pull to explore the temple another day. As you turn back, the jungle seems to part, guiding you safely home. Sometimes, the greatest adventure is knowing when to wait for the right moment.")
    print("You return home safely, but destiny whispers that the Temple of Vahar is not done with you yet.")
else:
    print("\nIndecision grips you, and the jungle's magic overwhelms you. You become part of its eternal mystery.")






             






















#elif ch1== "explore":
  #  print()


#else:
 #   print("return")


























#print("You open the chest to find it filled with gold coins and precious gems! You've found the treasure of Vahar!")