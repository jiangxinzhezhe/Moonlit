# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character("You")          # Player character
define f = Character("Parent")       # On the phone
define s = Character("Senior")       # Fellow student
define l = Character("Leasing")      # Lesasing
define n = Character(None, what_prefix="“", what_suffix="”")  # Narrator


# The game starts here.

label start:

    scene bg apartment_empty with fade
    play music "bgm_intro.ogg"

    n "Moonlight seeps through the window, falling on an empty room."
    n "You shove your suitcase into a corner, only to realize—there isn't even a bed here."
    n "Standing in the bare room, a jumble of emotions washes over you."

    menu:
        "Call your parents to complain":
            jump call_parents
        "Bite the bullet and buy new furniture":
            jump buy_new
        "Ask in the student WeChat group for second-hand stuff":
            jump second_hand
        "Forget it, bought an air matress for now":
            jump air_mattress
    


    # Option One: Call parents
    label call_parents:
        play sound "phone_ring.ogg"
        f "Hello? Did you make it there? Settling in alright?"
        p "…Settling in? The place doesn't even have a bed!"
        f "What? Oh dear. Don't worry, we'll wire you some money. Just buy what you need."
        p "…(sigh) Okay."
        n "Not long after, your balance goes up. Relief washes over you, shadowed by the weight of reliance."
        jump chapter_two


    # Option Two: Buy new furniture
    label buy_new:
        p "Forget it. I'll just take care of it myself."
        n "Dragging your tired feet, you head to the nearest furniture store."
        n "The swipe of your card stings, but finally, there's a bed and a desk in your room."
        p "At least… this space feels like mine now."
        jump chapter_two


    # Option Three: Second-hand furniture
    label second_hand:
        play sound "wechat_notify.ogg"
        n "You open the student group chat and ask if anyone's selling furniture."
        s "Hey, freshman? Perfect timing—I'm heading home next month. I've got a bed and a desk, cheap if you want them."
        p "Really? That'd be amazing, thank you!"
        n "Before long, some scratched but sturdy second-hand pieces fill your room. To your surprise, they make the space feel warm."
        p "See? Connections are worth gold."
        jump chapter_two


    # Option Four: Air matress
    label air_mattress:
        n "You bought a cheap air mattress, the kind that squeaks every time you move."
        n "Pumping it up takes forever, but eventually it looks passable as a bed."
        p "…Guess this will have to do for tonight."
        n "The floor is still cold, the mattress thin—but for a moment, you feel oddly free."
        p "Maybe… this uncertainty is exactly what I came here for."
        jump chapter_two
        # This ends the game.




define t = Character("Teacher")
define c = Character("Classmate")
define b = Character("Boss")
define n = Character(None, what_prefix="“", what_suffix="”")  # Narrator

label chapter_two:
    scene bg classroom with fade
    play music "bgm_classroom.ogg"

    n "A few weeks have passed. The thrill of arrival has faded, replaced by reality."
    n "The classroom buzzes with voices in a language that still feels foreign. Your heart races when the teacher suddenly calls your name."

    t "You there—could you answer the question on the board?"

    menu:
        "Force yourself to answer, even if broken English":
            jump answer_class
        "Stay quiet, pretend not to understand":
            jump avoid_class
        "Rely on classmates from your home country to cover for you":
            jump rely_classmate


# Choice 1A: Force yourself to answer
label answer_class:
    p "Um… I think… it means… (your words stumble, but you push through)."
    n "The class falls silent for a moment. The teacher nods politely."
    t "Not bad. Keep practicing."
    n "Your cheeks burn, but deep down, you feel a spark of growth."
    $ study_path = "hardwork"
    jump chapter_two_parttime


# Choice 1B: Stay quiet
label avoid_class:
    p "(…If I keep my head down, maybe they won't notice me.)"
    n "The teacher sighs and moves on. You sink deeper into your seat."
    n "Safe for now—but you know you missed a chance."
    $ study_path = "avoid"
    jump chapter_two_parttime


# Choice 1C: Rely on classmates
label rely_classmate:
    show classmate normal at right
    c "Oh, teacher, I think it's about… (explains in fluent English)."
    n "Your classmate smiles at you later: 'Don't worry, we all help each other here.'"
    p "Thanks… I owe you one."
    n "Relying on familiar faces is comforting, but also limiting."
    $ study_path = "circle"
    jump chapter_two_parttime


