import json
import pandas as pd
import urllib.request
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

raw_url = "https://raw.githubusercontent.com/MrBananaHuman/CounselGPT/main/total_kor_multiturn_counsel_bot.jsonl"
data_name = "total_kor_multiturn_counsel_bot.jsonl"
dataset = urllib.request.urlretrieve(raw_url, data_name)
# print(dataset)

with open(data_name,'r',encoding='utf-8') as f :
    original_jsonl_data = [json.loads(line.strip()) for line in f]
    
# print("데이터 개수 :",len(original_jsonl_data))

# 과금방지 축소 데이터 적용

original_data =original_jsonl_data[:200]
# print(original_data[0])

speaker_dict = {"내담자":"user", "상담사":"assistant"}
def transform_to_new_format(data,speaker_dict=speaker_dict) :
    transformed_data = []
    for conversation in original_data:
        current_conversation = {"messages":[
            {"role":"system","content":"당신은 정서적으로 심리가 불안한 사용자를 위로해주는 심리 상담 챗봇입니다. 상담하면서 여러 가지 방법을 알려주세요"},
            ]}
        for item in conversation:
            current_conversation["messages"].append({"role":speaker_dict[item["speaker"]],"content":item["utterance"]})
        
        if current_conversation["messages"][-1]["role"] == "user" :
            current_conversation["messages"] = current_conversation["messages"][:-1]
        transformed_data.append(current_conversation)
        
    return transformed_data

result = transform_to_new_format(original_data)
# print("데이터의 개수 :",len(result))
print(result[0])

def save_jsonl(data, filepath) :
    with open(filepath, 'w', encoding='utf-8') as f:
        for item in data:
            json.dump(item, f, ensure_ascii=False)
            f.write('\n')

save_jsonl(result,"message.jsonl")
