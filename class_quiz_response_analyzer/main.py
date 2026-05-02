import argparse
import sys
from pathlib import Path

from quiz_analyzer import DataReader, QuizAnalyzer, Exporter, AnalysisConfig


def print_summary(result):
    print("\n" + "="*50)
    print("课堂互动答题统计分析报告")
    print("="*50)
    print(f"\n【基本信息】")
    print(f"  总答题记录数: {len(result.records)}")
    print(f"  参与学生数: {len(result.student_stats)}")
    print(f"  题目总数: {len(result.question_stats)}")
    
    print(f"\n【低正确率题目（<60%）】")
    if result.low_accuracy_questions:
        print(f"  共 {len(result.low_accuracy_questions)} 道题目：")
        for q in result.low_accuracy_questions:
            print(f"    - 题目 {q.question_id}: 正确率 {q.accuracy_percent} "
                  f"({q.correct_count}/{q.total_submissions})")
    else:
        print("  无低正确率题目，所有题目正确率均 >= 60%")


def print_student_ranking(student_stats, top_n=10):
    print(f"\n【学生正确率排名（Top {top_n}）】")
    students = list(student_stats.values())
    students.sort(key=lambda x: x.accuracy, reverse=True)
    
    for i, s in enumerate(students[:top_n], 1):
        print(f"  {i}. {s.student_name} ({s.student_id}): "
              f"正确率 {s.accuracy_percent} ({s.correct_count}/{s.total_questions})")


def run_analysis(input_file, output_dir, low_accuracy_threshold=0.6):
    try:
        input_path = Path(input_file)
        root_dir = str(input_path.parent.absolute())
        
        print(f"\n正在读取数据: {input_file}")
        reader = DataReader()
        records = reader.read_csv(input_file)
        print(f"  成功读取 {len(records)} 条记录")
        
        print(f"\n正在进行统计分析...")
        config = AnalysisConfig(low_accuracy_threshold=low_accuracy_threshold)
        analyzer = QuizAnalyzer(config=config)
        result = analyzer.analyze(records)
        
        print_summary(result)
        print_student_ranking(result.student_stats)
        
        print(f"\n正在导出分析结果...")
        exporter = Exporter()
        output_files = exporter.export_all_results(result, output_dir, root_dir=root_dir)
        
        print("\n【导出文件清单】")
        for name, path in output_files.items():
            print(f"  - {name}: {path}")
        
        print("\n" + "="*50)
        print("分析完成！")
        print("="*50 + "\n")
        
        return result, output_files
        
    except FileNotFoundError as e:
        print(f"错误: 找不到文件 - {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"错误: 数据格式问题 - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='课堂互动答题统计工具 - 分析学生答题数据',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例用法:
  python main.py -i quiz_records.csv -o ./output
  python main.py -i data.csv -o results --threshold 0.5
        '''
    )
    
    parser.add_argument(
        '-i', '--input',
        required=True,
        help='输入CSV文件路径（包含答题记录）'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='./output',
        help='输出目录路径（默认: ./output）'
    )
    
    parser.add_argument(
        '--threshold',
        type=float,
        default=0.6,
        help='低正确率阈值（默认: 0.6，即60%）'
    )
    
    args = parser.parse_args()
    
    run_analysis(
        input_file=args.input,
        output_dir=args.output,
        low_accuracy_threshold=args.threshold
    )


if __name__ == '__main__':
    main()
