# YOUR PROJECT TITLE
#### Video Demo: https://youtu.be/Yt2SNSe_2do 
#### Description:
# Quiz Application

#### CS50P – Final Project

## Description

Quiz Application is a command-line general knowledge quiz built with Python.

The application randomly selects 5 questions from a database of 20 questions. Each question has four multiple-choice options (A, B, C, and D). Users enter their answers, and the application evaluates them after all questions have been completed.

At the end of the quiz, users receive their final score out of 10, along with a detailed review of their answers.

## Features

- 20 general knowledge questions.
- Random selection of 5 questions per quiz.
- Four multiple-choice options for each question.
- Case-insensitive answer input.
- Answer validation.
- Final score calculated out of 10.
- Detailed results showing:
  - Each question.
  - User's selected answer.
  - Correct answer.
  - Whether the answer was correct or incorrect.

## Requirements

- Python 3.10 or higher
- pytest (for running tests)

## Installation

Clone the repository:


```bash
git clone https://github.com/elahemotlaq/-CS50-Python-final-project.git
```

Navigate to the project directory:

```bash
cd FinalProject
```

Install pytest:

```bash
pip install pytest
```

## Usage

Run the application:

```bash
python project.py
```

Answer each question by entering A, B, C, or D.

After completing all five questions, the application displays your final score and a review of your answers.

## Running Tests

Run the unit tests using:

```bash
pytest test_project.py -v
```

## Project Structure

```text
FinalProject/
│
├── project.py
├── test_project.py
└── README.md
```

## Author

Elahe Motlagh

## Course

CS50's Introduction to Programming with Python (CS50P)



Algorythm:

```
START

    Set score = 0
    Set results = empty list

    FOR each question in questions:

        Display question
        Display options

        Get user answer
        Normalize user answer

        Check if answer is correct

        IF answer is correct:
            Increase score

        Save question, user_answer,
        correct_answer and is_correct in results

    END FOR

    Calculate final score out of 10

    Display final score

    Display incorrect answers and their correct answers

END
```