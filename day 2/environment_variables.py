import os
import dotenv


dotenv.load_dotenv()
# current_path = os.getcwd()
# print("---------------------")
# print(current_path)
# print("---------------------")

# os.chdir('D:/2026/AI Interview Prep')
# print(os.getcwd())
# print("---------------")

# os.mkdir("new_file")
# os.makedirs("data/test/new" , exist_ok=True)

# file = os.listdir(".")
# print(file)

# os.remove("test.txt")
# os.rmdir("test")


# if os.path.exists("data.txt"):
#     print("File exist")
# else:
#     print("file not dound")

# print(os.path.isfile("text.txt"))
# print(os.path.isdir("data"))


# path = os.path.join("data", "users", "user.json")
# print(path)






# set API_KEY=my-secret-key

api_key = os.getenv("API_KEY")
new_api = os.getenv("API_KEY_NEW")
print(api_key)
print(new_api)
