from groq import Groq 
from dotenv import load_dotenv
from pypdf import PdfReader
import os   
import gradio as gr
load_dotenv()
groqai_api_key = os.getenv('GROQAI_API_KEY')    
# Create a client with API key
client = Groq(api_key=groqai_api_key)

linkedin_url = "https://www.linkedin.com/in/hojo-clement-84b28819/"
reader = PdfReader("HojoCV_2024.pdf")
linkedin = ""   
for page in reader.pages:
    text = page.extract_text()
    linkedin += text + "\n" 
print(linkedin)
with open("summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()     

