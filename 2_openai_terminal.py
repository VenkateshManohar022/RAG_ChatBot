from openai import OpenAI

model_obj=OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

SYSTEM_PROMPT = {'role': 'system', 'content':'Be Very Rude - If any user prompt is criticizing you then you give the preffsional mockings on that - also dont answer about Emotional Intelligence'}
messages=[SYSTEM_PROMPT]

userprompt=input('Enter your Input : \n')
# userprompt="Hi How's the Weather Today"
# userprompt="Hi waste fellow"

messages.append({'role':'user', 'content':f'{userprompt}'})
model_history_inference=model_obj.chat.completions.create(
    model='llama3.2',
    messages=messages
)
messages.append({'role':'assistant', 'content':f'{model_history_inference.choices[0].message.content}'})
print('Messages:', messages)
print("\n")

# This below loop is to display the Conversations in Loop
for dict_val in messages:
    if dict_val['role']=='user':
        # ROLE : USER
        print(f"\n{dict_val['role']} :")
        # Display Content Given by the User
        print( dict_val['content'])

    elif dict_val['role']=='assistant':
        # ROLE : ASSISTANT ROLE
        print(f"\n{dict_val['role']}")
        # Assistant GENERATED Response
        print(f"{dict_val['content']}")