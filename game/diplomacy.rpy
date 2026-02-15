label diplomacy:
    "你决定派遣使者与邻国谈判，试图通过和平手段解决当前的危机。"

    menu:
        "接受邻国的苛刻条件，换取和平":
            $ diplomacy_points += 15  # 外交点数适度增加
            $ food -= 15  # 粮食损失略微增加
            $ diplomacy_outcome = renpy.random.randint(1, 2)

            if diplomacy_outcome == 1:
                "你们达成了协议，邻国暂时撤兵。"
                $ diplomacy_points += 5  # 额外的外交成功点数奖励
            else:
                "邻国表面上同意了条件，但他们背后另有打算，关系并不稳固。"
                $ diplomacy_points -= 5  # 外交关系稍有损失，体现协议的不稳定性

            jump check_game_end

        "拒绝邻国条件，坚决独立":
            $ diplomacy_points -= 5  # 外交关系稍微受损
            $ diplomacy_outcome = renpy.random.randint(1, 2)

            if diplomacy_outcome == 1:
                "你拒绝了他们的条件，邻国准备发动战争。"
                $ military_strength -= 20  # 拒绝条件后，可能遭遇军事打击，削弱军事力量
            else:
                "你拒绝了他们的条件，邻国没有进一步行动。"
                $ diplomacy_points += 5  # 尽管拒绝，外交关系仍保持一定独立性

            jump check_game_end

