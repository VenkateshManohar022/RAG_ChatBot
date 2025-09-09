from openai import OpenAI
import gradio as gr


model_obj = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

def func(message, history):
    print("History : ",history)
    model_inference=model_obj.chat.completions.create(
        model='llama3.2',
        messages=history + [{'role': 'user', 'content': message}]
    )
    return model_inference.choices[0].message.content


gr.ChatInterface(
    fn=func,
    type='messages'
).launch()