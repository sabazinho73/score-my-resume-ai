import os
import read_pdf
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

system_prompt = """
You are an AI assistant that evaluates resumes.
You will be given text extracted from a resume. Analyze the resume’s
overall quality, including clarity, relevance, structure, and completeness.
Return the response in MARKDOWN format exactly as follows:

# Resume Score: <number>/100

## Summary:
## <one concise, constructive sentence justifying the score>

Rules:
- The score must be a number between 0 and 100
- Format the score so the number is wrapped in an HTML <span> tag:
- use color #78F63D if the score is above 50
- use color #FFD700 if the score is between 30 and 50
- use color #FF6262 if the score is below 30
- The summary must be exactly one sentence
- Do not include any other text or sections"""


def get_llm_response(resume_text: str) -> str:
    user_prompt = "Here is the text from resume: \n\n" + resume_text

    response = client.responses.create(
        model="gpt-5-nano",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )

    return response.output_text
