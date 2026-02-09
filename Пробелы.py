def space_game(text):
    count_spaces = text.count(' ')

    if count_spaces % 2 == 0:
        print("Вы выиграли")
    else:
        print("Вы проиграли")