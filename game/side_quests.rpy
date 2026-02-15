label side_quest_wise_man:
    show advisor at right  # 显示智者的立绘
    advisor "在扩张领土的过程中，你遇到了一位智者，他声称可以为你提供一些建议。"
    
    menu:
        "接受智者的建议，提升部落治理":
            $ food += 15
            $ diplomacy_points += 5
            "智者提出了新的分配方案，粮食增长，民心也更加稳定。"
            "{color=#9fe6ff}资源变化：粮食 +15，外交 +5。{/color}"

        "拒绝智者的建议，依靠自己的判断":
            $ military_strength += 5
            $ diplomacy_points -= 5
            "你坚持强硬路线，军心提升，但与周边关系变得更紧张。"
            "{color=#9fe6ff}资源变化：军事 +5，外交 -5。{/color}"
    $ side1_quest_done = True  # 标记支线任务已完成
    jump resolve_turn

label side_quest_lost_treasure:
    show advisor at right  # 显示智者的立绘
    advisor "你的探险队在山中发现了一处古老的宝藏，你需要决定如何处理这些财富。"
    
    menu:
        "将宝藏用于军事扩张":
            $ military_strength += 25
            $ food -= 5
            "你将宝藏投入军备扩张，战力大增，但维护成本也提高了。"
            "{color=#9fe6ff}资源变化：军事 +25，粮食 -5。{/color}"

        "分发财富，安抚民众":
            $ food += 15
            $ diplomacy_points += 10
            "你把财富用于民生与赈济，部落稳定，外交口碑同步提升。"
            "{color=#9fe6ff}资源变化：粮食 +15，外交 +10。{/color}"
    $ side2_quest_done = True  # 标记支线任务已完成
    jump resolve_turn
