from flask import Flask, render_template, request
from LLM_QA_CLI import preprocess_question, get_llm_response, configure_genai

app = Flask(__name__)

# Ensure API is configured on startup
configure_genai()

@app.route('/', methods=['GET', 'POST'])
def index():
    raw_question = ""
    processed_question = ""
    tokens = []
    answer = ""
    
    if request.method == 'POST':
        raw_question = request.form.get('question', '')
        
        if raw_question:
            # 1. Preprocess
            tokens, processed_question = preprocess_question(raw_question)
            
            # 2. Send to LLM
            answer = get_llm_response(processed_question)

    return render_template('index.html', 
                           raw_question=raw_question,
                           processed_question=processed_question,
                           tokens=tokens,
                           answer=answer)

if __name__ == '__main__':
    app.run(debug=True)