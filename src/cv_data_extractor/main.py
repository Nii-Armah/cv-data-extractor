import os

from dotenv import load_dotenv

from cv_data_extractor.client import chat_with_llm

load_dotenv()

if __name__ == '__main__':
    prompt = 'Hello'
    base_url = os.getenv('BASE_URL', '')
    api_key = os.getenv('API_KEY', '')
    model = os.getenv('MODEL', '')
    response = chat_with_llm(prompt, base_url=base_url, model=model, api_key=api_key)
    print(response)
