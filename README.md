# Linkedin-posts-synthetizer

A Telegram bot that answers prompts based on LinkedIn posts he receives, using a simple RAG pipeline.
![Add post screenshot](assets/screenshot_newpost.png)
![Prompt screenshot](assets/screenshot_prompt.png)


## Install
1. (Optional) Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate
```
2. make install
3. install Ollama :
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull qwen2.5:7b
```
    

## Quick Usage
- Create a Telegram bot using Telegram BotFather, and copy the generated token.
- Add the token in your environment :
```bash
export TELEGRAM_BOT_TOKEN="your-new-token"
```
or add it to the .env file
- Run the bot :
```bash
make run
```
- Start using your bot : send **/help** to see available commands 

