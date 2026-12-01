import os
import json

from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com"
)

try:
    with open("history.json", "r", encoding="utf-8") as f:
        messages = json.load(f)
except FileNotFoundError:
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
            stream=True,
            stream_options={"include_usage": True},
        )

        reply = ""
        usage = None
        print("模型：", end="", flush=True)

        for chunk in response:
            if chunk.choices:
                content = chunk.choices[0].delta.content
                if content:
                    print(content, end="", flush=True)
                    reply += content

            if chunk.usage:
                usage = chunk.usage

        print()

        if usage:
            print(
                f"本次 tokens：输入 {usage.prompt_tokens}，"
                f"输出 {usage.completion_tokens}，"
                f"总计 {usage.total_tokens}"
            )

        messages.append({"role": "assistant", "content": reply})

        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(messages, f, ensure_ascii=False, indent=2)
    except Exception as exc:
        print("调用失败：", exc)
