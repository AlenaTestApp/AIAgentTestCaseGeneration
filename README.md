🚀 AI QA Test Case Agent
🧠 Project Description

This project generates structured QA test cases from feature requirements using AI.

The user provides requirements as an input file.
The tool reads the input file, combines it with prompt templates, sends requests to an 
OpenAI model (gpt-4o-mini) via API, improves the generated test cases in a second step, 
and saves the final result into an output file.

🔄 How it works
Reads requirements from input file
Reads generation prompt template
Sends request to OpenAI (gpt-4o-mini) to generate test cases
Reads review prompt template
Sends second request to OpenAI to improve test cases
Saves final result into output file (Downloads)

💡 Purpose
Automates test case creation from requirements and produces a structured and improved baseline instead 
of starting from scratch.

✨ Features
AI-based test case generation
Two-step workflow (generate + improve)
Custom prompt templates (generation + review)
Structured output
Output automatically saved to Downloads

📁 Project Structure
AI_QA_TestAgent/
├── data/
├── prompts/
│ ├── generate_mint_tc.txt
│ └── review_mint_tc.txt
├── main.py
├── requirements.txt
└── README.md

⚙️ Setup
pip install -r requirements.txt

Create .env file in project root:
OPENAI_API_KEY=your_api_key_here

🧩 CLI Template
python main.py --input <path_to_input_file> --prompt <path_to_prompt_file>

🖥 How to Run (Real Example)
python main.py --input data/input_mint.txt --prompt prompts/generate_mint_tc.txt

📤 Output
Generated file is saved automatically to:
~/Downloads/test_cases.txt