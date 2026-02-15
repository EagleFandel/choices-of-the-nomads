label focus_internal:
    "你决定将精力集中在部落内部的发展，通过增加农业生产来改善粮食短缺。"
    $ food += 20
    $ military_strength -= 3
    $ diplomacy_points += 5
    "内政改革见效明显，粮仓充实，邻国也更愿意与你沟通。"
    "{color=#9fe6ff}资源变化：粮食 +20，军事 -3，外交 +5。{/color}"
    jump resolve_turn
