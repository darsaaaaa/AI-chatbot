from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-3.5-turbo")

ისტორია = []

while True:
    შეყვანა = input("შენ: ")

    if შეყვანა == "გამოსვლა":
        with open ("ისტორია.txt", "w") as f:
            for შეტყობინება in ისტორია:
                f.write(f"{შეტყობინება['role']}: {შეტყობინება['content']}\n")
        print("საუბარი შენახულია")
        break



    ისტორია.append({"role": "user", "content" : შეყვანა})
    response = llm.invoke(ისტორია)
    ისტორია.append({"role": "assistant", "content": response.content})

    print(f"AI: {response.content}")

