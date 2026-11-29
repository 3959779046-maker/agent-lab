import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
)
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
]
while True:
    text = input("你：")
    if text in ("退出", "quit", "exit"):
        break

    messages.append({"role": "user", "content": text})

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
        )
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        print("模型：", reply)
    except Exception as exc:
        print("调用失败：", exc)