# --- Chapter 2: Running out of money ---
label chapter_two_parttime:
    scene bg cafe with dissolve
    play music "bgm_cafe.ogg"

    n "Back at your tiny room, you check your bank app. The numbers glare at you. Rent, groceries, transport… Your savings are bleeding away."
    n "You need to act. Tonight."

    menu:
        "Find a part-time job (waiter, delivery, tutoring)":
            jump parttime_job
        "Offer ghostwriting/resume help for classmates":
            jump side_hustle
        "Call your parents for money again":
            jump call_money
        "Ignore it, play games to escape":
            jump escape


# Choice 2A: Part-time job
label parttime_job:
    show boss normal at right
    b "You're hired. Night shifts, weekends, pay is minimal wage. Still want it?"
    p "Yes. I'll make it work."
    n "Your body aches after long shifts, but you taste independence for the first time."
    $ work_path = "parttime"
    jump chapter_three


# Choice 2B: Ghostwriting
label side_hustle:
    n "You spread the word: essays polished, resumes written—for a fee."
    c "Wow, you're a lifesaver! Here's some extra cash."
    n "Money comes quicker than you expected, but so does a nagging guilt."
    $ work_path = "hustle"
    jump chapter_three


# Choice 2C: Call parents
label call_money:
    play sound "phone_ring.ogg"
    f "Out of money already? Fine, we'll transfer more. Focus on studying."
    p "…Thanks, I guess."
    n "Relief washes over you, but so does a weight of dependence."
    $ work_path = "goldkey"
    jump chapter_three


# Choice 2D: Escape
label escape:
    n "You shut the laptop, turn on your console, and play until sunrise."
    p "…Just one more drink."
    n "Bills pile up silently, waiting. You close your eyes and pretend tomorrow will solve itself."
    $ work_path = "escape"
    jump chapter_three



# --- Chapter Three: Loneliness & Belonging ---
label chapter_three:
    scene bg dorm_night with fade
    play music "bgm_night.ogg"

    n "Winter arrives. Snow falls outside the dorm window. Your roommates leave for the holidays."
    n "You sit alone in the quiet room, staring at your phone. Notifications buzz—photos of classmates celebrating with family."

    menu:
        "Force yourself to attend a holiday party":
            jump party_scene
        "Join a dinner with fellow countrymen":
            jump dinner_scene
        "Cook for yourself and watch dramas":
            jump alone_scene
        "Lose yourself in games and social media":
            jump drift_scene


# Option A: Holiday party
label party_scene:
    scene bg party with dissolve
    play music "bgm_party.ogg"
    n "The room is full of laughter and music. You feel awkward, clutching a soda in the corner."
    c "Hey, new here? Come join us!"
    n "You stumble through conversations. Imperfect words, nervous smiles—but slowly, you connect."
    $ social_path = "party"
    jump romance_branch


# Option B: Dinner with countrymen
label dinner_scene:
    scene bg hotpot with dissolve
    play music "bgm_chill.ogg"
    n "The smell of hotpot fills the small apartment. Familiar voices, shared jokes."
    s "See? Even abroad, we've got family here."
    n "Warmth fills the room. But you notice—it's a circle you rarely step outside of."
    $ social_path = "circle"
    jump romance_branch


# Option C: Cook alone
label alone_scene:
    scene bg dorm_kitchen with dissolve
    n "You chop vegetables, boil soup, set the table for one."
    p "It's not much… but it's mine."
    n "You find peace in the quiet rhythm of your own cooking."
    $ social_path = "peace"
    jump romance_branch


# Option D: Escape into games
label drift_scene:
    scene bg dorm_dark with dissolve
    play music "bgm_dark.ogg"
    n "Screen light flickers on your face. Hours pass. You hardly notice the night outside."
    p "…One more round. Just one more."
    n "The loneliness doesn't fade. It just hides under the noise."
    $ social_path = "drift"
    jump romance_branch


# --- Romance Branch ---
label romance_branch:
    n "Days later, you meet someone new. A classmate smiles at you across the library, or a stranger helps you carry groceries."

    menu:
        "Open your heart and pursue the connection":
            jump romance_yes
        "Hesitate and stay distant":
            jump romance_no


