label diplomacy:
    "你决定派遣使者与邻国谈判，试图通过和平手段解决当前的危机。"

    menu:
        "接受邻国的苛刻条件，换取和平":
            $ diplomacy_points += 20
            $ food -= 10
            "你们达成了停战协议，边境局势暂时稳定下来。"
            "{color=#9fe6ff}资源变化：外交 +20，粮食 -10。{/color}"
            jump resolve_turn

        "拒绝邻国条件，坚决独立":
            $ diplomacy_points -= 10
            $ military_strength -= 10
            "你拒绝妥协，部落保持独立，但周边压力明显加剧。"
            "{color=#9fe6ff}资源变化：外交 -10，军事 -10。{/color}"
            jump resolve_turn

