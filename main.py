# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name}"


def create_schedule(subjects, teachers):
    # спочатку перевіряємо, чи можна покрити всі предмети
    all_teachable_subjects = set()
    for teacher in teachers:
        all_teachable_subjects.update(
        teacher.can_teach_subjects
    )
    if not subjects <= all_teachable_subjects:
        return None
    
    # Предмети, які ще не покриті + Список викладачів у розкладі
    uncovered_subjects = subjects.copy()
    selected_teachers = []

    while uncovered_subjects:
        best_teacher = None
        covered_subjects = set()

        # Шукаємо найкращого викладача
        for teacher in teachers:
            current_subjects = teacher.can_teach_subjects & uncovered_subjects
            if not current_subjects:
                continue

            # Вибір викладача:
            # 1. Хто покриває більше предметів
            # 2. Якщо однаково — молодший за віком
            if (
                best_teacher is None
                or len(current_subjects) > len(covered_subjects)
                or (
                    len(current_subjects) == len(covered_subjects)
                    and teacher.age < best_teacher.age
                )
            ):
                best_teacher = teacher
                covered_subjects = current_subjects

        if best_teacher is None:
            return None

        best_teacher.assigned_subjects = covered_subjects

        # Додаємо викладача до розкладу
        selected_teachers.append(best_teacher)
        # Видаляємо покриті предмети
        uncovered_subjects -= covered_subjects
        # Видаляємо викладача зі списку доступних
        teachers.remove(best_teacher)

    return selected_teachers


if __name__ == '__main__':
    subjects = {
        'Математика',
        'Фізика',
        'Хімія',
        'Інформатика',
        'Біологія',
        "Географія"
    }
    teachers = [
        Teacher(
            'Олександр',
            'Іваненко',
            45,
            'o.ivanenko@example.com',
            {'Математика', 'Фізика'}
        ),

        Teacher(
            'Марія',
            'Петренко',
            38,
            'm.petrenko@example.com',
            {'Хімія'}
        ),

        Teacher(
            'Сергій',
            'Коваленко',
            50,
            's.kovalenko@example.com',
            {'Інформатика', 'Математика'}
        ),

        Teacher(
            'Наталія',
            'Шевченко',
            29,
            'n.shevchenko@example.com',
            {'Біологія', 'Хімія'}
        ),

        Teacher(
            'Дмитро',
            'Бондаренко',
            35,
            'd.bondarenko@example.com',
            {'Фізика', 'Інформатика'}
        ),

        Teacher(
            'Олена',
            'Гриценко',
            42,
            'o.grytsenko@example.com',
            {'Біологія'}
        )
    ]

    schedule = create_schedule(subjects, teachers)
    print (schedule)

    if schedule:
        print("Розклад занять:\n")

        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, "
                f"{teacher.age} років, "
                f"email: {teacher.email}"
            )

            print(
                f"   Викладає предмети: "
                f"{', '.join(teacher.assigned_subjects)}\n"
            )

    else:
        print("Неможливо покрити всі предмети наявними викладачами.")