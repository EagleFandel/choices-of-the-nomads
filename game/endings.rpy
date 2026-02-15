label check_game_end:
    # 统一使用常量阈值，便于后续调优。
    if military_strength >= WIN_MILITARY and diplomacy_points >= WIN_DIPLOMACY and food > WIN_FOOD_MIN:
        jump game_win
    elif food <= 0:
        jump game_over_famine
    elif military_strength <= 0:
        jump game_over_defeat
    else:
        jump next_stage

label game_win:
    $ victory = True
    hide screen stats_overlay
    hide screen victory_conditions_overlay
    "你通过强大的军事力量和稳固的外交关系，成功带领部落取得了胜利。"
    show screen game_over_screen
    $ renpy.pause()

label game_over_famine:
    $ victory = False
    hide screen stats_overlay
    hide screen victory_conditions_overlay
    "由于粮食枯竭，部落的人民陷入了饥荒，最终灭亡。"
    show screen game_over_screen
    $ renpy.pause()

label game_over_defeat:
    $ victory = False
    hide screen stats_overlay
    hide screen victory_conditions_overlay
    "由于军事力量薄弱，你的部落在敌人的进攻中溃败。"
    show screen game_over_screen
    $ renpy.pause()
