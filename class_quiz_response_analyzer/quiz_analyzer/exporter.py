import csv
from typing import List, Dict
from pathlib import Path

from quiz_analyzer.models import QuestionStats, StudentStats, AnalysisResult


class Exporter:
    LOW_ACCURACY_FIELDS = [
        'question_id',
        'total_submissions',
        'correct_count',
        'accuracy',
        'accuracy_percent'
    ]

    STUDENT_STATS_FIELDS = [
        'student_name',
        'student_id',
        'total_questions',
        'correct_count',
        'accuracy',
        'accuracy_percent'
    ]

    def __init__(self, encoding: str = 'utf-8-sig'):
        self.encoding = encoding

    def export_low_accuracy_questions(self, 
                                       questions: List[QuestionStats], 
                                       output_path: str) -> None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, 'w', encoding=self.encoding, newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.LOW_ACCURACY_FIELDS)
            writer.writeheader()
            for question in questions:
                writer.writerow({
                    'question_id': question.question_id,
                    'total_submissions': question.total_submissions,
                    'correct_count': question.correct_count,
                    'accuracy': f"{question.accuracy:.4f}",
                    'accuracy_percent': question.accuracy_percent
                })

    def export_student_stats(self, 
                             student_stats: Dict[str, StudentStats], 
                             output_path: str,
                             sort_by: str = 'accuracy') -> None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        students = list(student_stats.values())
        if sort_by == 'accuracy':
            students.sort(key=lambda x: x.accuracy, reverse=True)
        elif sort_by == 'correct_count':
            students.sort(key=lambda x: x.correct_count, reverse=True)

        with open(path, 'w', encoding=self.encoding, newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.STUDENT_STATS_FIELDS)
            writer.writeheader()
            for student in students:
                writer.writerow({
                    'student_name': student.student_name,
                    'student_id': student.student_id,
                    'total_questions': student.total_questions,
                    'correct_count': student.correct_count,
                    'accuracy': f"{student.accuracy:.4f}",
                    'accuracy_percent': student.accuracy_percent
                })

    def export_question_stats(self, 
                              question_stats: Dict[str, QuestionStats], 
                              output_path: str,
                              sort_by_accuracy: bool = True) -> None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        questions = list(question_stats.values())
        if sort_by_accuracy:
            questions.sort(key=lambda x: x.accuracy, reverse=True)

        with open(path, 'w', encoding=self.encoding, newline='') as f:
            writer = csv.DictWriter(f, fieldnames=self.LOW_ACCURACY_FIELDS)
            writer.writeheader()
            for question in questions:
                writer.writerow({
                    'question_id': question.question_id,
                    'total_submissions': question.total_submissions,
                    'correct_count': question.correct_count,
                    'accuracy': f"{question.accuracy:.4f}",
                    'accuracy_percent': question.accuracy_percent
                })

    def export_all_results(self, 
                           result: AnalysisResult, 
                           output_dir: str,
                           root_dir: str = None) -> Dict[str, str]:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        files = {}

        if root_dir is None:
            root_dir = str(Path.cwd())
        low_accuracy_path = Path(root_dir) / 'low_accuracy_questions.csv'
        self.export_low_accuracy_questions(
            result.low_accuracy_questions, 
            str(low_accuracy_path)
        )
        files['low_accuracy_questions'] = str(low_accuracy_path)

        student_stats_path = output_path / 'student_stats.csv'
        self.export_student_stats(
            result.student_stats, 
            str(student_stats_path)
        )
        files['student_stats'] = str(student_stats_path)

        question_stats_path = output_path / 'question_stats.csv'
        self.export_question_stats(
            result.question_stats, 
            str(question_stats_path)
        )
        files['question_stats'] = str(question_stats_path)

        return files
