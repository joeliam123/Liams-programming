
import streamlit as st
import random

st.set_page_config(
    page_title="My Profile & Calculator",
    page_icon="👤",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 20%, rgba(255, 0, 128, 0.38), transparent 30%),
        radial-gradient(circle at 85% 15%, rgba(0, 200, 255, 0.38), transparent 30%),
        radial-gradient(circle at 80% 85%, rgba(130, 0, 255, 0.38), transparent 32%),
        radial-gradient(circle at 15% 85%, rgba(0, 255, 170, 0.28), transparent 30%),
        linear-gradient(120deg, #12002f, #001b45, #26003d, #003b3b);
    background-size: 180% 180%;
    animation: gradientMove 12s ease infinite;
    min-height: 100vh;
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    25% { background-position: 50% 100%; }
    50% { background-position: 100% 50%; }
    75% { background-position: 50% 0%; }
    100% { background-position: 0% 50%; }
}

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    background:
        radial-gradient(circle at 20% 30%, rgba(255,255,255,0.10) 0 2px, transparent 3px),
        radial-gradient(circle at 70% 70%, rgba(255,255,255,0.08) 0 2px, transparent 3px);
    background-size: 180px 180px, 240px 240px;
    animation: particles 18s linear infinite;
    z-index: 0;
}

@keyframes particles {
    from { transform: translateY(0); }
    to { transform: translateY(-180px); }
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
    position: relative;
    z-index: 1;
    color: white;
}

h1, h2, h3 {
    text-shadow: 0 3px 15px rgba(0,0,0,0.25);
}

.calc-title {
    text-align: center;
    font-size: 28px;
    font-weight: 700;
    margin: 8px 0 14px 0;
    color: white;
    text-shadow: 0 0 18px rgba(0, 220, 255, 0.65);
}

.calc-display {
    background: rgba(10, 10, 20, 0.88);
    color: white;
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 24px;
    padding: 20px 18px;
    min-height: 105px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    overflow: hidden;
    margin: 0 auto 14px auto;
    max-width: 430px;
    box-shadow:
        0 12px 35px rgba(0,0,0,0.35),
        0 0 25px rgba(0,200,255,0.15);
}

.calc-expression {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 18px;
    color: #b8c5d9;
    min-height: 25px;
    overflow-wrap: anywhere;
    text-align: right;
}

.calc-result {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: clamp(38px, 10vw, 58px);
    font-weight: 300;
    line-height: 1.05;
    overflow-wrap: anywhere;
    text-align: right;
}

.calculator-grid {
    display: grid !important;
    grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
    gap: 8px !important;
    width: min(430px, 100%) !important;
    margin: 0 auto !important;
}

.calculator-grid > div {
    min-width: 0 !important;
    width: 100% !important;
}

.calculator-grid button {
    width: 100% !important;
    min-height: 62px !important;
    height: 62px !important;
    border-radius: 50% !important;
    font-size: 23px !important;
    padding: 0 !important;
    transition:
        transform 0.15s ease,
        box-shadow 0.15s ease,
        filter 0.15s ease !important;
}

.calculator-grid button:hover {
    transform: translateY(-3px) scale(1.04);
    filter: brightness(1.18);
    box-shadow: 0 8px 20px rgba(0,0,0,0.25);
}

@media (max-width: 600px) {
    .block-container {
        padding: 1rem 0.7rem 2rem 0.7rem;
    }

    .calc-title {
        font-size: 25px;
    }

    .calc-display {
        border-radius: 22px;
        padding: 18px 15px;
        margin-bottom: 10px;
        min-height: 95px;
    }

    .calculator-grid {
        grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
        gap: 6px !important;
    }

    .calculator-grid button {
        min-height: 58px !important;
        height: 58px !important;
        font-size: 21px !important;
    }
}

body, p, label, .stMarkdown, .stText, .stCaption,
.stTextInput label, .stNumberInput label, .stSelectbox label,
.stRadio label, [data-testid="stWidgetLabel"] {
    color: white !important;
}

h1, h2, h3, h4, h5, h6 {
    color: white !important;
}

[data-testid="stButton"] button,
[data-testid="stButton"] button p {
    color: white !important;
}

