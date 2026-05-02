from typing import List, Dict
from dataclasses import dataclass

from quiz_analyzer.models import (
    QuizRecord, 
    StudentStats, 
    QuestionStats, 
    AnalysisResult
)


@dataclass
class AnalysisConfig:
    low_accuracy_threshold: float = 0.6


class QuizAnalyzer:
    def __init__(self, config: AnalysisConfig = None):
        self.config = config or AnalysisConfig()

    def analyze(self, records: List[QuizRecord]) -> AnalysisResult:
        student_stats = self._aggregate_by_student(records)
        question_stats = self._aggregate_by_question(records)
        low_accuracy_questions = self._find_low_accuracy_questions(question_stats)

        return AnalysisResult(
            records=records,
            student_stats=student_stats,
            question_stats=question_stats,
            low_accuracy_questions=low_accuracy_questions
        )

    def _aggregate_by_student(self, records: List[QuizRecord]) -> Dict[str, StudentStats]:
        student_stats: Dict[str, StudentStats] = {}

        for record in records:
            key = record.student_id
            if key not in student_stats:
                student_stats[key] = StudentStats(
                    student_name=record.student_name,
                    student_id=record.student_id
                )
            student_stats[key].add_record(record)

        return student_stats

    def _aggregate_by_question(self, records: List[QuizRecord]) -> Dict[str, QuestionStats]:
        question_stats: Dict[str, QuestionStats] = {}

        for record in records:
            key = record.question_id
            if key not in question_stats:
                question_stats[key] = QuestionStats(question_id=record.question_id)
            question_stats[key].add_record(record)

        return question_stats

    def _find_low_accuracy_questions(self, question_stats: Dict[str, QuestionStats]) -> List[QuestionStats]:
        low_accuracy = []
        threshold = self.config.low_accuracy_threshold

        for stats in question_stats.values():
            if stats.accuracy < threshold:
                low_accuracy.append(stats)

        low_accuracy.sort(key=lambda x: x.accuracy)
        return low_accuracy

    def get_student_ranking(self, student_stats: Dict[str, StudentStats], by: str = 'accuracy') -> List[StudentStats]:
        stats_list = list(student_stats.values())
        
        if by == 'accuracy':
            stats_list.sort(key=lambda x: x.accuracy, reverse=True)
        elif by == 'correct_count':
            stats_list.sort(key=lambda x: x.correct_count, reverse=True)
        elif by == 'total_questions':
            stats_list.sort(key=lambda x: x.total_questions, reverse=True)
        
        return stats_list

    def get_question_ranking(self, question_stats: Dict[str, QuestionStats], ascending: bool = True) -> List[QuestionStats]:
        stats_list = list(question_stats.values())
        stats_list.sort(key=lambda x: x.accuracy, reverse=not ascending)
        return stats_list
