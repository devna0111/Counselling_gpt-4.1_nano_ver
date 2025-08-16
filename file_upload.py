from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

result = client.files.create(
    file=open("message.jsonl", "rb"),
    purpose="fine-tune",
)

print("파일 업로드 완료")
print(result)