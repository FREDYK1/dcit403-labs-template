# Lab 1, Step 3: PEAS analysis of the Campus Info Bot

## Scenario

New students keep asking the department the same questions: where offices are,
when they open, and who to contact for what. The **Campus Info Bot** answers
these questions in a terminal, using only a small block of facts it is given.

## PEAS table

| PEAS | Campus Info Bot |
|---|---|
| **Performance** | Correct answers drawn only from the facts given; says "I don't know" and points to the department office when the facts do not cover a question; never claims to register, book or change anything; short, polite replies. |
| **Environment** | A student typing questions in a terminal chat; a fixed block of fictional office facts (locations, opening hours, contacts); the conversation history of the current session. |
| **Actuators** | Send a text reply. (That is all — it cannot register students, send email, or change any record.) |
| **Sensors** | The student's typed messages this session; the facts block it is loaded with at startup. |

## Environment classification (six properties)

| Property | Classification | One-line justification |
|---|---|---|
| Observable | **Partially observable** | It sees the typed messages but not the student's real records, intentions or circumstances, so it must ask or say it is unsure. |
| Deterministic / stochastic | **Stochastic** | Students phrase questions in unpredictable ways, and the model's own output is not perfectly repeatable even at temperature 0. |
| Episodic / sequential | **Sequential** | Earlier turns matter: a follow-up like "and when does it open?" only makes sense given the office named in a previous turn. |
| Static / dynamic | **Static (within a chat)** | The facts do not change while the student is talking; a new facts file is loaded only between sessions. |
| Discrete / continuous | **Discrete** | Interaction is a sequence of discrete text turns, not a continuous signal. |
| Single-agent / multi-agent | **Single-agent** (effectively) | Normally just one student and the bot; no other agent competes or cooperates during the chat. |
