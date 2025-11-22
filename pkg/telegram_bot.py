import os
import json
import re
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from pkg.config import TELEGRAM_BOT_TOKEN, LINKEDIN_POSTS_FOLDER
from pkg.simple_rag_pipeline.main import create_pipeline

class PostCollector:
    def __init__(self, data_folder):
        self.data_folder = data_folder
        self.number_of_posts = len(os.listdir(data_folder))
        self.rag_pipeline = create_pipeline()
    
    def save_post(self, post_data):
        """Save a new post to the collection"""
        post_id = post_data.get("id", "unknown")
        content = post_data.get("content", "")
        timestamp = post_data.get("timestamp", "")
        message_id = post_data.get("message_id", "")
        user_id = post_data.get("user_id", "")
        
        # Create HTML content
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>LinkedIn Post {post_id}</title>
    <style>
        body {{ font-family: Arial, sans-serif; padding: 20px; }}
        .post {{ border: 1px solid #ddd; padding: 15px; margin-bottom: 20px; }}
        .meta {{ color: #555; font-size: 0.9em; margin-bottom: 10px; }}
    </style>
</head>
<body>
    <div class="post">
        <div class="meta">
            <strong>Post ID:</strong> {post_id} <br>
            <strong>User ID:</strong> {user_id} <br>
            <strong>Message ID:</strong> {message_id} <br>
            <strong>Timestamp:</strong> {timestamp}
        </div>
        <div class="content">
            {content}
        </div>
    </div>
</body>
</html>"""
        
        filename = os.path.join(self.data_folder, f"post_{post_id}.html")
        with open(filename, "w", encoding="utf-8") as html_file:
            html_file.write(html_content)
        self.number_of_posts += 1
        self.rag_pipeline.add_documents([filename])

# Initialize collector
collector = PostCollector(LINKEDIN_POSTS_FOLDER)

async def handle_new_post(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming new Linkedin posts and save post content."""
    message = update.message

    # Check if the message has text
    if message.text and context.args:
        content = " ".join(context.args)
    else:
        await message.reply_text("Please send a valid post.")
        return

    # Create post data structure
    post_data = {
        "id": collector.number_of_posts + 1,
        "content": content,
        "timestamp": datetime.now().isoformat(),
        "message_id": message.message_id,
        "user_id": update.effective_user.id if update.effective_user else None,
    }

    # Save the post
    collector.save_post(post_data)

    # Confirm to user
    preview = content[:100] + "..." if len(content) > 100 else content
    await message.reply_text(
        f"LinkedIn post saved in Datastore.\n"
        f"Total posts: {collector.number_of_posts}\n\n"
        f"Preview: {preview}"
    )
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle general messages and respond using RAG pipeline."""
    message = update.message

    if message.text and context.args:
        query = " ".join(context.args)
    else:
        await message.reply_text("Please send a valid query about your linkedin posts.")
        return
    await message.reply_text("Let me think...")
    response = collector.rag_pipeline.process_query(query)

    await message.reply_text(response)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "*Available Commands:*\n\n"
        "/newpost <text> – Add a new LinkedIn post.\n"
        "/prompt <text> – Search the stored posts.\n"
        "/help – Show this message.\n"
    )
    
    await update.message.reply_text(help_text, parse_mode="Markdown")



def main():
    """Start the bot"""
    # Create application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    add_doc_handler = CommandHandler("newpost", handle_new_post)
    application.add_handler(add_doc_handler)
    query_handler = CommandHandler("prompt", handle_message)
    application.add_handler(query_handler)
    help_handler = CommandHandler("help", help_command)
    application.add_handler(help_handler)

    # Start bot
    print("App is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()