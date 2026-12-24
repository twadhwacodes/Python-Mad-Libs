print("Mad Lib")
print("-" * 75)
print("Intro")
print("." * 75)
print(
    "Mad Libs is a phrasal template word game where players supply words by "
    "part of speech (like nouns, verbs, etc.) to fill in hidden story blanks, "
    "then read the absurd result aloud."
)
print("-" * 75)
print("How To Play")
print("." * 75)
print("* The user will be provided with a list of categories to choose from")
print("* After choosing, the user will be asked certain questions to answer")
print("* The program will plug those answers into the story and read it straight through")
print("-" * 75)

while True:
    print("Menu")
    print("." * 75)
    print("1. Coding Disaster")
    print("2. Late-Night Study Session")
    print("3. Casino / Game Night")
    print("4. Tech Support Call")
    print("5. Epic Quest")
    print('6. The "Totally Legit" Excuse')
    print("7. Unhinged Product Review")
    print("8. Breaking News Alert")
    print("9. Boss Fight Intro")
    print("10. Restaurant Menu Disasters")
    print('11. The "Totally Functional Adult" LinkedIn Post')
    print("12. Dating App Bio")
    print("13. HR Exit Interview")
    print("14. Financial Advisor Consultation")
    print("15. Group Chat Mute Confession")
    print('16. The "Totally Normal" Alibi')
    print("17. Unsolicited Life Advice")
    print("18. Bad Decision Receipt")
    print("19. Exit")

    raw_choice = input("Choose which story to enjoy:- ").strip()
    if not raw_choice.isdigit():
        print("Please enter a valid number.")
        continue
    choice = int(raw_choice)

    if choice == 1:
        place = input("Enter a place:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        verb_past_tense = input("Enter a verb in past form:- ").lower()
        noun = input("Enter a noun:- ").lower()
        print("Coding Disaster")
        print(
            f"Today at {place}, a {adjective} programmer tried to fix {noun_plural} "
            f"while {verb_ing}, and accidentally {verb_past_tense} the entire {noun}."
        )

    elif choice == 2:
        number = int(input("Enter a number:- "))
        adjective = input("Enter an adjective:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        food = input("Enter a food:- ").lower()
        celebrity = input("Enter a celebrity name:- ").lower()
        object_ = input("Enter an object:- ").lower()
        print("Late-Night Study Session")
        print(
            f"It was {number} AM and my {adjective} brain convinced me that {noun_plural} "
            f"were actually {food}. Ten minutes later, {celebrity} knocked on the door "
            f"holding a {object_}."
        )

    elif choice == 3:
        exclamation = input("Enter an exclamation:- ").lower()
        number = input("Enter a number:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        color = input("Enter a colour:- ").lower()
        animal = input("Enter an animal:- ").lower()
        place = input("Enter a place:- ").lower()
        print("Casino / Game Night")
        print(
            f'I sat down with {exclamation} in my voice and bet {number} {noun_plural} '
            f'on a {color} card. The dealer stared at me like a {animal} and said, '
            f'"Bro, this is a {place}."'
        )

    elif choice == 4:
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        noun = input("Enter a noun:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        object_ = input("Enter an object:- ").lower()
        adverb = input("Enter an adverb:- ").lower()
        company_or_person = input("Enter a company or a person:- ")
        print("Tech Support Call")
        print(
            f'"Have you tried {verb_ing} your {noun}?" asked the {adjective} agent. '
            f"I said no, so I threw my {object_} out the window and {adverb} blamed "
            f"{company_or_person}."
        )

    elif choice == 5:
        adjective = input("Enter an adjective:- ").lower()
        place = input("Enter a place:- ").lower()
        villain_name = input("Enter a villain name:- ").lower()
        object_ = input("Enter an object:- ").lower()
        material = input("Enter a material:- ").lower()
        emotion = input("Enter an emotion:- ").lower()
        print("Epic Quest")
        print(
            f"Only the {adjective} hero of {place} can defeat {villain_name} using a "
            f"{object_} made of {material} and a {emotion} battle cry."
        )

    elif choice == 6:
        animal = input("Enter an animal:- ").lower()
        adverb = input("Enter an adverb:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        place = input("Enter a place:- ").lower()
        number = input("Enter a number:- ").lower()
        food = input("Enter a food:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        print('The "Totally Legit" Excuse')
        print(
            f"Sorry I'm late, professor—my {animal} got {adverb} arrested for {verb_ing} "
            f"{noun_plural} inside {place}, and the bail required {number} {food} and "
            f"a {adjective} handshake."
        )

    elif choice == 7:
        noun = input("Enter a noun:- ").lower()
        relative_or_pet = input("Enter a relative or a pet:- ").lower()
        verb_past_tense = input("Enter a verb in past tense:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        food = input("Enter a food:- ").lower()
        color = input("Enter a colour:- ").lower()
        number = input("Enter a number:- ").lower()
        print("Unhinged Product Review")
        print(
            f"Five stars. Bought this {noun} for my {relative_or_pet} and it immediately "
            f"{verb_past_tense} my Wi-Fi router. Smells like {adjective} {food}, glows "
            f"{color}, and honestly? Best {number} bucks I've ever wasted."
        )

    elif choice == 8:
        place = input("Enter a place:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        adverb = input("Enter an adverb:- ").lower()
        liquid = input("Enter a liquid:- ").lower()
        verb = input("Enter a verb:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        celebrity = input("Enter a celebrity name:- ").lower()
        number = input("Enter a number:- ").lower()
        object_ = input("Enter an object:- ").lower()
        print("Breaking News Alert")
        print(
            f"BREAKING: Scientists at {place} just discovered that {noun_plural} are "
            f"{adverb} powered by {liquid}. Experts warn: do NOT {verb} near a "
            f"{adjective} {celebrity} unless you have {number} {object_} ready."
        )

    elif choice == 9:
        villain_or_boss = input("Enter a villain or a boss:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        object_ = input("Enter an object:- ").lower()
        number = input("Enter a number:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        emotion = input("Enter an emotion:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        place = input("Enter a place:- ").lower()
        print("Boss Fight Intro")
        print(
            f"{villain_or_boss} has entered the chat—wielding a {adjective} {object_} "
            f"and {number} cursed {noun_plural}. Your only weakness is {emotion}, and "
            f"your only attack is {verb_ing} at {place}."
        )

    elif choice == 10:
        adjective = input("Enter an adjective:- ").lower()
        animal = input("Enter an animal:- ").lower()
        plural_food = input("Enter a plural food:- ").lower()
        liquid = input("Enter a liquid:- ").lower()
        exclamation = input("Enter an exclamation:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        print("Restaurant Menu Disasters")
        print(
            f"Today's chef special: {adjective} {animal} tartare served over {plural_food}, "
            f"drizzled with {liquid} and garnished with {exclamation}! Side effects may "
            f"include {verb_ing} uncontrollably."
        )

    elif choice == 11:
        adverb = input("Enter an adverb:- ").lower()
        job_title = input("Enter a job title:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        number = input("Enter a number:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        noun = input("Enter a noun:- ").lower()
        company_name = input("Enter a company name:- ").lower()
        emotion = input("Enter an emotion:- ").lower()
        print('The "Totally Functional Adult" LinkedIn Post')
        print(
            f"Thrilled to announce I am {adverb} pivoting from {job_title} to {adjective} "
            f"freelance {noun_plural}. After {number} hours of {verb_ing} on a {noun}, "
            f"I've learned that {company_name} was really just {emotion} in a blazer. Agree?"
        )

    elif choice == 12:
        footwear = input("Enter a footwear:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        number = input("Enter a number:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        year_or_era = int(input("Enter a year:- "))
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        red_flag_noun = input("Enter a red flag noun:- ").lower()
        household_item = input("Enter a household item:- ").lower()
        food = input("Enter a food:- ").lower()
        print("Dating App Bio")
        print(
            f'6\'2" in {footwear}, emotionally {adjective}, and currently paying off '
            f"{number} {noun_plural} from a {year_or_era} mistake. Looking for someone "
            f"who loves {verb_ing}, ignores {red_flag_noun}, and won't ask why my "
            f"{household_item} smells like {food}."
        )

    elif choice == 13:
        manager_name = input("Enter a manager's name:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        verb = input("Enter a verb:- ").lower()
        number = int(input("Enter a number:- "))
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        adjective_2 = input("Enter a second adjective:- ").lower()
        print("HR Exit Interview")
        print(
            f"Honestly, {manager_name} was a {adjective} mentor—right up until they asked "
            f"me to {verb} {number} spreadsheets before lunch. I'm leaving to pursue my "
            f"lifelong dream of {verb_ing} {noun_plural} and finally getting {adjective_2} sleep."
        )

    elif choice == 14:
        adjective = input("Enter an adjective:- ").lower()
        number = int(input("Enter a number:- "))
        liquid = input("Enter a liquid:- ").lower()
        verb_past_tense = input("Enter a verb in past tense:- ").lower()
        noun = input("Enter a noun:- ").lower()
        color = input("Enter a colour:- ").lower()
        object_ = input("Enter an object:- ").lower()
        print("Financial Advisor Consultation")
        print(
            f'"First," said the {adjective} banker, "stop buying {number} {liquid} '
            f'a day." I nodded, opened royal_casino.py, and immediately '
            f"{verb_past_tense} my {noun} on a {color} hunch. He sighed and handed me a {object_}."
        )

    elif choice == 15:
        group_name = input("Enter a group name:- ").lower()
        adverb = input("Enter an adverb:- ").lower()
        celebrity = input("Enter a celebrity's name:- ").lower()
        number = int(input("Enter a number:- "))
        noun_plural = input("Enter a plural noun:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        print("Group Chat Mute Confession")
        print(
            f"I didn't mean to leave the {group_name} chat—I just got {adverb} tired of "
            f"{celebrity} hot takes and {number} voice notes about {noun_plural}. My lawyer "
            f"says {verb_ing} in airplane mode is technically self-defense."
        )

    elif choice == 16:
        body_part_pg = input("Enter a body part:- ").lower()
        number = int(input("Enter a number:- "))
        liquid = input("Enter a liquid:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        place = input("Enter a place:- ").lower()
        animal = input("Enter an animal:- ").lower()
        verb_ing = input("Enter a verb in '-ing' form:- ").lower()
        print('The "Totally Normal" Alibi')
        print(
            f"Officer, I swear on my {body_part_pg}: I only had {number} {liquid}s before "
            f"I tried to parallel-park {noun_plural} outside {place}. My {animal} was "
            f"literally {verb_ing} in the backseat—what was I supposed to do?"
        )

    elif choice == 17:
        celebrity = input("Enter a celebrity's name:- ").lower()
        verb = input("Enter a verb:- ").lower()
        noun = input("Enter a noun:- ").lower()
        number = int(input("Enter a number:- "))
        adjective = input("Enter an adjective:- ").lower()
        noun_plural = input("Enter a plural noun:- ").lower()
        emotion = input("Enter an emotion:- ").lower()
        company_or_brand = input("Enter a company's or a brand's name:- ").lower()
        print("Unsolicited Life Advice")
        print(
            f"If {celebrity} tells you to {verb} your {noun}, do NOT look them in the eye. "
            f"Just nod, take {number} {adjective} {noun_plural}, and blame the {emotion} on "
            f"{company_or_brand}."
        )

    elif choice == 18:
        number_1 = int(input("Enter a number:- "))
        food = input("Enter a food:- ").lower()
        number_2 = int(input("Enter a number:- "))
        noun_plural = input("Enter a plural noun:- ").lower()
        adjective = input("Enter an adjective:- ").lower()
        villain_or_boss = input("Enter a villain or boss:- ").lower()
        print("Bad Decision Receipt")
        print(
            f'Itemized loss: {number_1} overpriced {food}, {number_2} questionable '
            f'{noun_plural}, and {adjective} regret. Final verdict from {villain_or_boss}: '
            f'"Honestly, you deserved that."'
        )

    elif choice == 19:
        print("Exiting")
        break
    else:
        print("Please enter a valid choice")
