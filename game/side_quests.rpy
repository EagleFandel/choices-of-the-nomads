label side_quest_wise_man:
    show advisor at right  # 显示智者的立绘
    advisor "在扩张领土的过程中，你遇到了一位智者，他声称可以为你提供一些建议。"
    
    menu:
        "接受智者的建议，提升部落治理":
            $ food += 20
            "智者的建议帮助你提升了部落的农业生产，粮食储备得到了提高。"

        "拒绝智者的建议，依靠自己的判断":
            $ diplomacy_points -= 10
            "你决定依靠自己的判断，继续治理部落。"
    $ side1_quest_done = True  # 标记支线任务已完成
    jump next_stage

label side_quest_lost_treasure:
    show advisor at right  # 显示智者的立绘
    advisor "你的探险队在山中发现了一处古老的宝藏，你需要决定如何处理这些财富。"
    
    menu:
        "将宝藏用于军事扩张":
            $ military_strength += 30
            "你将宝藏用于扩展军队的武器装备，军事力量得到了增强。"

        "分发财富，安抚民众":
            $ food += 20
            "你将财富分发给民众，提升了部落的粮食储备与士气。"
    $ side2_quest_done = True  # 标记支线任务已完成
    jump next_stage