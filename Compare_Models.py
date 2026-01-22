import json
from groq import Groq
from dotenv import load_dotenv
from openai import OpenAI
import os
load_dotenv()
groqai_api_key = os.getenv('GROQAI_API_KEY')
# Create a client with API key
#client = Groq(api_key=groqai_api_key)

groqClient = Groq(api_key=groqai_api_key)
ollamaClient = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
ollamaModel_name = "llama3.2"
groqmodel_name = "llama-3.1-8b-instant"

request = "Please come up with a challenging, nuanced question that I can ask a number of LLMs to evaluate their intelligence. "
request += "Answer only with the question, no explanation."
messages = [{"role": "user", "content": request}]

response = groqClient.chat.completions.create(
    model=groqmodel_name,
    messages=messages,
)
question = response.choices[0].message.content
#print(question)

# Generate content
competitors = []
answers = []     
messages=[{"role": "user", "content": question}]   
response = ollamaClient.chat.completions.create(
    model=ollamaModel_name,
    messages=messages
)
competitors.append(ollamaModel_name)
answers.append(response.choices[0].message.content)

response = groqClient.chat.completions.create(
    model=groqmodel_name,            
    messages=messages
)
competitors.append(groqmodel_name) 
answers.append(response.choices[0].message.content)
together=""
for i in range (len(competitors)):
    together+= str(i+1)+"\n" +answers[i] +"\n\n"

 #   print("Model:",competitors[i])
  #  print("Answer:",answers[i])
   # print("--------------------------------------------------")
    
    judge=f"""You are judging a competition between {len(competitors)} competitors.
Each model has been given this question:

{question}

Your job is to evaluate each response for clarity and strength of argument, and rank them in order of best to worst.
Respond with JSON, and only JSON, with the following format:
{{"results": ["best competitor number", "second best competitor number", "third best competitor number", ...]}}

Here are the responses from each competitor:

{together}

Now respond with the JSON with the ranked order of the competitors, nothing else. Do not include markdown formatting or code blocks."""
messages=[{"role": "user", "content": judge}]
response = groqClient.chat.completions.create( 
    model=groqmodel_name,            
    messages=messages
)
results= response.choices[0].message.content
print("Judge's decision:",results)

results_dict = json.loads(results)
ranks = results_dict["results"]
for index, result in enumerate(ranks):
    competitor = competitors[int(result)-1]
    print(f"Rank {index+1}: {competitor}")