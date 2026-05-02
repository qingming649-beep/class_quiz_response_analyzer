from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any


@dataclass
class QuizRecord:
    student_name: str
    student_id: str
    question_id: str
    submitted_answer: str
    correct_answer: str
    submitted_time: str

    def is_correct(self) -> bool:
        return self.submitted_answer.strip() == self.correct_answer.strip()

    def to_dict(self) -> Dict[str, Any]:
        return {
            'student_name': self.student_name,
            'student_id': self.student_id,
            'question_id': self.question_id,
            'submitted_answer': self.submitted_answer,
            'correct_answer': self.correct_answer,
            'submitted_time': self.submitted_time,
            'is_correct': self.is_correct()
        }


@dataclass
class StudentStats:
    student_name: str
    student_id: str
    total_questions: int = 0
    correct_count: int = 0
    question_records: List[QuizRecord] = field(default_factory=list)

    @property
    def accuracy(self) -> float:
        if self.total_questions == 0:
            return 0.0
        return self.correct_count / self.total_questions

    @property
    def accuracy_percent(self) -> str:
        return f"{self.accuracy * 100:.2f}%"

    def add_record(self, record: QuizRecord) -> None:
        self.question_records.append(record)
        self.total_questions += 1
        if record.is_correct():
            self.correct_count += 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            'student_name': self.student_name,
            'student_id': self.student_id,
            'total_questions': self.total_questions,
            'correct_count': self.correct_count,
            'accuracy': self.accuracy,
            'accuracy_percent': self.accuracy_percent
        }


@dataclass
class QuestionStats:
    question_id: str
    total_submissions: int = 0
    correct_count: int = 0
    records: List[QuizRecord] = field(default_factory=list)

    @property
    def accuracy(self) -> float:
        if self.total_submissions == 0:
            return 0.0
        return self.correct_count / self.total_submissions

    @property
    def accuracy_percent(self) -> str:
        return f"{self.accuracy * 100:.2f}%"

    def add_record(self, record: QuizRecord) -> None:
        self.records.append(record)
        self.total_submissions += 1
        if record.is_correct():
            self.correct_count += 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            'question_id': self.question_id,
            'total_submissions': self.total_submissions,
            'correct_count': self.correct_count,
            'accuracy': self.accuracy,
            'accuracy_percent': self.accuracy_percent
        }


@dataclass
class AnalysisResult:
    records: List[QuizRecord]
    student_stats: Dict[str, StudentStats]
    question_stats: Dict[str, QuestionStats]
    low_accuracy_questions: List[QuestionStats]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'total_records': len(self.records),
            'total_students': len(self.student_stats),
            'total_questions': len(self.question_stats),
            'low_accuracy_count': len(self.low_accuracy_questions)
        }
