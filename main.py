import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(template_path, placeholder_name, content):
    template = read_file(template_path)
    return template.replace(f"{{{placeholder_name}}}", content)


def generate_with_ai(prompt):
    """Send prompt to AI and return generated text."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


def save_output(text, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    parser = argparse.ArgumentParser(description="AI QA Test Case Agent")
    parser.add_argument("--input", required=True)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--review-prompt", default="prompts/review_mint_tc.txt")
    parser.add_argument("--output", default="~/Downloads/test_cases.txt")

    args = parser.parse_args()
    output_path = os.path.expanduser(args.output)

    # Step 1: read input requirements
    input_text = read_file(args.input)

    # Step 2: build generation prompt
    generation_prompt = build_prompt(args.prompt, "input", input_text)

    # Step 3: generate test cases
    generated_test_cases = generate_with_ai(generation_prompt)

    # Step 4: build review prompt from file
    review_prompt = build_prompt(
        args.review_prompt,
        "test_cases",
        generated_test_cases
    )

    # Step 5: review and improve generated test cases
    improved_test_cases = generate_with_ai(review_prompt)

    # Step 6: save result
    save_output(improved_test_cases, output_path)

    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()