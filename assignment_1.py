import os

from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in the .env file.")

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    google_api_key=API_KEY
)

first_question = "pick 1 business area, worth exploring for an agentic AI solution. limit the response to 1-2 sentences. provide a brief context of the business area and why it is worth exploring for an agentic AI solution."

message = [
    {"role": "system", "content": "You are a helpful assistant that expertises in agentic development."},
    {"role": "user", "content": first_question}
]

response_1 = llm.invoke(message)
print("Business context: ", response_1.content[0]['text'])

question_2 = f"from the business context below, identify the the top 3 pain points that can be solved with an agentic AI solution. keep the response bulleted into 3-4 items. \n\nBusiness context: {response_1.content[0]['text']}"

message.append({"role": "user", "content": question_2})

response_2 = llm.invoke(message)
print("Pain points: ", response_2.content[0]['text'])

question_3 = f"from the pain points below, identify how the pain points can be solved with an agentic AI solution. keep the response bulleted into 3-4 items. \n\nPain points: {response_2.content[0]['text']}"

message.append({"role": "user", "content": question_3})

response_3 = llm.invoke(message)

print("Top 3 pain points solutions: ", response_3.content[0]['text'])