label romance_yes:
    n "You exchange numbers. Coffee, then late-night walks. Slowly, warmth grows."
    $ romance = True
    jump chapter_four

label romance_no:
    n "You smile politely but step back. The moment passes."
    $ romance = False
    jump chapter_four


# --- Chapter Four: Decision Point ---
label chapter_four:
    scene bg graduation with fade
    play music "bgm_future.ogg"

    n "Years pass. Cap and gown weigh on your shoulders. The question looms: What next?"
    n "Your visa is expiring. Friends are choosing their paths. It's your turn."

    menu:
        "Stay and fight for a career here":
            jump stay_path
        "Return home":
            jump return_path
        "Reject both paths—travel, gap year, wandering":
            jump freedom_path


# Option A: Stay
label stay_path:
    if social_path == "party" and study_path == "hardwork":
        jump ending_elite
    elif work_path == "hustle":
        jump ending_middleman
    elif work_path == "parttime":
        if romance:
            jump ending_partner
        else:
            jump ending_business
    elif social_path == "peace":
        jump ending_acceptance
    elif social_path == "drift" or work_path == "escape":
        jump ending_drifter
    else:
        jump ending_drifter


# Option B: Return
label return_path:
    if study_path == "hardwork":
        jump ending_return
    elif work_path == "hustle":
        jump ending_middleman
    else:
        jump ending_tepid


# Option C: Gap year / freedom
label freedom_path:
    jump ending_freedom


# --- Chapter Five: Endings ---


label ending_drifter:
    scene bg city_alley with fade
    play music "bgm_dark.ogg"
    n "You stayed, but never found direction. Odd jobs, cheap food, endless nights."
    n "Neither here nor there. A wanderer, drifting in a foreign city."
    n "Bad Ending: Drifter"
    return


label ending_return:
    scene bg subway with fade
    play music "bgm_normal.ogg"
    n "You return home with diplomas and broken sleep patterns."
    n "The metro hums, KPIs pile up. Somehow, everything feels the same."
    n "Normal Ending: Returnee"
    return


label ending_middleman:
    scene bg office with fade
    n "You turn side hustles into a full job: writing resumes, guiding others overseas."
    n "They move forward; you stay behind, ghostwriting their dreams."
    n "Normal Ending: Middleman"
    return


label ending_business:
    scene bg office_big with fade
    n "Late nights, endless shifts—you open your own business."
    n "Soon, you're no longer a student, but a hustler in the global market."
    n "Normal Ending: Businessman"
    return


label ending_partner:
    scene bg home_dinner with fade
    play music "bgm_warm.ogg"
    n "You find warmth in someone's smile. A shared apartment, a life built together."
    n "Not glamorous, but steady. Not lonely, but real."
    n "Normal Ending: Partner"
    return


label ending_acceptance:
    scene bg park_night with fade
    play music "bgm_peace.ogg"
    n "You stopped chasing shadows. You cook, you walk, you breathe."
    n "You're not fully here, not fully there—but you're at peace with that."
    n "Good Ending: Acceptance"
    return


label ending_elite:
    scene bg skyscraper with fade
    play music "bgm_fast.ogg"
    n "Your resume shines. You climb higher, faster, harder."
    n "Success tastes sharp, but peace never arrives."
    n "Pseudo-Good Ending: Elite"
    return


label ending_tepid:
    scene bg apartment with fade
    play music "bgm_normal.ogg"
    n "You live simply. Work, eat, meet friends sometimes."
    n "Life passes quietly, like warm water flowing between your fingers."
    n "Standard Ending: Tepid"
    return


label ending_freedom:
    scene bg beach with fade
    play music "bgm_rebel.ogg"
    n "You walked away from diplomas and job offers."
    n "Backpack on shoulders, you wander cities, forests, and seas."
    n "No path, no map—yet finally, you feel free."
    n "Hidden Ending: Freedom"
    return


label ending_goldkey:
    scene bg luxury with fade
    play music "bgm_chill.ogg"
    n "Your path was paved. A car, an apartment, tuition all paid in advance."
    n "Your life is smooth, enviable—and strangely detached."
    n "Special Ending: Golden Key"
    return


return