[data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 7px !important;
}

[data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
    min-width: 0 !important;
    flex: 1 1 0 !important;
}

[data-testid="stButton"] > button {
    background: #202030 !important;
    background-color: #202030 !important;
    border: 1px solid rgba(255,255,255,0.35) !important;
    color: #ffffff !important;
    border-radius: 50% !important;
    min-height: 58px !important;
    height: 58px !important;
    font-size: 22px !important;
    font-weight: 700 !important;
    opacity: 1 !important;
    box-shadow: none !important;
}

[data-testid="stButton"] > button *,
[data-testid="stButton"] > button p,
[data-testid="stButton"] > button div,
[data-testid="stButton"] > button span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
    visibility: visible !important;
}

@media (max-width: 640px) {
    [data-testid="stButton"] > button {
        min-height: 52px !important;
        height: 52px !important;
        font-size: 19px !important;
    }
}
</style>
""", unsafe_allow_html=True)

st.title("👋 My Profile")
st.write("Fill in your information and create your personalized profile!")

name = st.text_input("👤 What is your name?")
age = st.number_input(
    "🎂 How old are you?",
    min_value=1,
    max_value=100,
    value=18,
    step=1
)
school = st.text_input("🏫 What school do you go to?")
subject = st.text_input("📚 What is your favorite subject?")
hobby = st.text_input("🎨 What is your favorite hobby?")

if st.button("✨ Create My Profile", key="profile"):
    if name and school and subject and hobby:
        st.success("Profile created successfully!")
        st.subheader(f"🌟 Hello, {name}!")
        st.markdown(f"""
### About Me

👋 My name is **{name}**.

🎂 I am **{age} years old**.

🏫 I go to **{school}**.

📚 My favorite subject is **{subject}**.

