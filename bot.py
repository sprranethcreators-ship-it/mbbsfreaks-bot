TOKEN = "8737034764:AAGcA-25BosyewLBrrT2Am5gUnCpD1k0fF8"

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "8737034764:AAGcA-25BosyewLBrrT2Am5gUnCpD1k0fF8"

ANDROID_LINK = "https://play.google.com/store/apps/details?id=com.mbbsfreaks.app"
IOS_LINK = "https://apps.apple.com/in/app/mbbs-freaks/id6757971583"

SUBJECTS = {
    "1st Year": ["Anatomy", "Physiology", "Biochemistry"],
    "2nd Year": ["Pathology", "Pharmacology", "Microbiology"],
    "3rd Year": ["FMT", "PSM"],
    "Final Year": [
        "Medicine",
        "Surgery",
        "OBG",
        "Pediatrics",
        "Orthopedics",
        "ENT",
        "Ophthalmology",
    ],
}

PDF_FILES = {
    "Anatomy": "samples/anatomy.pdf",
    "Physiology": "samples/physiology.pdf",
    "Biochemistry": "samples/biochemistry.pdf",
    "Pathology": "samples/pathology.pdf",
    "Pharmacology": "samples/pharmacology.pdf",
    "Microbiology": "samples/microbiology.pdf",
}

KEYWORDS = [
    "need notes",
    "full notes",
    "buy notes",
    "notes",
    "interested",
    "price",
    "purchase",
]


def year_menu():
    return ReplyKeyboardMarkup(
        [
            [KeyboardButton("1st Year"), KeyboardButton("2nd Year")],
            [KeyboardButton("3rd Year"), KeyboardButton("Final Year")],
        ],
        resize_keyboard=True,
    )


def subject_menu(year):
    buttons = [[KeyboardButton(subject)] for subject in SUBJECTS[year]]
    buttons.append([KeyboardButton("🔙 Back")])
    return ReplyKeyboardMarkup(buttons, resize_keyboard=True)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text(
        "📚 Welcome to MBBS Freaks\n\nSelect Your Year:",
        reply_markup=year_menu(),
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🔙 Back":
        context.user_data.clear()
        await update.message.reply_text(
            "Select Your Year:",
            reply_markup=year_menu(),
        )
        return

    if text in SUBJECTS:
        context.user_data["year"] = text

        await update.message.reply_text(
            f"Select Subject ({text})",
            reply_markup=subject_menu(text),
        )
        return

    selected_year = context.user_data.get("year")

    if selected_year and text in SUBJECTS[selected_year]:

        context.user_data["subject"] = text

        if text not in PDF_FILES:
            await update.message.reply_text(
                "⏳ Notes for this subject will be added soon."
            )
            return

        pdf_path = PDF_FILES[text]

        with open(pdf_path, "rb") as pdf:
            await update.message.reply_document(
                document=pdf,
                caption=f"📄 Sample Notes - {text}",
            )

        keyboard = InlineKeyboardMarkup(
            [
                [
                    InlineKeyboardButton(
                        "📚 Get Complete Notes",
                        callback_data="complete_notes",
                    )
                ]
            ]
        )

        await update.message.reply_text(
            "Want access to complete notes?",
            reply_markup=keyboard,
        )
        return

    lower_text = text.lower()

    if any(keyword in lower_text for keyword in KEYWORDS):
        await send_poster_and_buy(update, context)


async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "complete_notes":
        await send_poster_and_buy_callback(query, context)


async def send_poster_and_buy(update, context):
    year = context.user_data.get("year", "")

    poster_file = None

    if year == "1st Year":
        poster_file = "posters/1st year.jpeg"
    elif year == "2nd Year":
        poster_file = "posters/2nd year.jpeg"
    else:
        poster_file = "posters/3rd year.jpeg"

    try:
        with open(poster_file, "rb") as photo:
            await update.message.reply_photo(photo=photo)
    except:
        pass

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📱 Android App",
                    url=ANDROID_LINK,
                )
            ],
            [
                InlineKeyboardButton(
                    "🍎 iPhone App",
                    url=IOS_LINK,
                )
            ],
        ]
    )

    await update.message.reply_text(
        "💎 Buy Full Notes",
        reply_markup=keyboard,
    )


async def send_poster_and_buy_callback(query, context):
    year = context.user_data.get("year", "")

    poster_file = None

    if year == "1st Year":
        poster_file = "posters/1st year.jpeg"
    elif year == "2nd Year":
        poster_file = "posters/2nd year.jpeg"
    else:
        poster_file = "posters/3rd year.jpeg"

    try:
        with open(poster_file, "rb") as photo:
            await query.message.reply_photo(photo=photo)
    except:
        pass

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "📱 Android App",
                    url=ANDROID_LINK,
                )
            ],
            [
                InlineKeyboardButton(
                    "🍎 iPhone App",
                    url=IOS_LINK,
                )
            ],
        ]
    )

    await query.message.reply_text(
        "💎 Buy Full Notes",
        reply_markup=keyboard,
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    from telegram.ext import CallbackQueryHandler

    app.add_handler(CallbackQueryHandler(button_click))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message,
        )
    )

    print("Bot Started...")
    app.run_polling()


if __name__ == "__main__":
    main()