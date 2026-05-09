import random
from dataclasses import dataclass, field
from typing import Optional
from config import SUBJECTS, EXAM_QUESTIONS


@dataclass
class Question:
    text: str
    correct: str
    options: list[str]  # уже перемешанные варианты
    correct_index: int   # индекс правильного в options
    subject: str
    number: int          # номер в исходном файле (1-based)


def load_questions(subject: str) -> list[Question]:
    """Загружает вопросы из файла предмета."""
    path = SUBJECTS[subject]["file"]
    questions = []

    try:
        with open(path, encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f]
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не найден: {path}")

    # Фильтруем полностью пустые строки между блоками
    i = 0
    q_number = 1
    while i < len(lines):
        # Пропускаем ведущие пустые строки
        if not lines[i].strip():
            i += 1
            continue

        # Собираем блок из 5 непустых строк
        block = []
        while i < len(lines) and len(block) < 5:
            if lines[i].strip():
                block.append(lines[i].strip())
            i += 1

        if len(block) < 5:
            break  # неполный блок — игнорируем

        text = block[0]
        correct = block[1]
        wrong = [block[2], block[3], block[4]]

        options = [correct] + wrong
        random.shuffle(options)
        correct_index = options.index(correct)

        questions.append(Question(
            text=text,
            correct=correct,
            options=options,
            correct_index=correct_index,
            subject=subject,
            number=q_number,
        ))
        q_number += 1

    return questions


def get_range(subject: str, start: int, end: int) -> list[Question]:
    """Возвращает вопросы из диапазона [start, end] (1-based)."""
    all_q = load_questions(subject)
    start = max(1, start)
    end = min(end, len(all_q))
    return all_q[start - 1:end]


def get_exam_questions(subject: str = "mixed") -> list[Question]:
    """50 случайных вопросов.

    subject="mixed" — из всех предметов вместе.
    subject="uzbek"/"english"/"philo" — только из одного предмета.
    """
    if subject == "mixed":
        all_questions: list[Question] = []
        for s in SUBJECTS:
            all_questions.extend(load_questions(s))
    else:
        all_questions = load_questions(subject)

    selected = random.sample(all_questions, min(EXAM_QUESTIONS, len(all_questions)))

    for q in selected:
        correct = q.correct
        random.shuffle(q.options)
        q.correct_index = q.options.index(correct)

    return selected
