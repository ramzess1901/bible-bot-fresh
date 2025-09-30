import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

class SimpleBibleBot:
    def __init__(self, token):
        self.token = token
        self.application = Application.builder().token(token).build()
        self.setup_handlers()
    
    def setup_handlers(self):
        """Настройка обработчиков команд"""
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CommandHandler("verse", self.verse))
        self.application.add_handler(CommandHandler("prayer", self.prayer))
    
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /start"""
        await update.message.reply_text(
            " Привет! Я простой библейский бот.\n\n"
            "Команды:\n"
            "/start - это сообщение\n"
            "/verse - случайный стих\n"
            "/prayer - молитва\n\n"
            "Бот работает! "
        )
    
    async def verse(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /verse"""
        verses = [
            " <b>Иоанна 3:16</b>\n\nИбо так возлюбил Бог мир, что отдал Сына Своего Единородного, дабы всякий верующий в Него, не погиб, но имел жизнь вечную.",
            " <b>Римлянам 8:28</b>\n\nПритом знаем, что любящим Бога, призванным по Его изволению, все содействует ко благу.",
            " <b>Филиппийцам 4:13</b>\n\nВсе могу в укрепляющем меня Иисусе Христе."
        ]
        import random
        await update.message.reply_text(random.choice(verses), parse_mode='HTML')
    
    async def prayer(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Обработчик команды /prayer"""
        prayers = [
            " <b>Молитва</b>\n\nГосподи, благослови этот день и направь мои steps.",
            " <b>Молитва</b>\n\nСпасибо Тебе, Боже, за новую жизнь во Христе."
        ]
        import random
        await update.message.reply_text(random.choice(prayers), parse_mode='HTML')
    
    def run(self):
        """Запускает бота"""
        logging.info(" Запускаем бота...")
        self.application.run_polling()

def main():
    """Основная функция"""
    # Получаем токен из переменных окружения
    token = os.getenv('BOT_TOKEN')
    
    if not token:
        logging.error(" BOT_TOKEN не найден")
        return
    
    # Создаем и запускаем бота
    bot = SimpleBibleBot(token)
    bot.run()

if __name__ == '__main__':
    main()
