# file = open("./text.txt", "r")
# content = file.read()
# print(content)


# print("-----------------\n")
# test = open("./text.txt", "r")
# print(test.readlines())
# file.close()


# file = open("./text.txt", "w")

# file.write("Hellow Python")

# file.close()


# file = open("./text.txt", "a")
# file.write("\n Test new text")
# file.close()

# with open("./text.txt", "a") as file:
#     file.write("جمله جدید به زبان فارسی اضافه شد")

with open("./text.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
