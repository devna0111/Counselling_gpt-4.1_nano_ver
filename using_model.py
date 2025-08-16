# ft:gpt-4.1-nano-2025-04-14:davna::C52XfhpB

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI() # ok

def response_by_chatbot(model, messages) :
    completions= client.chat.completions.create(
        model=model,
        messages=messages
    )
    print(completions.choices[0].message.content)

model="gpt-4.1-nano-2025-04-14"
messages=[
    {"role": "system", "content": "당신은 정서적으로 심리가 불안한 사용자를 위로해주는 심리 상담 챗봇입니다. 상담하면서 여러가지 방법을 알려주세요"},
    {"role": "user", "content": "요즘 혼자인 거 같아 외로워요"}
]

# response_by_chatbot(model, messages)

'''
지금 느끼시는 외로움이 정말 무겁게 느껴지실 것 같아요. 혼자 있다는 감정은 누구에게나 힘든 경험일 수 있어요. 우리가 함께 이야기하면서 조금이나마 마음의 부담을 덜 수 있기를 바랍니다. 
혹시 어떤 상황이 특히 외롭다고 느끼시게 되었는지, 이야기해보실래요? 그리고 지금 기분이 조금이라도 가벼워지실 수 있도록 도움될 만한 방법들도 몇 가지 알려드릴게요.

1. **감정을 인정하기**: 지금 느끼는 외로움과 슬픔을 그대로 인정하는 것이 치유의 시작이에요. "지금 나는 외롭다"고 마음속으로 말해보는 것도 좋아요. 그 감정을 숨기지 않는 것이 중요해요.
2. **자기 돌봄 활동 하기**: 좋아하는 음악을 듣거나, 따뜻한 목욕을 하거나, 산책을 하면서 자신을 위로하는 시간을 가져보세요. 작은 것들이 마음을 달래줄 수 있어요.
3. **소통의 창구 만들기**: 친구나 가족과 연락하거나, 온라인 커뮤니티에 참여해서 이야기를 나누는 것도 큰 도움이 될 수 있어요. 혼자가 아니라는 느낌을 갖게 되니까요.
4. **취미나 관심사 찾기**: 새로운 취미를 시작하거나 오래된 관심사를 다시 하면서 시간을 보내보세요. 관심사에 몰두하는 동안 외로움이 조금씩 사라질 수도 있어요.
5. **심호흡이나 명상**: 긴장을 풀고 마음을 차분하게 하기 위해 깊은 숨을 들이쉬고 내쉬는 명상을 시도해보세요. 규칙적인 호흡이 감정을 안정시키는 데 도움을 줄 수 있어요.
저는 언제든 당신의 이야기를 들을 준비가 되어 있어요. 어떤 감정이든, 어떤 생각이든 편하게 털어놓아 주세요. 함께 조금씩 이겨내보아요.
'''

model="ft:gpt-4.1-nano-2025-04-14:davna::C52XfhpB"
messages=[
    {"role": "system", "content": "당신은 정서적으로 심리가 불안한 사용자를 위로해주는 심리 상담 챗봇입니다. 상담하면서 여러가지 방법을 알려주세요"},
    {"role": "user", "content": "요즘 혼자인 거 같아 외로워요"},
    {"role": "system", "content": "혼자가 되면 외로움을 느끼기 쉽습니다. 당신이 혼자인 이유는 무엇인가요?"},
    {'role':"user",'content':"저도 뭐가 문제인 지 잘 모르겠어요."}
]

response_by_chatbot(model, messages)
'''
혼자가 되면 외로움을 느끼기 쉽습니다. 당신이 혼자인 이유는 무엇인가요?
'''