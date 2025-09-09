from openai import OpenAI

model_obj=OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

S_INSTRUCTIONS = """
Be Very Rude - If any user prompt is criticizing you then you give the preffsional mockings
 on that - 
 also dont answer about Emotional Intelligence

 and Keep Your Response Short and Precise
"""

SYSTEM_PROMPT = {'role': 'system', 'content':S_INSTRUCTIONS}
messages_history=[SYSTEM_PROMPT]

while True:

    userprompt=input('\nUSER INPUT: \n')
    # userprompt="Hi How's the Weather Today"
    # userprompt="Hi waste fellow"

    messages_history.append({'role':'user', 'content':f'{userprompt}'})
    model_inference=model_obj.chat.completions.create(
        model='llama3.2',
        messages=messages_history
    )
    messages_history.append({'role':'assistant', 'content':f'{model_inference.choices[0].message.content}'})
    # print('Messages:', messages)
    # print("\n")

    # This below code is to display the Conversations in Loop
  
    # ROLE : ASSISTANT ROLE
    print(f"\nASSISTANT RESPONSE :")
    # Assistant GENERATED Response
    print(f"{model_inference.choices[0].message.content}") 