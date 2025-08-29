import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Логирование
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Данные по StalCraft
LOCATIONS = {
    
    "Bolota": {
        "name": "Болота",
        "description": "Начальная локация. Много новичков. Подходит для тренировки и сбора базового лута.",
        "dangers": "Группы игроков, дикие псы",
        "loot": "Пистолеты, броня 1-го уровня, аптечки",
        "artifacts": ["Ягодка", "Кисель"]
    },
    "Obochina": {
        "name": "обочина",
        "description": "Одна из самых популярных локаций. Много ценных предметов, но и высокая конкуренция.",
        "dangers": "Снайперы, бандиты, выбросы",
        "loot": "Штурмовые винтовки, гранаты, артефакты",
        "artifacts": ["Батарейка", "Жар-птица", "Солнце"]
    },
    "Svalka": {
        "name": "Свалка",
        "description": "Высокоуровневая зона. Только для опытных сталкеров. Высокая радиация и мощные враги.",
        "dangers": "Радиация, контролёры, военные, бандиты",
        "loot": "Элитное оружие, броня 3-го уровня, уникальные артефакты",
        "artifacts": ["Болотный гнилец", "Кристалл", "Протоцибуля"]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            
    },
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     
}
ARTIFACTS = {
    "electra": {
        "name": "Батарейка",
        "effect": "Сопротивление к электрическим аномалиям",
        "found": "Электро аномалии все локации"
    },
    "slime": {
        "name": "кисель",
        "effect": "Медленное восстановление здоровья",
        "found": " с леса аномалия холодец"
    },
    "heat": {
        "name": "Жар-птица",
        "effect": "Защита от жары и огня",
        "found": " с чёрных ив"
    },
    "heart": {
        "name": "Сердце зоны",
        "effect": "Все бафы плюсовые",
        "found": "крафт"
    }
}

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📍 Локации", callback_data='locations')],
        [InlineKeyboardButton("✨ Артефакты", callback_data='artifacts')],
        [InlineKeyboardButton("🛡️ Советы новичкам", callback_data='tips')],
        [InlineKeyboardButton("ℹ️ О StalCraft", callback_data='about')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎮 *Добро пожаловать в StalCraft info Bot!*\n\n"
        "Выживание в Зоне — это искусство. "
        "Выберите, что вас интересует:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

# Обработчик кнопок
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'locations':
        keyboard = [
            [InlineKeyboardButton(LOCATIONS["Bolota"]["name"], callback_data='loc_Bolota')],
            [InlineKeyboardButton(LOCATIONS["Obochina"]["name"], callback_data='loc_Obochina')],
            [InlineKeyboardButton(LOCATIONS["Svalka"]["name"], callback_data='loc_Svalka')],
            [InlineKeyboardButton("⬅️ Назад", callback_data='back_main')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("Выберите локацию:", reply_markup=reply_markup)

    elif query.data == 'artifacts':
        keyboard = [
            [InlineKeyboardButton("Батарейка", callback_data='art_electra')],
            [InlineKeyboardButton("Кисель", callback_data='art_slime')],
            [InlineKeyboardButton("Жар-птица", callback_data='art_heat')],
            [InlineKeyboardButton("Сердце зоны", callback_data='art_heart')],
            [InlineKeyboardButton("⬅️ Назад", callback_data='back_main')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text("Выберите артефакт:", reply_markup=reply_markup)

    elif query.data == 'tips':
        text = (
            "🛡️ *Советы новичкам в StalCraft:*\n\n"
            "1. Начинайте с **Болот** — меньше шансов погибнуть.\n"
            "2. Не бегите сразу в центр — лут хороший, но там засады.\n"
            "3. Берите **противорад. препараты** и **аптечки**.\n"
            "4. Избегайте аномалий особенно вихри — они закручивают за секунды.\n"
            "5. Артефакты можно продать — собирайте!\n"
            "6. Не стреляйте без цели — позиция раскроется.\n\n"
            "Выживай, комбинируй, побеждай!"
        )
        keyboard = [[InlineKeyboardButton("⬅️ Назад", callback_data='back_main')]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif query.data == 'about':
        text = (
            "🌌 *StalCraft* — это PvP и PvE игра в атмосфере Зоны отчуждения.\n\n"
            "🔹 20+ игроков на одной карте\n"
            "🔹 Реалистичное оружие и снаряжение\n"
            "🔹 Артефакты, аномалии, мутанты\n"
            "🔹 Фракции и PvP\n"
            "🔹 Регулярные обновления\n\n"
            "Игра доступна на mac и Windows.\n"
            "Разработчик: *EXBO*"
        )
        keyboard = [[InlineKeyboardButton("⬅️ Назад", callback_data='back_main')]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif query.data.startswith('loc_'):
        loc_key = query.data.split('_')[1]
        loc = LOCATIONS.get(loc_key)
        if loc:
            text = (
                f"📍 *{loc['name']}*\n\n"
                f"{loc['description']}\n\n"
                f"⚠️ *Опасности:* {loc['dangers']}\n"
                f"📦 *Лут:* {loc['loot']}\n"
                f"💎 *Артефакты:* {', '.join(loc['artifacts'])}"
            )
            keyboard = [[InlineKeyboardButton("⬅️ Назад к локациям", callback_data='locations')]]
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif query.data.startswith('art_'):
        art_key = query.data.split('_')[1]
        art = ARTIFACTS.get(art_key)
        if art:
            text = (
                f"✨ *{art['name']}*\n\n"
                f"🔹 *Эффект:* {art['effect']}\n"
                f"🔹 *Где найти:* {art['found']}"
            )
            keyboard = [[InlineKeyboardButton("⬅️ Назад к артефактам", callback_data='artifacts')]]
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

    elif query.data == 'back_main':
        await start_callback_back(query)

async def start_callback_back(query):
    keyboard = [
        [InlineKeyboardButton("📍 Локации", callback_data='locations')],
        [InlineKeyboardButton("✨ Артефакты", callback_data='artifacts')],
        [InlineKeyboardButton("🛡️ Советы новичкам", callback_data='tips')],
        [InlineKeyboardButton("ℹ️ О StalCraft", callback_data='about')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(
        "🎮 *Добро пожаловать в StalCraftinfo Bot!*\n\n"
        "Выберите, что вас интересует:",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

# Запуск бота
def main():
    TOKEN = "8458466982:AAF_o0dGeE8mt_dTu-sKenzH09hi1kEccYM"  # ← Замени на свой токен от @BotFather

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("✅ StalCraft Bot запущен!")
    app.run_polling()

if __name__ == '__main__':
    main()