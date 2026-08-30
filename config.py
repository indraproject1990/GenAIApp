import os

MODEL_ID = 'gemini-3.5-flash-lite' # 'gemini-3.6-flash' # 'gemini-3.5-flash-lite'
API_KEY = os.getenv('API_KEY') # Replace with your actual API key

# genai.configure(api_key=api_key)
PARAMETERS = {
    "max_output_tokens": 256,  # controls the maximum number of tokens in the generated output
    "temperature": 0.2,        # controls randomness/creativity of the model's responses
}