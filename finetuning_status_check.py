# 약 5 ~ 10분 가량 학습에 소요 되므로 주기적으로 체크가 필요
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

finetuning_list = client.fine_tuning.jobs.list(limit=10)

for elem in finetuning_list.data:
    if elem.training_file == "file-W4WD6F5v814wBf5Qq4CZAw":
        print(elem.status)
        print(elem.fine_tuned_model)