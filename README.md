# Multiple-Choice Quiz System

A Python quiz program that asks multiple-choice questions, checks each answer and calculates the participant's score. Group project for our Python course.

## Problem Statement
Develop a simple quiz program that asks multiple-choice questions and calculates the participant's score.

## Requirements Checklist
- [x] Multiple-choice questions with four options each
- [x] Questions displayed one at a time
- [x] Participant's option accepted and validated
- [x] Each response compared with the correct answer
- [x] Marks awarded for correct answers (+4)
- [x] Optional negative marking for wrong answers (-1)
- [x] Correct answer shown after each question
- [x] Final score and percentage calculated
- [x] Result message based on the score
- [x] Option to attempt the quiz again

## Features
- 5 computer science questions
- Accepts answers in small or capital letters
- Asks again if the input is invalid
- Shows all responses at the end
- Shows the count of correct and incorrect answers

## Requirements to Run
- Python 3.6 or later
- No extra libraries
- No data files (questions are stored in the code)

## How to Run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```
python Quiz.py
```

## How to Play
1. Type `Y` to turn on negative marking, or `N` to keep it off.
2. Answer each question with `A`, `B`, `C` or `D`.
3. Check your summary and result.
4. Type `Y` to play again, or `N` to exit.

## Result Messages
| Percentage | Message |
|---|---|
| 80 and above | Excellent! |
| 50 to below 80 | Good job! |
| Below 50 | Needs improvement. |

## Challenges and Solutions
| Challenge | Solution |
|---|---|
| Invalid input | Loop until A, B, C or D is entered |
| Small letters and extra spaces | `strip()` and `upper()` |
| Negative percentage | `max()` keeps it at 0 or above |
| Showing answers at the end | Responses saved in a list |

## Output
<img width="1076" height="1578" alt="WhatsApp Image 2026-12-12 at 9 12 10 PM" src="https://github.com/user-attachments/assets/e3b19008-6f11-4ce7-9b94-7bf4700335c8" />



## Team Members
- Sudip Musib(155)
- Sudipto Saha (156)
- Subhajit Mondal (150)
