from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import SUBJECTS, TIME_OPTIONS, OPTION_LABELS


def main_menu_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="📖 Режим изучения", callback_data="mode:learning")
    builder.button(text="🏆 Экзамен / Соревнование", callback_data="mode:exam")
    builder.adjust(1)
    return builder.as_markup()


def subject_select_kb(prefix: str = "subject") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for key, info in SUBJECTS.items():
        builder.button(text=info["label"], callback_data=f"{prefix}:{key}")
    builder.adjust(1)
    return builder.as_markup()


def range_examples_kb(subject: str) -> InlineKeyboardMarkup:
    """Быстрые диапазоны для learning mode."""
    total = SUBJECTS[subject]["total"]
    builder = InlineKeyboardBuilder()
    ranges = [
        (1, 50), (1, 100), (51, 100),
        (101, 200), (201, 300), (1, total),
    ]
    for s, e in ranges:
        if e <= total:
            builder.button(
                text=f"{s}–{e}",
                callback_data=f"range:{s}:{e}"
            )
    builder.button(text="✏️ Ввести вручную", callback_data="range:custom")
    builder.adjust(3)
    return builder.as_markup()


def exam_subject_select_kb() -> InlineKeyboardMarkup:
    """Выбор предмета для экзамена — включая «все предметы»."""
    builder = InlineKeyboardBuilder()
    builder.button(text="🌐 Все предметы (микс)", callback_data="exam_subject:mixed")
    for key, info in SUBJECTS.items():
        builder.button(text=info["label"], callback_data=f"exam_subject:{key}")
    builder.adjust(1)
    return builder.as_markup()


def time_select_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for t in TIME_OPTIONS:
        builder.button(text=f"⏱ {t} сек", callback_data=f"time:{t}")
    builder.adjust(2)
    return builder.as_markup()


def answer_options_kb(question_index: int, options: list[str],
                      disabled: bool = False) -> InlineKeyboardMarkup:
    """Кнопки вариантов ответа для вопроса."""
    builder = InlineKeyboardBuilder()
    for i, (label, text) in enumerate(zip(OPTION_LABELS, options)):
        btn_text = f"{label} {text[:40]}{'…' if len(text) > 40 else ''}"
        if disabled:
            # Кнопки заблокированы — показываем без callback
            builder.button(text=btn_text, callback_data=f"noop:{i}")
        else:
            builder.button(text=btn_text, callback_data=f"ans:{question_index}:{i}")
    builder.adjust(1)
    return builder.as_markup()


def retry_errors_kb(has_errors: bool) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    if has_errors:
        builder.button(text="🔄 Повторить ошибки", callback_data="retry:errors")
    builder.button(text="🏠 Главное меню", callback_data="menu:main")
    builder.adjust(1)
    return builder.as_markup()


def next_question_kb() -> InlineKeyboardMarkup:
    """Кнопка для ручного перехода к следующему вопросу (для ведущего)."""
    builder = InlineKeyboardBuilder()
    builder.button(text="▶️ Следующий вопрос", callback_data="next:question")
    builder.adjust(1)
    return builder.as_markup()


def stop_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="⛔ Остановить", callback_data="stop:session")
    builder.adjust(1)
    return builder.as_markup()
