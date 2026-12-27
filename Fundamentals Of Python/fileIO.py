def readfile():
    f = open(
        "C:/Users/anike/OneDrive/Documents/Coding/AIML/Fundamentals Of Python/test.txt",
        "r"
    )
    data = True
    while data:
        data = f.readline()

        if data:
            print(data, end="")

    f.close()


def writefile():
    f = open(
        "C:/Users/anike/OneDrive/Documents/Coding/AIML/Fundamentals Of Python/test.txt",
        "w"
    )

    f.write("Hi i am Aniket Pal.\nI am learning python")
    f.close


readfile()
writefile()
readfile()

