import os
import re
import google.generativeai as genai
import sys

# --- CONFIGURATION ---
# Replace with your actual Google Gemini API Key
API_KEY = os.getenv("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")

def configure_genai():
    """Configures the Gemini API."""
    if API_KEY == "YOUR_GEMINI_API_KEY":
        print("Error: Please set your GEMINI_API_KEY in LLM_QA_CLI.py or environment variables.")
        return False
    
    genai.configure(api_key=API_KEY)
    return True

# --- PREPROCESSING ---
def preprocess_question(text):
    """
    Applies basic NLP preprocessing:
    1. Lowercasing
    2. Punctuation removal
    3. Tokenization (splitting)
    
    Returns:
        tuple: (list of tokens, cleaned_string)
    """
    if not text:
        return [], ""

    # 1. Lowercasing
    text = text.lower()
    
    # 2. Punctuation removal (keep alphanumeric and spaces)
    text = re.sub(r'[^\w\s]', '', text)
    
    # 3. Tokenization
    tokens = text.split()
    
    # Reconstruct cleaned string for the LLM
    cleaned_string = " ".join(tokens)
    
    return tokens, cleaned_string

# --- LLM INTERACTION ---
def get_llm_response(prompt):
    """Sends the prompt to Gemini API and returns the text response."""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error communicating with API: {str(e)}"

# --- MAIN CLI LOOP ---
def run_cli():
    if not configure_genai():
        return

    print("--- NLP Q&A System (CLI) ---")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        user_input = input("Enter your question: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting...")
            break
            
        if not user_input.strip():
            continue

        # Preprocess
        tokens, processed_text = preprocess_question(user_input)
        
        print(f"\n[Debug] Tokens: {tokens}")
        print(f"[Debug] Processed Query: {processed_text}")
        print("Waiting for LLM response...\n")

        # Get Answer
        answer = get_llm_response(processed_text)
        
        print(f"Answer: {answer}\n" + "-"*30 + "\n")

if __name__ == "__main__":
    run_cli()