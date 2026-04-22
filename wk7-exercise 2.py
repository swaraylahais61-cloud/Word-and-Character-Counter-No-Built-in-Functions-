# This program prints a 4 by 5 grid of X's, with an O in the middle of each row.

for i in range(4):       
    for j in range(5):    
        if i == 0 or i == 3:      
            if j == 2:
                print("O", end=" ")
            else:
                print("X", end=" ")
        else:  # middle rows
            if j == 0 or j == 4:
                print("X", end=" ")
            else:
                print("O", end=" ")
    print()