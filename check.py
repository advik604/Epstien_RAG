# check.py
from groq import Groq
from app.config import GROQ_API_KEY

def main():
    client = Groq(api_key=GROQ_API_KEY)
    models = client.models.list()  # get all models accessible by your API key
    print("Available models for your API key:\n")
    for m in models:
        print(m)

if __name__ == "__main__":
    main()
