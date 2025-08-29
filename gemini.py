import google.generativeai as genai

API_KEY="AIzaSyAtBT7NUdE9BJjYE59qYKM83yNCEQWp3og"
genai.configure(api_key=API_KEY)

model= genai.GenerativeModel("gemini-2.0-flash")
chat=model.start_chat()

print("chat with Gemini! Type 'exit' to quit.")
while True:
    user_input=input("you: ")
    if user_input.lower()=='exit':
        break
    response =chat.send_message(user_input)
    print("gemini:",response.text)