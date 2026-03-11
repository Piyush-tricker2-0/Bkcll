import telebot
import time
import os

# Aapka Token
TOKEN = "8631802412:AAFU5sruASnXipfpVWEbXTRB_iECuzPOS8s"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "🔥 **PIYUSH A2Z TRICKS Bot Live!**\n\nFormat: `/spam [text] [count]`\nAdmin Only (Groups)")

@bot.message_handler(commands=['spam'])
def handle_spam(message):
    try:
        # Admin Check for Groups/Supergroups
        if message.chat.type in ['group', 'supergroup']:
            user_status = bot.get_chat_member(message.chat.id, message.from_user.id).status
            if user_status not in ['administrator', 'creator']:
                bot.reply_to(message, "❌ **Access Denied:** Sirf Admin use kar sakte hain.")
                return

        # Parsing Command
        msg_parts = message.text.split()
        if len(msg_parts) < 3:
            bot.reply_to(message, "❌ Use: `/spam Hello 10`")
            return

        count = int(msg_parts[-1])
        text = " ".join(msg_parts[1:-1])

        # Security Gap (Taaki bot ban na ho)
        if count > 500: count = 500

        for i in range(count):
            bot.send_message(message.chat.id, text)
            time.sleep(0.1) # Fast delay

    except Exception as e:
        print(f"Error: {e}")

# Hosting ke liye infinity polling zaroori hai
print("Bot Started...")
bot.infinity_polling()
