"""
Homework Assignment (Algorithms): Creating a class schedule using greedy algorithm (set cover problem)

Conditions:
- Need to assign minimum number of teachers to cover all subjects.
- At each step, choose the teacher who covers the maximum number of uncovered subjects.
- If there are multiple such candidates, choose the youngest by age.
"""

from dataclasses import dataclass, field
from typing import Set, List, Optional


# Teacher class definition
@dataclass(order=True)
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str] = field(default_factory=set)
    # Field for storing assigned subjects in the formed schedule
    assigned_subjects: Set[str] = field(default_factory=set, compare=False)

    def __repr__(self) -> str:
        return (f"Teacher({self.first_name} {self.last_name}, {self.age}, "
                f"{self.email}, can={sorted(self.can_teach_subjects)})")


def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> Optional[List[Teacher]]:
    """
    Creates a class schedule by assigning teachers to subjects using greedy strategy.
    
    Returns a list of SELECTED teachers (with filled assigned_subjects field) or None,
    if it's impossible to cover all subjects.
    """
    remaining = set(subjects)  # subjects that still need to be covered
    # Clear previous assignments (in case of repeated call)
    for t in teachers:
        t.assigned_subjects.clear()

    selected: List[Teacher] = []

    while remaining:
        # Find teacher who covers maximum number of uncovered subjects
        best_teacher = None
        best_covers: Set[str] = set()

        for t in teachers:
            covers = t.can_teach_subjects & remaining
            if not covers:
                continue

            if (best_teacher is None or
                len(covers) > len(best_covers) or
                (len(covers) == len(best_covers) and t.age < best_teacher.age)):
                best_teacher = t
                best_covers = covers

        if best_teacher is None:
            # None of the teachers can cover any of the remaining subjects
            return None

        # Assign subjects to the selected teacher
        best_teacher.assigned_subjects |= best_covers
        selected.append(best_teacher)
        # Mark these subjects as covered
        remaining -= best_covers

        # To avoid duplicating the same teacher, remove them from further consideration
        teachers = [t for t in teachers if t is not best_teacher]

    return selected


def _demo_data():
    """Returns test data from the problem statement."""
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]
    return subjects, teachers


if __name__ == '__main__':
    # Data from the problem statement
    subjects, teachers = _demo_data()

    # Call the schedule creation function
    schedule = create_schedule(set(subjects), list(teachers))

    # Output the schedule
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
