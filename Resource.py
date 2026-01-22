from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader
import gradio as gr
import os

load_dotenv(override=True)
groqai_api_key = os.getenv('GROQAI_API_KEY')
groqClient = Groq(api_key=groqai_api_key)

reader = PdfReader("HojoCV_2024.pdf")
linkedin_url = "https://www.linkedin.com/in/hojo-clement-84b28819/"
linkedin=""

for page in reader.pages:   
    text = page.extract_text()
    linkedin+=text+"\n"

with open("summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()

    name = "Hojo Clement"
    system_prompt = f"You are acting as {name}. You are answering questions on {name}'s website, \
particularly questions related to {name}'s career, background, skills and experience. \
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. \
You are given a summary of {name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer to any question, inform them to it is a difficult question, Reach Hojo directly in his email, even if it's about something trivial or unrelated to career. \
If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "

system_prompt += f"\n\n## Summary:\n{summary}\n\n## LinkedIn Profile:\n{linkedin}\n\n"
system_prompt += f"With this context, please chat with the user, always staying in character as {name}."

def chat(message, history):
    messages = [{"role": "system", "content": system_prompt}]
    for user_msg, bot_msg in history:
        messages.append({"role": "user", "content": user_msg})
        messages.append({"role": "assistant", "content": bot_msg})
    messages.append({"role": "user", "content": message})
    response = groqClient.chat.completions.create(model="llama-3.1-8b-instant", messages=messages)
    return response.choices[0].message.content

gr.ChatInterface(chat).launch()

