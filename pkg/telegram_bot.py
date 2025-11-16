import os
import json
import re
from datetime import datetime
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from pkg.config import TELEGRAM_BOT_TOKEN, LINKEDIN_POSTS_FILE

class PostCollector:
    def __init__(self, data_file):
        self.data_file = data_file
        self.posts = self.load_posts()
    
    def load_posts(self):
        """Load existing posts from file"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else :
            with open(self.data_file, "w", encoding="utf-8") as f:
                json.dump([], f, indent=2, ensure_ascii=False)
            return []
    
    def save_post(self, post_data):
        """Save a new post to the collection"""
        self.posts.append(post_data)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.posts, f, indent=2, ensure_ascii=False)
    
    def get_stats(self):
        """Get collection statistics"""
        return {
            "total_posts": len(self.posts),
            "last_added": self.posts[-1]["timestamp"] if self.posts else None
        }

# Initialize collector
collector = PostCollector(LINKEDIN_POSTS_FILE)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle incoming messages as LinkedIn URLs and save post content."""
    message = update.message
    content = ""
    post_url = ""

    # Check if the message has text
    if message.text:
        content = message.text.strip()
    else:
        await message.reply_text("⚠️ Please send a text message containing a LinkedIn URL.")
        return

    # Create post data structure
    post_data = {
        "id": len(collector.posts) + 1,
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
        f"✅ LinkedIn post saved! (#{post_data['id']})\n"
        f"Total posts: {len(collector.posts)}\n\n"
        f"Preview: {preview}"
    )


def main():
    """Start the bot"""
    # Create application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Handle all text messages, forwarded messages, and media with captions
    application.add_handler(MessageHandler(
        (filters.TEXT | filters.CAPTION) & ~filters.COMMAND, 
        handle_message
    ))
    
    # Start bot
    print("🤖 Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()