🎨 I enjoy **{hobby}**.
""")
        st.balloons()
    else:
        st.warning("⚠️ Please fill in all the fields!")

st.divider()

st.markdown('<div class="calc-title">🧮 Calculator</div>', unsafe_allow_html=True)

if "display" not in st.session_state:
    st.session_state.display = "0"

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "first_number" not in st.session_state:
    st.session_state.first_number = None

if "operator" not in st.session_state:
    st.session_state.operator = None

if "new_number" not in st.session_state:
    st.session_state.new_number = True


def format_number(number):
    if number is None:
        return ""
    if float(number).is_integer():
        return str(int(number))
    return str(round(number, 10))


def press_number(number):
    if st.session_state.display == "Error":
        st.session_state.display = "0"
        st.session_state.expression = ""

    if st.session_state.new_number:
        st.session_state.display = str(number)
        st.session_state.new_number = False
    else:
        if st.session_state.display == "0":
            st.session_state.display = str(number)
        else:
            st.session_state.display += str(number)

    if st.session_state.operator:
        st.session_state.expression = (
            f"{format_number(st.session_state.first_number)} "
            f"{st.session_state.operator} "
            f"{st.session_state.display}"
        )
    else:
        st.session_state.expression = st.session_state.display

    st.rerun()


def press_operator(operator):
    if st.session_state.display == "Error":
        return

    st.session_state.first_number = float(st.session_state.display)
    st.session_state.operator = operator
    st.session_state.expression = (
        f"{format_number(st.session_state.first_number)} {operator}"
    )
    st.session_state.new_number = True
    st.rerun()


def press_equals():
    if (
        st.session_state.first_number is None
        or st.session_state.operator is None
    ):
        return

    first = st.session_state.first_number
    second = float(st.session_state.display)
    operator = st.session_state.operator

    if operator == "+":
        result = first + second
    elif operator == "-":
        result = first - second
    elif operator == "×":
        result = first * second
    elif operator == "÷":
        if second == 0:
            st.session_state.display = "Error"
            st.session_state.expression = "Cannot divide by zero"
            st.session_state.first_number = None
            st.session_state.operator = None
            st.session_state.new_number = True
            st.rerun()
            return
        result = first / second
    else:
        return

    expression = (
        f"{format_number(first)} {operator} {format_number(second)}"
    )

    st.session_state.display = format_number(result)
    st.session_state.expression = expression
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = True
    st.rerun()


def press_clear():
    st.session_state.display = "0"
    st.session_state.expression = ""
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = True
    st.rerun()


st.markdown(
    f"""
    <div class="calc-display">
        <div class="calc-expression">{st.session_state.expression}</div>
        <div class="calc-result">{st.session_state.display}</div>
    </div>
    """,
    unsafe_allow_html=True
)


def calc_button(label, key, action, column):
    with column:
        if st.button(label, key=key, use_container_width=True):
            action()


calculator_rows = [
    [
        ("7", "seven", lambda: press_number(7)),
        ("8", "eight", lambda: press_number(8)),
        ("9", "nine", lambda: press_number(9)),
        ("÷", "divide", lambda: press_operator("÷"))
    ],
    [
        ("4", "four", lambda: press_number(4)),
        ("5", "five", lambda: press_number(5)),
        ("6", "six", lambda: press_number(6)),
        ("×", "multiply", lambda: press_operator("×"))
    ],
    [
        ("1", "one", lambda: press_number(1)),
        ("2", "two", lambda: press_number(2)),
        ("3", "three", lambda: press_number(3)),
        ("-", "minus", lambda: press_operator("-"))
    ],
    [
        ("0", "zero", lambda: press_number(0)),
        ("C", "clear", press_clear),
        ("=", "equals", press_equals),
        ("+", "plus", lambda: press_operator("+"))
    ]
]

for row in calculator_rows:
    columns = st.columns(4, gap="small")
    for index, (label, key, action) in enumerate(row):
        calc_button(label, key, action, columns[index])


st.divider()

st.header("📊 Grade Calculator")

subject_count = st.number_input(
    "📚 How many subjects?",
    min_value=1,
    max_value=20,
    value=3,
    step=1,
    key="subject_count"
)

st.write(f"Enter your grades for {subject_count} subject(s):")

subjects = []

for i in range(int(subject_count)):
    col1, col2 = st.columns([2, 1])

    with col1:
        subject_name = st.text_input(
            f"Subject {i + 1}",
            value=f"Subject {i + 1}",
            key=f"grade_subject_{i}"
        )

    with col2:
        grade = st.number_input(
            f"Grade {i + 1}",
            min_value=0,
            max_value=100,
            value=0,
            step=1,
            key=f"grade_value_{i}"
        )

    subjects.append((subject_name, grade))


if st.button("🧮 Calculate Grades", key="calculate_grades"):

    grades = [grade for _, grade in subjects]
    average = sum(grades) / len(grades)

    if average >= 90:
        letter, gpa, remark = "A", 4.0, "Excellent! Keep up the great work! 🌟"
    elif average >= 80:
        letter, gpa, remark = "B", 3.0, "Very good work! Keep improving! 👍"
    elif average >= 70:
        letter, gpa, remark = "C", 2.0, "Good effort! There is room to improve. 📚"
    elif average >= 60:
        letter, gpa, remark = "D", 1.0, "You passed, but keep working harder. 💪"
    else:
        letter, gpa, remark = "F", 0.0, "Keep practicing and don't give up! 🔥"

    st.success("Grades calculated successfully!")
    st.metric("Average", f"{average:.2f}%")
    st.metric("Letter Grade", letter)
    st.metric("GPA", f"{gpa:.1f}")
    st.info(f"💬 Remark: {remark}")

    st.subheader("📋 Subject Results")

    for subject_name, grade in subjects:
        if grade >= 90:
            subject_letter = "A"
        elif grade >= 80:
            subject_letter = "B"
        elif grade >= 70:
            subject_letter = "C"
        elif grade >= 60:
            subject_letter = "D"
        else:
            subject_letter = "F"

        st.write(f"**{subject_name}** — {grade:.0f}% ({subject_letter})")


st.header("🧠 Quiz Master")

if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


number_of_questions = st.number_input(
    "How many questions do you want?",
    min_value=1,
    max_value=20,
    value=5,
    step=1,
    key="quiz_number"
)


if st.button("📝 Create Quiz", key="create_quiz"):

    st.session_state.quiz_questions = []

    for i in range(int(number_of_questions)):
        st.session_state.quiz_questions.append({
            "question": "",
            "options": ["", "", "", ""],
            "correct": 0
        })

    st.session_state.quiz_started = False
    st.session_state.quiz_submitted = False
    st.rerun()


if st.session_state.quiz_questions and not st.session_state.quiz_started:

    st.subheader("✏️ Create Your Questions")

    for i in range(len(st.session_state.quiz_questions)):

        st.markdown(f"### Question {i + 1}")

        st.session_state.quiz_questions[i]["question"] = st.text_input(
            "Question",
            key=f"question_{i}"
        )

        for j in range(4):
            st.session_state.quiz_questions[i]["options"][j] = st.text_input(
                f"Option {chr(65 + j)}",
                key=f"option_{i}_{j}"
            )

        st.session_state.quiz_questions[i]["correct"] = st.selectbox(
            "Correct Answer",
            [0, 1, 2, 3],
            format_func=lambda x: f"Option {chr(65 + x)}",
            key=f"correct_{i}"
        )

        st.divider()

    if st.button(
        "▶️ Start Quiz",
        key="start_quiz",
        use_container_width=True
    ):

        valid = True

        for q in st.session_state.quiz_questions:
            if not q["question"].strip():
                valid = False

            for option in q["options"]:
                if not option.strip():
                    valid = False

        if valid:
            st.session_state.quiz_started = True
            st.session_state.quiz_submitted = False
            st.rerun()
        else:
            st.warning(
                "⚠️ Please fill in every question and all four answer choices!"
            )


if st.session_state.quiz_questions and st.session_state.quiz_started:

    st.subheader("🎯 Take the Quiz")

    answers = []

    for i, q in enumerate(st.session_state.quiz_questions):

        st.markdown(f"### Question {i + 1}")
        st.write(q["question"])

        answer = st.radio(
            "Choose your answer",
            q["options"],
            key=f"take_quiz_{i}"
        )

        answers.append(answer)

    if st.button(
        "✅ Submit Quiz",
        key="submit_quiz",
        use_container_width=True
    ):

        score = 0

        for i, q in enumerate(st.session_state.quiz_questions):
            correct_answer = q["options"][q["correct"]]

            if answers[i] == correct_answer:
                score += 1

        st.session_state.quiz_score = score
        st.session_state.quiz_submitted = True

    if st.session_state.quiz_submitted:

        total = len(st.session_state.quiz_questions)

        st.success(
            f"🎉 Your Score: {st.session_state.quiz_score}/{total}"
        )

        percentage = (
            st.session_state.quiz_score / total
        ) * 100

        st.metric("Percentage", f"{percentage:.1f}%")

        if percentage == 100:
            st.balloons()
            st.success("🌟 Perfect Score! Excellent work!")
        elif percentage >= 80:
            st.success("👏 Great job!")
        elif percentage >= 60:
            st.info("👍 Good effort! Keep practicing!")
        else:
            st.warning("📚 Keep studying and try again!")


if st.button(
    "🔄 Create New Quiz",
    key="new_quiz",
    use_container_width=True
):
    st.session_state.quiz_questions = []
    st.session_state.quiz_started = False
    st.session_state.quiz_submitted = False
    st.rerun()


st.divider()

st.header("🎮 Number Guessing Game")

st.write(
    "Choose your difficulty and try to guess the number "
    "the computer has randomly selected!"
)

if "secret_number" not in st.session_state:
    st.session_state.secret_number = None

if "guess_attempts" not in st.session_state:
    st.session_state.guess_attempts = 0

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "game_started" not in st.session_state:
    st.session_state.game_started = False

if "game_won" not in st.session_state:
    st.session_state.game_won = False

if "game_feedback" not in st.session_state:
    st.session_state.game_feedback = ""


levels = {
    "Level 1 - Easy (1-10)": 10,
    "Level 2 - Normal (1-50)": 50,
    "Level 3 - Hard (1-100)": 100,
    "Level 4 - Extreme (1-500)": 500
}

difficulty = st.selectbox(
    "🏆 Choose Difficulty",
    list(levels.keys()),
    key="guess_difficulty"
)

selected_max = levels[difficulty]

max_attempts = st.number_input(
    "🎯 How many guesses do you want?",
    min_value=1,
    max_value=100,
    value=5,
    step=1,
    key="max_guess_attempts"
)


if st.button("🚀 Start Game", use_container_width=True):

    st.session_state.secret_number = random.randint(1, selected_max)
    st.session_state.game_max_number = selected_max
    st.session_state.game_max_attempts = int(max_attempts)
    st.session_state.guess_attempts = 0
    st.session_state.game_over = False
    st.session_state.game_started = True
    st.session_state.game_won = False
    st.session_state.game_feedback = ""

    st.rerun()


if st.session_state.game_started and not st.session_state.game_over:

    game_max = st.session_state.game_max_number
    game_limit = st.session_state.game_max_attempts

    st.info(f"Guess a number between 1 and {game_max}!")

    remaining = game_limit - st.session_state.guess_attempts

    st.write(f"❤️ Attempts remaining: {remaining}")
    st.progress(remaining / game_limit)

    guess = st.number_input(
        "Enter your guess",
        min_value=1,
        max_value=game_max,
        step=1,
        key=f"current_guess_{game_max}"
    )

    if st.button("🔍 Check Guess", use_container_width=True):

        st.session_state.guess_attempts += 1

        if guess < st.session_state.secret_number:

            st.session_state.game_feedback = (
                "📈 Too low! Guess a higher number."
            )

        elif guess > st.session_state.secret_number:

            st.session_state.game_feedback = (
                "📉 Too high! Guess a lower number."
            )

        else:

            st.session_state.game_over = True
            st.session_state.game_won = True
            st.session_state.game_feedback = (
                "🎉 Congratulations! You guessed correctly!"
            )

        if (
            not st.session_state.game_over
            and st.session_state.guess_attempts >= game_limit
        ):

            st.session_state.game_over = True
            st.session_state.game_won = False
            st.session_state.game_feedback = (
                "❌ Game Over! You ran out of guesses."
            )

        st.rerun()

    if st.session_state.game_feedback:
        st.info(st.session_state.game_feedback)


if st.session_state.game_over:

    if st.session_state.game_won:
        st.success(st.session_state.game_feedback)
        st.balloons()
    else:
        st.error(st.session_state.game_feedback)

    st.write(
        f"🔢 The secret number was: "
        f"**{st.session_state.secret_number}**"
    )

    st.write(
        f"🎯 Total guesses: "
        f"{st.session_state.guess_attempts}"
    )

    if st.button("🔄 Play Again", use_container_width=True):

        st.session_state.game_started = False
        st.session_state.game_over = False
        st.session_state.secret_number = None
        st.session_state.guess_attempts = 0
        st.session_state.game_won = False
        st.session_state.game_feedback = ""

        st.rerun()

# =========================================================
# TO-DO LIST
# Everything above this line is kept from the original file.
# =========================================================

st.divider()
st.header("📝 To-Do List")
st.write("Add tasks, tick them off when finished, and track your progress.")

if "todo_tasks" not in st.session_state:
    st.session_state.todo_tasks = []

if "todo_next_id" not in st.session_state:
    st.session_state.todo_next_id = 1

with st.form("add_todo_form", clear_on_submit=True):
    new_task = st.text_input(
        "What do you need to do?",
        placeholder="e.g. Finish science homework"
    )
    add_task_clicked = st.form_submit_button(
        "➕ Add Task",
        use_container_width=True
    )

if add_task_clicked:
    if new_task.strip():
        st.session_state.todo_tasks.append({
            "id": st.session_state.todo_next_id,
            "task": new_task.strip(),
            "done": False
        })
        st.session_state.todo_next_id += 1
        st.rerun()
    else:
        st.warning("Please type a task before adding it.")

todo_tasks = st.session_state.todo_tasks

if todo_tasks:
    st.subheader("Your Tasks")

    # Read the checkbox's current value first, then calculate progress.
    # This makes the progress bar update immediately when a task is checked.
    for task in todo_tasks:
        task_col, delete_col = st.columns([5, 1])

        checkbox_key = f"todo_checkbox_{task['id']}"

        with task_col:
            if checkbox_key not in st.session_state:
                st.session_state[checkbox_key] = bool(task.get("done", False))

            checked = st.checkbox(
                task["task"],
                key=checkbox_key
            )
            task["done"] = checked

        with delete_col:
            if st.button("🗑️", key=f"delete_todo_{task['id']}", help="Remove this task"):
                st.session_state.todo_tasks = [
                    existing_task
                    for existing_task in st.session_state.todo_tasks
                    if existing_task["id"] != task["id"]
                ]
                st.session_state.pop(checkbox_key, None)
                st.rerun()

else:
    st.info("You don't have any tasks yet. Add your first task above!")

# Calculate the totals AFTER the checkboxes have updated their values.
todo_total = len(todo_tasks)
todo_completed = sum(1 for task in todo_tasks if task.get("done", False))
todo_remaining = todo_total - todo_completed
todo_progress = todo_completed / todo_total if todo_total > 0 else 0.0

todo_col1, todo_col2, todo_col3 = st.columns(3)
todo_col1.metric("Total Tasks", todo_total)
todo_col2.metric("Completed", todo_completed)
todo_col3.metric("Remaining", todo_remaining)

st.progress(todo_progress)
st.caption(
    f"{todo_completed} of {todo_total} tasks completed "
    f"({todo_progress:.0%})."
)

if todo_total > 0 and todo_completed == todo_total:
    st.success("🎉 All tasks completed. Great job!")

if todo_tasks:
    todo_action_col1, todo_action_col2 = st.columns(2)

    with todo_action_col1:
        if st.button(
            "🧹 Clear Completed",
            key="clear_completed_todos",
            use_container_width=True
        ):
            completed_ids = [
                task["id"] for task in todo_tasks if task.get("done", False)
            ]
            st.session_state.todo_tasks = [
                task for task in todo_tasks if not task.get("done", False)
            ]
            for task_id in completed_ids:
                st.session_state.pop(f"todo_checkbox_{task_id}", None)
            st.rerun()

    with todo_action_col2:
        if st.button(
            "🗑️ Clear All Tasks",
            key="clear_all_todos",
            use_container_width=True
        ):
            for task in todo_tasks:
                st.session_state.pop(f"todo_checkbox_{task['id']}", None)
            st.session_state.todo_tasks = []
            st.rerun()


# =========================================================
# STUDENT MONEY MANAGER
# =========================================================

st.divider()
st.header("💰 Student Money Manager")
st.write("Keep track of your allowance, expenses, and remaining balance.")

import pandas as pd
from io import BytesIO

if "money_transactions" not in st.session_state:
    st.session_state.money_transactions = []

transactions = st.session_state.money_transactions

total_allowance = sum(
    float(transaction["Amount"])
    for transaction in transactions
    if transaction["Type"] == "Allowance"
)
total_expenses = sum(
    float(transaction["Amount"])
    for transaction in transactions
    if transaction["Type"] == "Expense"
)
remaining_balance = total_allowance - total_expenses

money_col1, money_col2, money_col3 = st.columns(3)
money_col1.metric("💵 Total Allowance", f"Rp {total_allowance:,.0f}")
money_col2.metric("🛍️ Total Expenses", f"Rp {total_expenses:,.0f}")
money_col3.metric("💳 Remaining Balance", f"Rp {remaining_balance:,.0f}")

if total_allowance > 0:
    balance_progress = max(0.0, min(1.0, remaining_balance / total_allowance))
    st.progress(balance_progress)
    st.caption(f"{balance_progress:.0%} of your allowance remains.")
else:
    st.progress(0.0)
    st.caption("Add an allowance to start tracking your money.")

if remaining_balance < 0:
    st.warning("Your expenses are higher than your recorded allowance.")

st.subheader("➕ Record a Transaction")
allowance_tab, expense_tab = st.tabs(["💵 Add Allowance", "🛍️ Add Expense"])

with allowance_tab:
    with st.form("student_add_allowance_form", clear_on_submit=True):
        allowance_source = st.text_input(
            "Where did the money come from?",
            placeholder="e.g. Weekly allowance, parents, birthday gift"
        )
        allowance_amount = st.number_input(
            "Amount (Rp)",
            min_value=0,
            value=0,
            step=1000,
            key="student_allowance_amount"
        )
        allowance_date = st.date_input(
            "Date received",
            key="student_allowance_date"
        )
        save_allowance = st.form_submit_button(
            "➕ Save Allowance",
            use_container_width=True
        )

    if save_allowance:
        if not allowance_source.strip():
            st.warning("Please enter where the money came from.")
        elif allowance_amount <= 0:
            st.warning("Enter an amount greater than zero.")
        else:
            st.session_state.money_transactions.append({
                "Date": allowance_date.strftime("%Y-%m-%d"),
                "Type": "Allowance",
                "Source / Spent On": allowance_source.strip(),
                "Amount": float(allowance_amount),
                "Category": "-"
            })
            st.success("Allowance recorded!")
            st.rerun()

with expense_tab:
    with st.form("student_add_expense_form", clear_on_submit=True):
        expense_spent_on = st.text_input(
            "What was the money spent on?",
            placeholder="e.g. Lunch, bus fare, school supplies"
        )
        expense_amount = st.number_input(
            "Amount (Rp)",
            min_value=0,
            value=0,
            step=1000,
            key="student_expense_amount"
        )
        expense_date = st.date_input(
            "Date spent",
            key="student_expense_date"
        )
        expense_category = st.selectbox(
            "Category",
            [
                "Food",
                "Transport",
                "School",
                "Shopping",
                "Entertainment",
                "Health",
                "Other"
            ],
            key="student_expense_category"
        )
        save_expense = st.form_submit_button(
            "➖ Save Expense",
            use_container_width=True
        )

    if save_expense:
        if not expense_spent_on.strip():
            st.warning("Please enter what the money was spent on.")
        elif expense_amount <= 0:
            st.warning("Enter an amount greater than zero.")
        else:
            st.session_state.money_transactions.append({
                "Date": expense_date.strftime("%Y-%m-%d"),
                "Type": "Expense",
                "Source / Spent On": expense_spent_on.strip(),
                "Amount": float(expense_amount),
                "Category": expense_category
            })
            st.success("Expense recorded!")
            st.rerun()

st.subheader("📋 Transaction History")

# Build the transaction table. The Excel download remains available even
# before the first transaction, so the user can download an empty template.
history_rows = []
for transaction in st.session_state.money_transactions:
    history_rows.append({
        "Date": transaction.get("Date", ""),
        "Type": transaction.get("Type", ""),
        "Money Came From / Spent On": transaction.get(
            "Source / Spent On",
            transaction.get("Details", "")
        ),
        "Amount (Rp)": float(transaction.get("Amount", 0)),
        "Category": transaction.get("Category", "-")
    })

history_columns = [
    "No.",
    "Date",
    "Type",
    "Money Came From / Spent On",
    "Amount (Rp)",
    "Category"
]
history_df = pd.DataFrame(history_rows, columns=history_columns)

if not history_df.empty:
    history_df["No."] = range(1, len(history_df) + 1)
    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No transactions recorded yet. Add an allowance or expense above.")

# Create an actual .xlsx workbook containing the transaction history
# and a separate summary sheet.
excel_file = BytesIO()
with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
    history_df.to_excel(writer, index=False, sheet_name="Transactions")

    summary_df = pd.DataFrame({
        "Item": ["Total Allowance", "Total Expenses", "Remaining Balance"],
        "Amount (Rp)": [total_allowance, total_expenses, remaining_balance]
    })
    summary_df.to_excel(writer, index=False, sheet_name="Summary")

st.markdown("### 📥 Download Transaction History")
st.write(
    "Save your transaction history as an Excel workbook (.xlsx). "
    "You can open the downloaded file later in Microsoft Excel."
)

st.download_button(
    label="⬇️ Download Transaction History (Excel)",
    data=excel_file.getvalue(),
    file_name="student_money_transactions.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True,
    key="download_student_transactions_excel"
)

st.caption(
    "After downloading, open your Downloads folder and double-click "
    "student_money_transactions.xlsx to open it in Excel."
)

if st.session_state.money_transactions:
    if st.button(
        "🗑️ Clear Transaction History",
        key="clear_student_transactions"
    ):
        st.session_state.money_transactions = []
        st.rerun()
