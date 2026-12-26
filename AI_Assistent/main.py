
from openai import (
    OpenAI,
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
    APIStatusError
)

from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

key = os.getenv("OPENAI_API_KEY")

if not key:
    raise ValueError("API key not found. Check your .env file!")

# Create OpenAI client
client = OpenAI(
    api_key=key,
    timeout=30.0,
    max_retries=3
)

messages = []


def completion(message):

    global messages

    # Store user's message
    messages.append({
        "role": "user",
        "content": message
    })

    try:

        # Send request to OpenAI
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="gpt-4o"
        )

        # Get Jarvis response
        reply = chat_completion.choices[0].message.content

        # Store assistant's response
        messages.append({
            "role": "assistant",
            "content": reply or ""
        })

        print(f"Jarvis: {reply}")

    except APITimeoutError:
        messages.pop()
        print("Jarvis: Request timed out. Please try again.")

    except APIConnectionError as error:
        messages.pop()
        print("Jarvis: Connection problem. Check your internet.")
        print("Details:", error)

    except AuthenticationError:
        messages.pop()
        print("Jarvis: Invalid API key. Check your API key.")

    except RateLimitError:
        messages.pop()
        print("Jarvis: API limit reached. Check your API usage.")

    except APIStatusError as error:
        messages.pop()
        print(f"Jarvis: API error. Status code: {error.status_code}")


if __name__ == "__main__":

    print("Jarvis: Hi I am Jarvis, How may I help you\n")

    while True:

        user_question = input("You: ")

        if user_question.lower().strip() in ["exit", "quit"]:
            print("Jarvis: Goodbye!")
            break

        if not user_question.strip():
            continue

        completion(user_question)
