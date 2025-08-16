import gradio as gr
from utils import predict

with gr.Blocks() as demo:
    ChatBot = gr.Chatbot(label="ChatBot")
    
    state = gr.State([
        {
        "role":"system",
        "content":"당신은 정서적으로 심리가 불안한 사용자를 위로해주는 심리 상담 챗봇입니다. 상담하면서 여러가지 방법을 알려주세요"
        },
    ])
    
    with gr.Row():
        txt = gr.Textbox(show_label=False,
                        placeholder="상담심리챗봇에게 심리상담을 받아보세요.")
    txt.submit(predict, [txt, state], [ChatBot, state])

demo.launch(share=False)