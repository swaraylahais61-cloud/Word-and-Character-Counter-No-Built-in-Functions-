for i in range(4):          # rows
    for j in range(5):      # columns
        if j == 2:
            print("O", end=" ")
        else:
            print("X", end=" ")
    print()