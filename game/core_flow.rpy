label resolve_turn:
    $ turn_count += 1

    if renpy.random.random() < RANDOM_EVENT_CHANCE:
        call random_event

    jump check_game_end
