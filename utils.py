from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

def predict(user_input, history) :
    history.append({"role":"user","content":user_input})
    
    gpt_response = client.chat.completions.create(
        model="ft:gpt-4.1-nano-2025-04-14:davna::C52XfhpB",
        messages=history
    )
    
    response = gpt_response.choices[0].message.content
    history.append({"role":"assistant","content":response})
    messages = [(history[i]["content"],history[i+1]["content"]) for i in range(1, len(history), 2)]
    return messages, history