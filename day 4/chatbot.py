from openai import OpenAI
import dotenv
import os
import tiktoken


dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

        self.messages = [
            {"role": "system", "content": "you are a helpful assistant. Your name is Hossiiw_bot.in first response, introduce yourself give short and concise answers ."}
        ]

        self.total_tokens = 0
        self.input_token = 0
        self.output_token = 0
        self.iteration = 0

    def bot(self, message):
        self.messages.append({
            "role": "user", "content": message
        })

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            temperature=0.7,
            max_completion_tokens=500,

        )

        response_text = response.choices[0].message.content

        self.messages.append({
            "role": "assistant", "content": response_text
        })

        self.input_token += response.usage.prompt_tokens
        self.output_token += response.usage.completion_tokens
        self.total_tokens += response.usage.total_tokens
        print(response_text)

    def chat(self):
        encoding = tiktoken.get_encoding("cl100k_base")
        self.iteration += 1
        while True:
            user_input = input("Ask your question : ").strip().lower()

            if user_input == "q":
                print("End")
                break

            token_count = len(encoding.encode(user_input))
            if token_count > 100:
                print("Please inser short prompt")
                continue

            self.bot(user_input)

        print(f"input token : {self.input_token}")
        print(f"output token : {self.output_token}")
        print(f"Interation : {self.iteration}")


def main():
    bot = ChatBot()
    bot.chat()


if __name__ == "__main__":
    main()
