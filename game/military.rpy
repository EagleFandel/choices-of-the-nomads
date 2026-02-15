label military:
    "你决定通过战争扩张领土，争取更多的资源。"

    menu:
        "发动全面战争，冒险取胜":
            $ military_strength += 30
            $ food -= 20
            $ diplomacy_points -= 5
            "全面战争获胜，部落威望大增，但后勤压力随之上升。"
            "{color=#9fe6ff}资源变化：军事 +30，粮食 -20，外交 -5。{/color}"
            jump resolve_turn

        "发动小规模突袭，保存实力":
            $ military_strength += 15
            $ food -= 8
            $ diplomacy_points -= 2
            "突袭行动顺利，风险可控，但战略收益相对有限。"
            "{color=#9fe6ff}资源变化：军事 +15，粮食 -8，外交 -2。{/color}"
            jump resolve_turn
