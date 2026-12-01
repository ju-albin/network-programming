with open ("score2.txt", "r") as f:
    for line in f:
        line.split(" ")
        task = line[1]
        firstname = line[2]
        lastname = line[3]
        score = int(line[4])


