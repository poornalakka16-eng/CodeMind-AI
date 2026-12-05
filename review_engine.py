
from groq import Groq

MODEL = "openai/gpt-oss-20b"


def review_python_file(file_path, api_key):

    if not api_key:
        raise ValueError("Groq API key is missing.")

    # Read Python source code
    with open(file_path, "r", encoding="utf-8", errors="replace") as file:
        code = file.read()

    if not code.strip():
        return "The selected Python file is empty."

    # Limit input size
    code = code[:20000]

    # Add line numbers for accurate review
    numbered_code = "\n".join(
        f"{i}: {line}"
        for i, line in enumerate(code.splitlines(), start=1)
    )

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
You are CodeMind AI, an expert Python code reviewer.

Analyze the supplied Python code carefully.

Review these areas:

1. Bugs and logical errors
2. Code quality and readability
3. Security risks
4. Performance improvements
5. Duplicate or unnecessary code
6. Best practices

For every finding:
- Mention its severity: Critical, High, Medium, or Low.
- Mention the exact line number when identifiable.
- Explain the problem in beginner-friendly language.
- Suggest a practical solution.

Important:
- Do not invent bugs.
- Distinguish confirmed problems from possible risks.
- Do not execute the supplied code.
- If no issues are found, say so.
- Provide an overall code quality summary.
"""
            },
            {
                "role": "user",
                "content": f"""
Review this Python file:

File: {file_path}

Source code:
{numbered_code}
"""
            }
        ],
        temperature=0.1,
        max_completion_tokens=3000
    )

    answer = response.choices[0].message.content

    if not answer:
        return "The AI model returned an empty review."

    return answer
