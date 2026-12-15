import json
import os
import sys
import time

# ANSI color codes for terminal
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class StudyPilotAI:
    def __init__(self, syllabus_path, questions_path):
        self.syllabus_data = self._load_data(syllabus_path)
        self.questions_data = self._load_data(questions_path)
        
    def _load_data(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def print_header(self, text):
        print(f"\n{Colors.HEADER}{Colors.BOLD}=== {text} ==={Colors.ENDC}\n")

    def print_progress(self, message):
        print(f"{Colors.OKCYAN}{message}{Colors.ENDC}", end="")
        # Simulate thinking for a visually impressive demo
        for _ in range(3):
            time.sleep(0.1)
            print(f"{Colors.OKCYAN}.{Colors.ENDC}", end="", flush=True)
        print()
        
    # Q1. What are my highest priority topics?
    def get_highest_priority_topics(self):
        self.print_header("Highest Priority Topics Analysis")
        self.print_progress("Analyzing topic weightage and past frequency")
        
        priority_topics = []
        for subject, topics in self.syllabus_data['subjects'].items():
            for topic_info in topics:
                topic = topic_info['topic']
                weightage = topic_info['weightage']
                difficulty = topic_info['difficulty']
                freq = self.questions_data.get(subject, {}).get(topic, 0)
                
                # Rule-based priority score: weightage + past freq + difficulty modifier
                priority_score = (weightage * 0.4) + (freq * 0.5) + (difficulty * 2)
                priority_topics.append({
                    'subject': subject,
                    'topic': topic,
                    'score': priority_score
                })
        
        priority_topics.sort(key=lambda x: x['score'], reverse=True)
        
        print(f"\n{Colors.BOLD}{'Subject':<10} | {'Topic':<30} | {'Priority Score'}{Colors.ENDC}")
        print("-" * 60)
        for t in priority_topics[:10]:
            print(f"{Colors.OKGREEN}{t['subject']:<10}{Colors.ENDC} | {t['topic']:<30} | {t['score']:.1f}")

    # Q2. Generate a 7-day study plan
    def generate_study_plan(self):
        self.print_header("7-Day Personalized Study Plan")
        self.print_progress("Generating optimized spaced-repetition plan")
        
        days = 7
        hours_per_day = 6
        
        all_topics = []
        for subject, topics in self.syllabus_data['subjects'].items():
            all_topics.extend([{'subject': subject, **t} for t in topics])
        # Sort by difficulty and weightage to prioritize heavy topics
        all_topics.sort(key=lambda x: x['weightage'] * x['difficulty'], reverse=True)
        
        plan = {f"Day {i+1}": [] for i in range(days)}
        topic_idx = 0
        for day in range(days):
            daily_hours = 0
            while daily_hours < hours_per_day and topic_idx < len(all_topics):
                topic = all_topics[topic_idx]
                time_needed = max(1, int(topic['difficulty'] * 0.6))
                if daily_hours + time_needed <= hours_per_day:
                    plan[f"Day {day+1}"].append(f"{topic['subject']} - {topic['topic']} ({time_needed} hrs)")
                    daily_hours += time_needed
                    topic_idx += 1
                else:
                    break
                    
        print()
        for day, tasks in plan.items():
            print(f"{Colors.BOLD}{Colors.OKBLUE}{day}:{Colors.ENDC}")
            for task in tasks:
                print(f"  - {task}")
            print()

    # Q3. Which topics appear most in exams?
    def most_frequent_exam_topics(self):
        self.print_header("Past Exam Frequency Analysis")
        self.print_progress("Scanning previous question paper data")
        
        all_freqs = []
        for subject, freqs in self.questions_data.items():
            for topic, count in freqs.items():
                all_freqs.append((subject, topic, count))
                
        all_freqs.sort(key=lambda x: x[2], reverse=True)
        
        print(f"\n{Colors.BOLD}{'Subject':<10} | {'Topic':<30} | {'Appearances'}{Colors.ENDC}")
        print("-" * 60)
        for subject, topic, count in all_freqs[:8]:
            print(f"{subject:<10} | {topic:<30} | {Colors.WARNING}{count}{Colors.ENDC}")

    # Q4. Create flashcards for DBMS
    def create_flashcards(self, subject="DBMS"):
        self.print_header(f"Flashcard Generator for {subject}")
        self.print_progress("Synthesizing key concepts into flashcards")
        print()
        
        topics = self.syllabus_data['subjects'].get(subject, [])
        if not topics:
            print(f"{Colors.FAIL}Subject {subject} not found.{Colors.ENDC}")
            return
            
        for i, t in enumerate(topics[:3]):
            topic_name = t['topic']
            print(f"{Colors.BOLD}Flashcard {i+1}:{Colors.ENDC}")
            print(f"  {Colors.OKCYAN}[Q]{Colors.ENDC} Define the core concepts and applications of {topic_name}.")
            print(f"  {Colors.OKGREEN}[A]{Colors.ENDC} (AI Generated Model Answer for {topic_name}...)\n")

    # Q5. What is my estimated study time for each subject?
    def estimate_study_time(self):
        self.print_header("Estimated Study Time Breakdown")
        self.print_progress("Calculating required time based on topic depth")
        print()
        
        for subject, topics in self.syllabus_data['subjects'].items():
            total_hours = sum(t['difficulty'] * 2.5 for t in topics)
            
            bar_len = int(total_hours / 4)
            bar = '#' * bar_len
            
            print(f"{Colors.BOLD}{subject:<22}{Colors.ENDC} : {total_hours:>4.1f} hrs |{Colors.OKBLUE}{bar}{Colors.ENDC}|")

    def run_demo(self):
        print(f"\n{Colors.HEADER}{Colors.BOLD}*** StudyPilot AI - Interactive Demo ***{Colors.ENDC}")
        print("Initializing heuristic-based education models...\n")
        
        self.get_highest_priority_topics()
        self.generate_study_plan()
        self.most_frequent_exam_topics()
        self.create_flashcards("DBMS")
        self.estimate_study_time()
        
        print(f"\n{Colors.OKGREEN}{Colors.BOLD}*** Demo Completed Successfully ***{Colors.ENDC}\n")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--demo', action='store_true', help="Run demo mode")
    args = parser.parse_args()

    app = StudyPilotAI('sample_syllabus.json', 'sample_questions.json')
    app.run_demo()
