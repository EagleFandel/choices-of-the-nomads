label random_event:
    $ event_outcome = renpy.random.randint(1, 5)

    if event_outcome == 1:
        "一场旱灾袭击了你的部落，导致粮食大幅减产。"
        $ food -= 12
        "{color=#ffd8a8}随机事件：粮食 -12。{/color}"
    elif event_outcome == 2:
        "邻国使者突然到访，要求你做出快速决定。"
        menu:
            "接受条件，维持和平":
                $ diplomacy_points += 8
                $ food -= 5
                "你选择了妥协，边境摩擦暂时平息。"
                "{color=#ffd8a8}随机事件：外交 +8，粮食 -5。{/color}"

            "拒绝条件，准备战争":
                $ military_strength += 8
                $ diplomacy_points -= 6
                "你决定强硬回应，军队士气上升，但外交关系受损。"
                "{color=#ffd8a8}随机事件：军事 +8，外交 -6。{/color}"
    elif event_outcome == 3:
        "你的一名部下叛变，导致军队的部分力量受损。"
        $ military_strength -= 10
        "{color=#ffd8a8}随机事件：军事 -10。{/color}"
    elif event_outcome == 4:
        "你的部落迎来了丰收，粮食储备增加了。"
        $ food += 12
        "{color=#ffd8a8}随机事件：粮食 +12。{/color}"
    else:
        "邻国新君上任，主动与部落恢复往来。"
        $ diplomacy_points += 10
        "{color=#ffd8a8}随机事件：外交 +10。{/color}"

    return
