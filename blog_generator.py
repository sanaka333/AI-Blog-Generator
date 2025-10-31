from openai import OpenAI
from dotenv import dotenv_values

config = dotenv_values(".env")

client = OpenAI(api_key=config["API_KEY"])

def generate_blog(paragraph_topic):
    response = client.chat.completions.create(
        model = 'gpt-4.1-mini',
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": f"Write a paragraph about: {paragraph_topic}"}
        ],
        max_completion_tokens = 400,
        temperature = 0.5
    )
    
    retrieve_blog = response.choices[0].message.content

    return retrieve_blog

keep_writing = True

while keep_writing:
    answer = input("Write a paragraph? Y for yes, anything else for no. ")
    if(answer == 'Y'):
        paragraph_topic = input("What should this paragraph talk about? ")
        print(generate_blog(paragraph_topic))
    else:
        keep_writing = False


