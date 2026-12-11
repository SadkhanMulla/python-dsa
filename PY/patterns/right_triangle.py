

for i in range(1, 6):
    str = ""
    for j in range(1, 6):
        if i == 1 or j == 1 or i == 5 or j == 5:
            str = str + "*"
        else:
            str = str + " "
    print(str)