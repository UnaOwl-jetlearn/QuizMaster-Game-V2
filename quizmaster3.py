import pgzrun

WIDTH = 800
HEIGHT = 650

moving_box = Rect(0, 0, 800, 100)

question_file_name = "12th_class&13th_class/questions2.txt"

questions = []
question = []
score = 0

# Answer Boxes
answer_box1 = Rect(50, 220, 250, 80)
answer_box2 = Rect(320, 220, 250, 80)
answer_box3 = Rect(50, 350, 250, 80)
answer_box4 = Rect(320, 350, 250, 80)

answer_boxes = [answer_box1, answer_box2, answer_box3, answer_box4]

question_box = Rect(50, 90, 530, 80)
skip_box = Rect(600, 230, 120, 200)

def draw():
    screen.fill("blue")

    # Moving banner
    screen.draw.filled_rect(moving_box, "lightblue")
    screen.draw.textbox("Welcome to the QuizMaster!!! Good Luck!!", moving_box, color="black")

    # Question
    screen.draw.filled_rect(question_box, "lightblue")
    screen.draw.textbox(question[0], question_box, color="black")

    # Answers
    for box in answer_boxes:
        screen.draw.filled_rect(box, "orange")

    index = 1
    for box in answer_boxes:
        screen.draw.textbox(question[index], box, color="black")
        index += 1

    # Score
    screen.draw.filled_rect(Rect((600, 90), (120, 120)), "blue")
    screen.draw.text("Score:\n" + str(score), (615, 110), color="white")

    # Skip
    screen.draw.filled_rect(skip_box, "orange")
    screen.draw.textbox("Skip", skip_box, color="black")

def on_mouse_down(pos):
    global score, question

    correct_answer = int(question[5])  

    index = 1
    for box in answer_boxes:
        if box.collidepoint(pos):
            if index == correct_answer:
                score += 1
            question = read_next_question()
            break
        index += 1

    if skip_box.collidepoint(pos):
        question = read_next_question()

def update():
    moving_box.x -= 2
    if moving_box.right < 0:
        moving_box.left = WIDTH

def read_question_file():
    with open(question_file_name, "r") as file:
        for line in file:
            questions.append(line.strip().split(","))

def read_next_question():
    if len(questions) > 0:
        return questions.pop(0)
    else:
        return ["Quiz Over!", "", "", "", "", ""]

read_question_file()
question = read_next_question()

pgzrun.go()