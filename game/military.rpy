label military:
    "你决定通过战争扩张领土，争取更多的资源。"

    menu:
        "发动全面战争，冒险取胜":
            $ military_strength += 35
            $ food -= 25
            $ diplomacy_points -= 10
            "全面战争胜利，但损失了大量的粮食，且外交关系变得紧张。"
            jump check_game_end

        "发动小规模突袭，保存实力":
            $ military_strength += 15
            $ food -= 10
            "突袭成功，虽然损失较小，但战果也有限。"
            jump check_game_end