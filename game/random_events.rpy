label random_event:
    $ event_outcome = renpy.random.randint(1, 5)

    if event_outcome == 1:
        "一场旱灾袭击了你的部落，导致粮食大幅减产。"
        $ food -= 20
    elif event_outcome == 2:
        "邻国使者突然到访，要求你做出快速决定。"
        menu:
            "接受条件，维持和平":
                $ diplomacy_points += 10
                "你接受了他们的条件，成功维持了和平。"
                jump next_stage

            "拒绝条件，准备战争":
                $ military_strength += 10
                "你拒绝了他们的条件，准备迎接战争。"
                jump next_stage
    elif event_outcome == 3:
        "你的一名部下叛变，导致军队的部分力量受损。"
        $ military_strength -= 15
    elif event_outcome == 4:
        "你的部落迎来了丰收，粮食储备增加了。"
        $ food += 25
    else:
        "邻国政变导致外交努力受阻。"
        $ diplomacy_points -= 15

    jump check_game_end
