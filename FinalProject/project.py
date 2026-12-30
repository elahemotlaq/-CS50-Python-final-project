import random

# ANSI COLORS
RESET = "\033[0m"
PURPLE = "\033[95m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
WHITE = "\033[97m"
BLUE = "\033[94m"

def main():
    results=[]
    j=0

    questions = {
        1: "Which planet has the most moons in our Solar System?",
        2: "What is the capital city of Australia?",
        3: "Which animal has three hearts?",
        4: "Who painted the Mona Lisa?",
        5: "What is the largest ocean on Earth?",
        6: "Which country invented paper?",
        7: "What is the hardest natural substance on Earth?",
        8: "Which planet is known as the Red Planet?",
        9: "How many bones does an adult human typically have?",
        10: "Which is the smallest country in the world?",
        11: "What is the chemical symbol for gold?",
        12: "Which bird is famous for being able to fly backwards?",
        13: "In which country are the Pyramids of Giza located?",
        14: "What is the largest mammal in the world?",
        15: "Which gas do plants absorb from the atmosphere?",
        16: "Who wrote the novel 1984?",
        17: "What is the fastest land animal?",
        18: "Which instrument has 88 keys?",
        19: "What is the currency of Japan?",
        20: "Which planet is famous for its prominent rings?"
    }

    options = {
        1: [
            "A: Jupiter",
            "B: Saturn",
            "C: Neptune",
            "D: Uranus"
        ],
        2: [
            "A: Sydney",
            "B: Melbourne",
            "C: Canberra",
            "D: Perth"
        ],
        3: [
            "A: Dolphin",
            "B: Octopus",
            "C: Shark",
            "D: Turtle"
        ],
        4: [
            "A: Vincent van Gogh",
            "B: Pablo Picasso",
            "C: Leonardo da Vinci",
            "D: Michelangelo"
        ],
        5: [
            "A: Atlantic Ocean",
            "B: Indian Ocean",
            "C: Arctic Ocean",
            "D: Pacific Ocean"
        ],
        6: [
            "A: Egypt",
            "B: China",
            "C: Greece",
            "D: India"
        ],
        7: [
            "A: Quartz",
            "B: Diamond",
            "C: Ruby",
            "D: Sapphire"
        ],
        8: [
            "A: Venus",
            "B: Mars",
            "C: Mercury",
            "D: Jupiter"
        ],
        9: [
            "A: 186",
            "B: 196",
            "C: 206",
            "D: 216"
        ],
        10: [
            "A: Monaco",
            "B: San Marino",
            "C: Liechtenstein",
            "D: Vatican City"
        ],
        11: [
            "A: Ag",
            "B: Au",
            "C: Fe",
            "D: Hg"
        ],
        12: [
            "A: Eagle",
            "B: Penguin",
            "C: Hummingbird",
            "D: Falcon"
        ],
        13: [
            "A: Mexico",
            "B: Peru",
            "C: Egypt",
            "D: Iraq"
        ],
        14: [
            "A: African Elephant",
            "B: Blue Whale",
            "C: Giraffe",
            "D: Great White Shark"
        ],
        15: [
            "A: Oxygen",
            "B: Nitrogen",
            "C: Carbon Dioxide",
            "D: Hydrogen"
        ],
        16: [
            "A: Aldous Huxley",
            "B: George Orwell",
            "C: Ernest Hemingway",
            "D: Ray Bradbury"
        ],
        17: [
            "A: Lion",
            "B: Horse",
            "C: Cheetah",
            "D: Leopard"
        ],
        18: [
            "A: Guitar",
            "B: Violin",
            "C: Piano",
            "D: Harp"
        ],
        19: [
            "A: Yuan",
            "B: Won",
            "C: Yen",
            "D: Ringgit"
        ],
        20: [
            "A: Mars",
            "B: Saturn",
            "C: Venus",
            "D: Neptune"
        ]
    }

    correct_answers = {
        "Which planet has the most moons in our Solar System?": "B",
        "What is the capital city of Australia?": "C",
        "Which animal has three hearts?": "B",
        "Who painted the Mona Lisa?": "C",
        "What is the largest ocean on Earth?": "D",
        "Which country invented paper?": "B",
        "What is the hardest natural substance on Earth?": "B",
        "Which planet is known as the Red Planet?": "B",
        "How many bones does an adult human typically have?": "C",
        "Which is the smallest country in the world?": "D",
        "What is the chemical symbol for gold?": "B",
        "Which bird is famous for being able to fly backwards?": "C",
        "In which country are the Pyramids of Giza located?": "C",
        "What is the largest mammal in the world?": "B",
        "Which gas do plants absorb from the atmosphere?": "C",
        "Who wrote the novel 1984?": "B",
        "What is the fastest land animal?": "C",
        "Which instrument has 88 keys?": "C",
        "What is the currency of Japan?": "C",
        "Which planet is famous for its prominent rings?": "B"
    }
    print("""
        \033[95m
        ██████╗ ██╗   ██╗██╗███████╗
        ██╔═══██╗██║   ██║██║╚══███╔╝
        ██║   ██║██║   ██║██║  ███╔╝
        ██║▄▄ ██║██║   ██║██║ ███╔╝
        ╚██████╔╝╚██████╔╝██║███████╗
        ╚══▀▀═╝  ╚═════╝ ╚═╝╚══════╝
        \033[0m
        \033[96m
            +--------------------------------+
            |        QUIZ SYSTEM v1.0        |
            +--------------------------------+
        \033[0m
        \033[93m
            >> THE APPLICATION HAS 5 QUESTIONS
            >> CHOOSE A, B, C OR D
            >> TEST YOUR KNOWLEDGE!
        \033[0m
        \033[95m
            +--------------------------------+
            |       GOOD LUCK, PLAYER!       |
            +--------------------------------+
        \033[0m
        """)
    
    for i in random.sample(range(1, 21), 5):
        j+=1
        user_answer = get_answer(questions.get(i), options.get(i) , j)
        results.append({
        "question": questions[i],
        "question_id": i,
        "user_answer": user_answer
        })
        #print("=*45")
    

    score, final_results = check_answer(results, correct_answers, options) 

    print(f"{GREEN}=========================================================")
    print(f"{GREEN}||" +f"{RED}       =======> FINAL RESULTS ARE HERE <=======      "+f"{GREEN}||")
    print(f"{GREEN}=========================================================")
    for result in final_results:
        print(f"{CYAN}=========================================================")
        print(f"{WHITE}Question: {result['question']}")
        print(f"{PURPLE} Your answer: {result['user_answer']}")
        print(f"{GREEN} Correct answer: {result['correct_answer']}")
        print(f"{YELLOW} Result: {'Correct' if result['is_correct'] else 'Incorrect'}")
    
    score = calculate_score(score)

    print(f"""{GREEN}
    ╔══════════════════════════════════════╗
    ║                                      ║
    ║           QUIZ COMPLETED!            ║
    ║                                      ║
    ╠══════════════════════════════════════╣
    ║                                      ║
    ║          YOUR FINAL SCORE            ║
    ║                                      ║
    ║                {score}/10                ║
    ║                                      ║
    ╚══════════════════════════════════════╝
    """.format(score=score))

    print(f"{RESET} \n ***Thank you for playing the Quiz System! Goodbye!*** \n")
       



def get_answer(questions, option , j):
    

    print(f"\n{PURPLE}" + f"=================> Question number {j} : <=================")
    print(f"{WHITE}  {questions}")

    #print(f"{CYAN}  >> {option}")
    for item in option:
        print(f"{YELLOW}  |  {item:<44}|")

    user_answer=input(f"{GREEN} Enter your answer: ").strip().capitalize()

    return user_answer
   


def check_answer(results, correct_answers, options):
    score=0
    final_results = []   

    for result in results:
        user_answer=result["user_answer"]
        question=result["question"]
        #print(f"THE QUESTION IS EQUAL TO : {question}")
        #print(f"THE ANSWER IS EQUAL TO : {user_answer}")
        correct_letter = correct_answers[question]
        correct_answer = next(
        option for option in options[result["question_id"]]
        if option.startswith(correct_letter + ":")
        )
        is_correct = user_answer == correct_letter

        if is_correct:
            score += 1

        final_results.append({
            "question": question,
            "user_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct
        })


    return score, final_results 



def calculate_score(score):
    #print(f"YOUR SCORE IS: {score}") 

    final_score=(score/5)*10
    return final_score

    
    


if __name__ == "__main__":
    main()