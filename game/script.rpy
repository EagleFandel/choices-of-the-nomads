# 定义角色
define chief = Character("首领", image="leader.png",color="#c8ffc8")
define advisor = Character("智者",image="advisor.png" ,color="#ffc8c8")

# 初始化全局变量
default food = 80  # 粮食，初始值设为 80
default military_strength = 50  # 军事力量，初始值设为 50
default diplomacy_points = 20  # 外交点数，初始值设为 20
default side1_quest_done = False
default side2_quest_done = False

# 在脚本顶部定义背景图像
image bg_landscape = "images/bg_landscape.webp"

label start:
    play music "audio/menu_music.mp3" loop  # 背景音乐文件路径，并循环播放
    
    "你的游戏故事开始了..."
    show screen stats_overlay  # 显示左上角数值
    show screen victory_conditions_overlay  # 显示右上角的获胜条件
    scene bg_landscape with fade
    show bg_landscape at Transform(xalign=0.5, yalign=0.5, size=(config.screen_width, config.screen_height))
    "公元前7世纪，中原大地诸侯纷争，战火不断。"
    "你是戎狄部落的首领，肩负着保卫部落与带领族人繁荣发展的重任。"
    "现在，部落正面临一场危机，你需要做出关键的选择。"

    show leader at left  # 显示首领的立绘
    show advisor at right  # 显示智者的立绘

    advisor "我们的粮食日渐减少，军队力量也在削弱。我们必须做出决定，选择未来的道路。"

    menu:
        "向邻国寻求帮助，依靠外交手段避免战争":
            jump diplomacy

        "通过军事力量扩张，征服敌人，夺取资源":
            jump military

        "集中精力发展内部农业，改善粮食短缺":
            jump focus_internal

label next_stage:
    show advisor at right  # 显示智者的立绘
    advisor "接下来我们该如何发展呢？"
    hide advisor  # 隐藏智者的立绘
    menu:
        "继续通过外交手段扩展势力":
            jump diplomacy

        "发动战争扩展领土":
            jump military
        
        "集中精力发展内部农业":
            jump focus_internal

        # 条件显示支线任务
        "智者的建议" if not side1_quest_done:
            jump side_quest_wise_man

        "探索古老的宝藏" if not side2_quest_done:
            jump side_quest_lost_treasure