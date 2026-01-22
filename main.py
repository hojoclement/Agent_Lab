from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
groqai_api_key = os.getenv('GROQAI_API_KEY')

# Create a client with API key
client = Groq(api_key=groqai_api_key)
#client = Groq(api_key=groqai_api_key,base_url="https://api.groq.com/openai/v1")
# Generate content
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    # model="llama-3.3-70b-versatile",
   # model="gpt-4o-mini",
   #model = "openai/gpt-oss-120b"
    #messages=[{"role": "user", "content": "Please share a mojor huddile to learn ai"}]
    #messages=[{"role": "user", "content": "what is 2+2"}]
    messages=[{"role": "user", "content": "Please share a mojor huddile to learn ai"}]
)

# Print the response

print(response.choices[0].message.content)
question = response.choices[0].message.content
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
   # model="gpt-4o-mini",
    #messages=[{"role": "user", "content": "Please share a mojor huddile to learn ai"}]
    #messages=[{"role": "user", "content": "what is 2+2"}]
    messages=[{"role": "user", "content": question}]
)
print ("************question answer******************")
print( response.choices[0].message.content)