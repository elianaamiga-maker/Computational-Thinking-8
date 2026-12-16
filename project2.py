answer1 = input("You wake up. Would you like to go to Disneyland or Paris?")

if answer1 == "Disneyland" or answer1 == "disneyland":
    answer2 = input("Do you want to eat food, or go on rides?")
    if answer2 == "Eat food" or answer2 == "eat food":
        answer3 = input("Do you want churros or popcorn?")
        if answer3 == "churros" or answer3 == "Churros":
            print("You enjoy your churros!")
        elif answer3 == "popcorn" or answer3 == "Popcorn":
            print("The popcorn was poisoned and you died:(")
        else:
            print("Try again.")
    elif answer2 == "Go on rides" or answer2 == "go on rides" or answer2 == "rides":
        answer3 = input("Do you want to go on space mountain, matterhorn, the little mermaid, or the incredicoaster?")
        if answer3 == "space mountain" or answer3 == "Space mountain":
            print("You had a blast!")
        elif answer3 == "matterhorn" or answer3 == "Matterhorn":
            print("The matterhorn was incredible!")
        elif answer3 == "the incredicoaster" or answer3 == "incredicoaster" or answer3 == "The Incredicoaster":
            print("It was too fast for you and you flew off and died :'(")
        elif answer3 == "the little mermaid":
            print("You had a magical time!")
        else:
            print("Try again.")
    else:
        print("Try again.")
   
elif answer1 == "Paris" or answer1 == "paris":
    answer2 = input("Do you want to go to the Eiffel Tower or a bakery?")
    if answer2 == "Eiffel Tower" or answer2 == "eiffel tower":
        answer3 = input("Do you want to take photos from the bottom or climb to the top?")
        if answer3 == "take photos from the bottom" or answer3 == "take photos" or answer3 == "photos":
            print("You posted the picture and gained 5 million followers in one day!")
        elif answer3 == "climb to the top" or answer3 == "climb":
            print("You fell and died. That was stupid.")
        else:
            print("Please try again. That's not an option.")
    elif answer2 == "Bakery" or answer2 == "bakery":
        answer3 = input("Do you want a crossiant or a crepe?") 
        if answer3 == "Crossiant" or answer3 == "crossiant":
            print("Yum! You enjoyed it.")
        elif answer3 == "Crepe" or answer3 == "crepe":
            print("It was delicious!")
        else:
            print("Those aren't sold here!")
    else:
        print("That's not an option!")
else: 
    print("Try again.")
    