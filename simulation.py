from typing import List, Dict, Any
import time
from agents import StudentAgent, TeacherAgent

STUDENTS = [
    StudentAgent("Alice", "Analytical and logical", "Advanced"),
    StudentAgent("Bob", "Creative but easily distracted", "Intermediate"),
    StudentAgent("Charlie", "Risk-averse, hesitates before answering", "Beginner"),
    StudentAgent("Diana", "Leadership-oriented, takes charge", "Advanced"),
    StudentAgent("Ethan", "Detail-focused, asks clarifying questions", "Intermediate")
]

class SimulationOrchestrator:
    def __init__(self, scenario: str):
        self.teacher = TeacherAgent(scenario)
        self.students = STUDENTS
        self.transcript: List[Dict[str, str]] = []
        
    def add_turn(self, author: str, role: str, content: str):
        self.transcript.append({"author": author, "role": role, "content": content})

    def safe_generate(self, agent, label: str) -> str:
        try:
            return agent.generate_response(self.transcript)
        except Exception as e:
            # Return a placeholder so simulation continues even if one call fails
            return f"[{label} response unavailable: {type(e).__name__}]"

    def run_simulation(self) -> List[Dict[str, str]]:
        # Phase 1
        self.add_turn("Teacher", "Teacher", self.safe_generate(self.teacher, "Teacher"))
        time.sleep(1)

        # Round 1
        for student in self.students:
            self.add_turn(student.name, "Student", self.safe_generate(student, student.name))
            time.sleep(1)

        # Phase 2
        self.add_turn("Teacher", "Teacher", self.safe_generate(self.teacher, "Teacher"))
        time.sleep(1)

        # Round 2
        for student in self.students:
            self.add_turn(student.name, "Student", self.safe_generate(student, student.name))
            time.sleep(1)

        # Phase 3
        diana = next(s for s in self.students if s.name == "Diana")
        self.add_turn("Diana", "Student", self.safe_generate(diana, "Diana"))
        time.sleep(1)

        alice = next(s for s in self.students if s.name == "Alice")
        self.add_turn("Alice", "Student", self.safe_generate(alice, "Alice"))

        return self.transcript