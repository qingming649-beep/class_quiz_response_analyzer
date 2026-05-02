import csv
from typing import List
from pathlib import Path

from quiz_analyzer.models import QuizRecord


class DataReader:
    REQUIRED_FIELDS = [
        'student_name',
        'student_id', 
        'question_id',
        'submitted_answer',
        'correct_answer',
        'submitted_time'
    ]

    def __init__(self, encoding: str = 'utf-8-sig'):
        self.encoding = encoding

    def read_csv(self, file_path: str) -> List[QuizRecord]:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        records = []
        with open(path, 'r', encoding=self.encoding, newline='') as f:
            reader = csv.DictReader(f)
            self._validate_fields(reader.fieldnames)
            
            for row_num, row in enumerate(reader, start=2):
                try:
                    record = self._parse_row(row, row_num)
                    records.append(record)
                except ValueError as e:
                    raise ValueError(f"Error at row {row_num}: {e}")

        return records

    def _validate_fields(self, fieldnames: List[str]) -> None:
        if fieldnames is None:
            raise ValueError("CSV file is empty or has no header row")

        missing_fields = []
        for required in self.REQUIRED_FIELDS:
            if required not in fieldnames:
                missing_fields.append(required)

        if missing_fields:
            raise ValueError(
                f"CSV missing required fields: {', '.join(missing_fields)}. "
                f"Required fields: {', '.join(self.REQUIRED_FIELDS)}"
            )

    def _parse_row(self, row: dict, row_num: int) -> QuizRecord:
        def get_field(name: str) -> str:
            value = row.get(name, '').strip()
            if not value:
                raise ValueError(f"Field '{name}' cannot be empty")
            return value

        return QuizRecord(
            student_name=get_field('student_name'),
            student_id=get_field('student_id'),
            question_id=get_field('question_id'),
            submitted_answer=row.get('submitted_answer', '').strip(),
            correct_answer=row.get('correct_answer', '').strip(),
            submitted_time=get_field('submitted_time')
        )
