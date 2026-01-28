import telebot
import datetime

# ===== CONFIG =====
BOT_TOKEN = "8012732376:AAHD8FDc2N9QmSsCCN2d-4JcBL5vjrj_1Os"
PAYMENT_LINK = "https://rzp.io/rzp/R5Mf00gC"  # <-- your Razorpay link

bot = telebot.TeleBot(BOT_TOKEN)

# TEMP storage (fine for Day 1–2)
paid_users = set()

# ===== QUESTIONS =====
QUESTIONS = [
    {
        "question": "If x is an integer and 2x + 3 is even, which of the following must be true?",
        "options": {
            "A": "x is even",
            "B": "x is odd",
            "C": "x is prime",
            "D": "x is negative",
            "E": "x is zero"
        },
        "answer": "B",
        "explanation": (
            "2x is always even for any integer x. "
            "For 2x + 3 to be even, 3 must make an even number, "
            "which means x must be odd."
        )
    },
    {
        "question": "What is the remainder when 7^4 is divided by 6?",
        "options": {
            "A": "0",
            "B": "1",
            "C": "3",
            "D": "4",
            "E": "5"
        },
        "answer": "B",
        "explanation": (
            "7 ≡ 1 (mod 6). Therefore, 7^4 ≡ 1^4 ≡ 1 (mod 6)."
        )
    },
    {
        "question": "If the average of five numbers is 12 and four of them sum to 40, what is the fifth number?",
        "options": {
            "A": "8",
            "B": "10",
            "C": "12",
            "D": "20",
            "E": "60"
        },
        "answer": "D",
        "explanation": (
            "Average × number of values = total sum. "
            "12 × 5 = 60. Fifth number = 60 − 40 = 20."
        )
    }
]

# ===== HELPERS =====
def get_today_question():
    index = datetime.date.today().day % len(QUESTIONS)
    return QUESTIONS[index]

# ===== COMMANDS =====
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        """👋 Welcome to *GMAT Focus Practice*

✔ 1 GMAT-level question daily  
✔ Clear explanations  
✔ No spam  

Type /today to try a free question."""
    )

@bot.message_handler(commands=["today"])
def today(message):
    q = get_today_question()
    text = f"""🧠 *Today's GMAT Question*

{q['question']}

A. {q['options']['A']}
B. {q['options']['B']}
C. {q['options']['C']}
D. {q['options']['D']}
E. {q['options']['E']}

Type /explain to see the explanation."""
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=["explain"])
def explain(message):
    uid = message.from_user.id
    q = get_today_question()

    if uid in paid_users:
        bot.send_message(
            message.chat.id,
            f"""✅ *Answer:* {q['answer']}

*Explanation:*  
{q['explanation']}"""
        )
    else:
        bot.send_message(
            message.chat.id,
            f"""🔒 *Explanation locked*

Unlock lifetime access:
💰 ₹349 (one-time)

✔ Full explanations
✔ Daily GMAT Focus practice
✔ No ads

👉 Pay here:
{PAYMENT_LINK}

After payment, send:
*UNLOCK*"""
        )

@bot.message_handler(func=lambda m: m.text and m.text.upper() == "UNLOCK")
def unlock(message):
    paid_users.add(message.from_user.id)
    bot.send_message(
        message.chat.id,
        "✅ Access unlocked! You can now view explanations 🎉"
    )

# ===== START BOT =====
print("GMAT bot is running...")
bot.infinity_polling()
