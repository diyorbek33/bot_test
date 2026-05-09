import asyncio
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional
from quiz_manager import Question


class SessionMode(Enum):
    LEARNING = auto()
    EXAM = auto()


class SessionState(Enum):
    SETUP = auto()        # выбор параметров
    QUESTION = auto()     # показан вопрос, ждём ответов
    RESULT = auto()       # показываем результат вопроса
    FINISHED = auto()     # сессия завершена


@dataclass
class ParticipantResult:
    """Результат одного участника за всю сессию."""
    user_id: int
    name: str
    correct: int = 0
    total: int = 0

    @property
    def score(self) -> int:
        return self.correct


@dataclass
class QuestionAnswer:
    """Ответы участников на текущий вопрос."""
    # user_id -> chosen_option_index
    answers: dict[int, int] = field(default_factory=dict)


@dataclass
class Session:
    chat_id: int
    mode: SessionMode
    questions: list[Question]
    time_per_question: int = 30   # секунд (для экзамена)
    subject: Optional[str] = None  # для learning mode

    # Текущее состояние
    state: SessionState = SessionState.SETUP
    current_index: int = 0
    current_answers: QuestionAnswer = field(default_factory=QuestionAnswer)

    # Участники: user_id -> ParticipantResult
    participants: dict[int, ParticipantResult] = field(default_factory=dict)

    # Для learning mode — ошибки
    wrong_indices: list[int] = field(default_factory=list)   # индексы неверных
    is_retry: bool = False  # проходим повтор ошибок?

    # Служебное
    message_id: Optional[int] = None   # id сообщения с текущим вопросом
    timer_task: Optional[asyncio.Task] = None

    # Для setup wizard
    setup_step: str = "mode"

    @property
    def current_question(self) -> Optional[Question]:
        if 0 <= self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    @property
    def total_questions(self) -> int:
        return len(self.questions)

    @property
    def is_last_question(self) -> bool:
        return self.current_index >= self.total_questions - 1

    def register_participant(self, user_id: int, name: str):
        if user_id not in self.participants:
            self.participants[user_id] = ParticipantResult(user_id=user_id, name=name)

    def record_answer(self, user_id: int, name: str, option_index: int) -> bool:
        """Записывает ответ. Возвращает True если ответ новый."""
        if user_id in self.current_answers.answers:
            return False
        self.register_participant(user_id, name)
        self.current_answers.answers[user_id] = option_index
        return True

    def finalize_question(self):
        """Подсчитывает результаты текущего вопроса."""
        q = self.current_question
        if q is None:
            return
        for uid, idx in self.current_answers.answers.items():
            p = self.participants.get(uid)
            if p:
                p.total += 1
                if idx == q.correct_index:
                    p.correct += 1

        # learning mode: запоминаем ошибки
        if self.mode == SessionMode.LEARNING:
            for uid, idx in self.current_answers.answers.items():
                if idx != q.correct_index:
                    if self.current_index not in self.wrong_indices:
                        self.wrong_indices.append(self.current_index)

    def next_question(self):
        self.current_index += 1
        self.current_answers = QuestionAnswer()

    def leaderboard(self) -> list[ParticipantResult]:
        return sorted(self.participants.values(), key=lambda p: p.score, reverse=True)


class SessionManager:
    """Хранит активные сессии по chat_id."""

    def __init__(self):
        self._sessions: dict[int, Session] = {}

    def get(self, chat_id: int) -> Optional[Session]:
        return self._sessions.get(chat_id)

    def create(self, chat_id: int, mode: SessionMode,
               questions: list[Question], **kwargs) -> Session:
        session = Session(chat_id=chat_id, mode=mode,
                          questions=questions, **kwargs)
        self._sessions[chat_id] = session
        return session

    def remove(self, chat_id: int):
        session = self._sessions.pop(chat_id, None)
        if session and session.timer_task:
            session.timer_task.cancel()

    def has_session(self, chat_id: int) -> bool:
        return chat_id in self._sessions
