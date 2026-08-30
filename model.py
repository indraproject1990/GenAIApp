import warnings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from config import MODEL_ID, API_KEY, PARAMETERS

# Define JSON output structure
class AIResponse(BaseModel):
    summary: str = Field(description="Summary of the user's message")
    sentiment: int = Field(description="Sentiment score from 0 (negative) to 100 (positive)")
    response: str = Field(description="Suggested response to the user")

# JSON output parser
json_parser = JsonOutputParser(pydantic_object=AIResponse)

# Function to initialize a model
def initialize_model(model_id):
    return ChatGoogleGenerativeAI(
    model=model_id, # gemini-2.5-flash
    google_api_key=API_KEY,
    temperature=PARAMETERS["temperature"],
    max_output_tokens=PARAMETERS["max_output_tokens"],
)

# Initialize models
google_llm = initialize_model(MODEL_ID)

# Prompt template
prompt = PromptTemplate(
    template="System: {system_prompt}\n{format_prompt}\nHuman: {user_prompt}\nAI:",
    input_variables=["system_prompt", "format_prompt", "user_prompt"],  # Dynamic variables that will be provided when invoking the chain
    # partial_variables={"format_instructions": format_instructions},  # Static variables set once when creating the prompt
)

def get_ai_response(model, template, system_prompt, user_prompt):
    chain = template | model |json_parser
    return chain.invoke({'system_prompt':system_prompt, 'user_prompt':user_prompt, 'format_prompt':json_parser.get_format_instructions()})

# Model-specific response functions
def googleai_response(system_prompt, user_prompt):
    return get_ai_response(google_llm, prompt, system_prompt, user_prompt)

