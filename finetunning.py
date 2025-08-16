# 'file-W4WD6F5v814wBf5Qq4CZAw'

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

fine_tuned = client.fine_tuning.jobs.create(
    training_file="file-W4WD6F5v814wBf5Qq4CZAw",
    model="gpt-4.1-nano-2025-04-14", # 이름을 명시해야 할 수도 있다.. 4.1 nano는 상담이랄 게 가능한 모델이 아님
    # n_epochs=3,
    # batch_size=2,
    # learning_rate_multiplier=0.1,
)

# models = client.models.list()
# for m in models.data:
#     print(m.id)

print("파인튜닝")
print(fine_tuned)