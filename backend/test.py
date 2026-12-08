from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

r = client.models.generate_content(
    model="gemini-4-hydrogen", contents="Diga olá em uma frase."
)

print(r.text)
