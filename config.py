import os

# Токен бота — задаётся через переменную окружения
BOT_TOKEN = os.getenv("BOT_TOKEN", "8674197795:AAHpDXVUTJc5Crh_QSCRbVvsoR53zc8Ffw4")

# Пути к файлам с вопросами
TESTS_DIR = os.path.join(os.path.dirname(__file__), "tests")

SUBJECTS = {
    "uzbek": {
        "file": os.path.join(TESTS_DIR, "uzbek.txt"),
        "label": "🇺🇿 Uzbek",
        "total": 440,
    },
    "english": {
        "file": os.path.join(TESTS_DIR, "english.txt"),
        "label": "🇬🇧 English",
        "total": 440,
    },
    "philo": {
        "file": os.path.join(TESTS_DIR, "philo.txt"),
        "label": "📚 Philosophy",
        "total": 491,
    },
}

# Варианты времени на вопрос (в секундах)
TIME_OPTIONS = [5, 15, 30, 60]

# Количество вопросов в экзамене
EXAM_QUESTIONS = 50

# Эмодзи для вариантов ответов
OPTION_LABELS = ["🅰", "🅱", "🅲", "🅳"]
