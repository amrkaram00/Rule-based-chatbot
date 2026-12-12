# University Chatbot

A simple rule-based chatbot in Python that answers common university questions for new students, current students and graduates.

## Files

| File | What it does |
|---|---|
| `intents_data.py` | The 30 questions and answers the bot knows |
| `chatbot.py` | The chatbot |
| `test_chatbot.py` | The tests |

## How to Run

You only need Python. There is nothing to install.

```bash
python chatbot.py
```

To run the tests:

```bash
python -m unittest test_chatbot.py
```

## How to Use

- Choose your status: New, Current or Graduate
- Type your question, for example: `how do I register courses?`
- The bot replies with an answer and a confidence score

## Commands

| Command | What it does |
|---|---|
| `history` | Shows your recent questions |
| `role new` / `role current` / `role graduate` | Changes your status |
| `eval` | Tests the bot's accuracy |
| `exit` | Closes the chat |

## How It Works

- The bot looks for keywords in your message
- It picks the topic with the most matching keywords
- Topics for your own status get extra points
- It can handle small spelling mistakes
- If it finds no match, it suggests topics you can ask about

## Topics

| Status | Topics |
|---|---|
| New students | Admission, documents, fees, majors, housing, start dates, transfer |
| Current students | Registration, add/drop, exams, GPA, attendance, internship, lost ID |
| Graduates | Clearance, certificate, transcript, postgraduate study, careers |
| General | Greetings, help, office location |
