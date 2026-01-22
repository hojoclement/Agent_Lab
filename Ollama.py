from openai import OpenAI
#Ollama runs a local web service that gives an OpenAI compatible endpoint
# install it here by visiting https://ollama.com 
#After it's installed, you should be able to visit here: http://localhost:11434
##Terminal (control+\`) and run `ollama serve`
##ollama pull <model_name>` downloads a model locally  
##ollama ls` lists all the models you've downloaded 
##`ollama rm <model_name>` deletes the specified model from your downloads
#ollama pull llama3.2 run this command in terminal to download the model
#pip install openai
#openai = OpenAI()
ollama = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
model_name = "llama3.2"

request = "Please come up with a challenging, nuanced question that I can ask a number of LLMs to evaluate their intelligence. "
request += "Answer only with the question, no explanation."
messages = [{"role": "user", "content": request}]

response = ollama.chat.completions.create(model=model_name, messages=messages)
answer = response.choices[0].message.content

print("Ollama Response:", answer)