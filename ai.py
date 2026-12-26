# asks the AI about errors that aren't on our list
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL = "openai/gpt-oss-120b"


def ask(prompt):
    client = Groq()
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return reply.choices[0].message.content


if __name__ == "__main__":
    print(ask("In one sentence, what is Juju by Canonical?"))