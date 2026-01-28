import telebot

BOT_TOKEN = "8012732376:AAHD8FDc2N9QmSsCCN2d-4JcBL5vjrj_1Os"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        """👋 Welcome to GMAT Focus Practice

✔ One GMAT-level question daily
✔ Clear explanations
✔ No spam

Type /today to try a free question."""
    )

@bot.message_handler(commands=["today"])
def today(message):
    bot.send_message(
        message.chat.id,
        """🧠 GMAT Sample Question

If x is an integer and 2x + 3 is even, which of the following must be true?

A. x is even  
B. x is odd  
C. x is prime  
D. x is negative  
E. x is zero  

Type /explain to see the explanation."""
    )

@bot.message_handler(commands=["explain"])
def explain(message):
    bot.send_message(
        message.chat.id,
        """🔒 Explanation locked

Unlock lifetime access to see explanations.
(Payment coming next)"""
    )

bot.infinity_polling()
