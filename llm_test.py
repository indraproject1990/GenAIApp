from model import googleai_response

def call_all_models(system_prompt, user_prompt):
    google_result = googleai_response(system_prompt, user_prompt)
    print("Google Response:\n", google_result.content[0]["text"])

# Example call to test all models
call_all_models("You are a helpful assistant who provides concise and accurate answers", "What is the capital of Canada? Tell me a cool fact about it as well")
