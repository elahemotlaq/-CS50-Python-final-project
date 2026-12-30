from project import check_answer, calculate_score, get_answer
import pytest


def test_check_answer():
    results = [
        {
            "question": "What is the chemical symbol for gold?",
            "question_id": 11,
            "user_answer": "B"
        },
        {
            "question": "What is the capital city of Australia?",
            "question_id": 2,
            "user_answer": "A"
        }
    ]

    correct_answers = {
        "What is the chemical symbol for gold?": "B",
        "What is the capital city of Australia?": "C"
    }

    options = {
        11: ["A: Ag", "B: Au", "C: Fe", "D: Hg"],
        2: ["A: Sydney", "B: Melbourne", "C: Canberra", "D: Perth"]
    }

    score, final_results = check_answer(results, correct_answers, options)

    assert score == 1
    assert final_results[0]["correct_answer"] == "B: Au"
    assert final_results[0]["is_correct"] is True

    assert final_results[1]["correct_answer"] == "C: Canberra"
    assert final_results[1]["is_correct"] is False


def test_calculate_score():
    assert calculate_score(0) == 0
    assert calculate_score(1) == 2
    assert calculate_score(3) == 6
    assert calculate_score(5) == 10


def test_check_answer_invalid():
    results = [
        {
            "question": "What is the chemical symbol for gold?",
            "question_id": 11,
            "user_answer": "X"
        },
        {
            "question": "What is the capital city of Australia?",
            "question_id": 2,
            "user_answer": ""
        }
    ]

    correct_answers = {
        "What is the chemical symbol for gold?": "B",
        "What is the capital city of Australia?": "C"
    }

    options = {
        11: ["A: Ag", "B: Au", "C: Fe", "D: Hg"],
        2: ["A: Sydney", "B: Melbourne", "C: Canberra", "D: Perth"]
    }

    score, final_results = check_answer(results, correct_answers, options)

    assert score == 0
    assert final_results[0]["is_correct"] is False
    assert final_results[1]["is_correct"] is False
    assert final_results[0]["correct_answer"] == "B: Au"


