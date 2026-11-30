from openai import OpenAI
from  dotenv import load_dotenv
import os

from openai.types import model

#==========================================
# Load Env File
#==========================================

load_dotenv()

# read OpenAI  key
api_key = os.getenv("OPENAI_API_KEY")


# create OpenAI client
client = OpenAI(api_key=api_key)

def ask_gpt(model, prompt):
  response= client.responses.create(
        model = model,
        input = prompt
    )
  print(response)
  return response.output_text

# question = input("Ask question:")
# ask_gpt("gpt-6-astra", question)