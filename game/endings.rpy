label check_game_end:
    # 如果军事力量、外交点数和粮食都达到特定标准，游戏获胜
    if military_strength >= 100 and diplomacy_points >= 50 and food > 20:
        jump game_win
    # 如果粮食耗尽，游戏失败
    elif food <= 0:
        jump game_over_famine
    # 如果军事力量降到 0，游戏失败
    elif military_strength <= 0:
        jump game_over_defeat
    else:
        jump next_stage  # 返回游戏继续

label game_win:
    $ victory = True  # 设置胜利状态
    "你通过强大的军事力量和稳固的外交关系，成功带领部落取得了胜利。"
    show screen game_over_screen  # 显示游戏结束画面
    $ renpy.pause()  # 暂停游戏，等待玩家点击按钮

label game_over_famine:
    $ victory = False  # 设置失败状态
    "由于粮食枯竭，部落的人民陷入了饥荒，最终灭亡。"
    show screen game_over_screen  # 显示游戏结束画面
    $ renpy.pause()  # 暂停游戏，等待玩家点击按钮

label game_over_defeat:
    $ victory = False  # 设置失败状态
    "由于军事力量薄弱，你的部落在敌人的进攻中溃败。"
    show screen game_over_screen  # 显示游戏结束画面
    $ renpy.pause()  # 暂停游戏，等待玩家点击按钮
