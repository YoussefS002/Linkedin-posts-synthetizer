from openai import OpenAI
import ollama

def invoke_ai(system_message: str, user_message: str, provider="ollama") -> str:
    """
    Generic function to invoke an AI model given a system and user message.
    Replace this if you want to use a different AI model.
    """
    if provider == "openai":
        client = OpenAI()  # Insert the API key here, or use env variable $OPENAI_API_KEY.
        response = client.chat.completions.create(
            model="o4-mini",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message},
            ],
        )
        return response.choices[0].message.content
    elif provider == "ollama":
        print("Invoking Ollama model...")
        response = ollama.chat(
            model="qwen2.5:7b",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": user_message}
            ]
        )
        return response['message']['content']