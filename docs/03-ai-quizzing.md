---
title: AI Quizzing
summary: How to use an AI chat tool as a patient quiz partner, with prompts that ask for uncertainty instead of invented citations.
---

# AI Quizzing

An AI chat tool can be a good quiz partner. It is available at odd hours, it never gets bored, and it can explain the same idea five different ways. It can also be confidently wrong. This chapter shows you how to get the useful part and catch the wrong part.

## What AI is good at

- Turning your own notes into practice questions.
- Asking you one question at a time and waiting for your answer.
- Explaining a concept in simpler language.
- Comparing your answer to a reference answer and pointing out the gap.
- Generating scenarios for a code lookup drill.
- Helping you make flashcards from a topic list.
- Acting as a patient tutor when you are embarrassed to ask a coworker the same question again.

## What AI is bad at

- Knowing which code edition your state adopted.
- Knowing local amendments.
- Remembering the exact text of a section.
- Giving reliable section numbers and table numbers.
- Knowing the current exam vendor's rules.
- Replacing hands-on practice, a code book, or an instructor.
- Keeping your private information private if you paste it into a cloud tool.

Treat every factual claim as a draft until you verify it.

## Privacy and ethics before you start

- **Do not paste personal data.** No names, addresses, employee numbers, customer information, medical details, or exam registration numbers.
- **Do not paste leaked exam questions.** Many question banks prohibit reproduction. Memorizing leaked questions is unethical and can get your certification revoked.
- **Do not paste large sections of copyrighted code books** into a cloud tool unless you have the right to do so. Summarize the concept instead.
- **Check your employer's policy.** Some workplaces prohibit pasting work documents into outside AI tools.
- **Prefer a local AI tool for sensitive study notes.** A local model running on your own computer keeps the text on your machine. It may be less capable, but it is private.
- **Turn off chat history if you can.** Use temporary chats or a local model when you want the conversation to disappear.

You can learn almost everything you need without pasting sensitive text. Describe the concept in your own words.

## The quiz loop

Use the same loop for every AI session:

1. **Set the scope.** Tell the AI the trade, the topic, and the source you are studying.
2. **Ask for one question at a time.** Do not let it dump twenty questions and answers at once.
3. **Answer without looking.** Say your answer out loud or type it.
4. **Ask for feedback.** Request the correct answer, the reason, and a citation to check.
5. **Verify the citation.** Open your official source and confirm the section, table, or definition.
6. **Log the result.** Add the missed question to your error log.

The AI is the practice partner. The code book is the referee.

## Prompt templates

Copy these prompts and replace the bracketed fields with your own details. Keep the brackets so you remember what to fill in.

### 1. Generate questions from your notes

```text
You are helping me study for a [TRADE] licensing exam.
My adopted code or manual is [TITLE AND EDITION].
Here are my notes on [TOPIC]:

[paste your own summary, not copyrighted text]

Write 8 practice questions at beginner level.
Use a mix of definition, scenario, and calculation questions.
Do not invent section numbers. If a question depends on a code rule,
say "verify in the adopted code" instead of giving a citation.
Give the answer and a one-sentence explanation after each question.
```

### 2. One question at a time

```text
Act as a patient quiz coach for a [TRADE] exam.
Topic: [TOPIC].
Ask me one question at a time. Wait for my answer before continuing.
After each answer, tell me:
1. whether I am correct,
2. what I missed,
3. one follow-up question to check understanding.
Do not give me the next question until I answer.
```

### 3. Explain a wrong answer

```text
I answered this practice question incorrectly.
Question: [QUESTION]
My answer: [YOUR ANSWER]
Correct answer from my source: [ANSWER]
My source citation: [SECTION OR PAGE]

Explain the concept in plain language.
Point out the specific mistake I made.
Give me one similar question to try.
Do not add a new code citation unless you mark it clearly as unverified.
```

### 4. Socratic tutor

```text
Be a Socratic tutor for [TOPIC].
Do not give me the answer immediately.
Ask me short questions that lead me to the concept.
If I get stuck, give a hint, not the full answer.
After I explain it correctly, summarize it in three sentences.
```

### 5. Code lookup coach

```text
I am practicing code-book lookup for a [TRADE] exam.
Give me a realistic lookup prompt, such as a keyword, a scenario,
or a question that would require the index or a table.
Do not tell me the answer or the section number.
Start a timer and wait for me to report what I found.
Then ask me to state the citation and read the surrounding text.
Finally, tell me what a careful searcher should check next.
```

### 6. Flashcard generator

```text
Turn this topic list into flashcards for a beginner [TRADE] exam.
Topic list: [LIST]

Rules:
- One fact per card.
- Use my own words, not code-book wording.
- Add a source tag on each card, such as "NEC Article 250" or "state manual, section 2".
- If you are unsure of a source tag, write "verify source" instead.
- Return a table with Front, Back, and Source columns.
```

### 7. Scenario practice

```text
Give me five scenario questions for [TRADE] at beginner level.
Each scenario should require me to decide what to look up, not just recall a fact.
Do not include the answer yet. Wait for my attempt.
Then give feedback and tell me which official source I should check.
```

### 8. Study plan adjuster

```text
I have [NUMBER] weeks until my [TRADE] exam.
I can study about [NUMBER] minutes on workdays and [NUMBER] minutes on days off.
My weakest topics are [LIST].
My strongest topics are [LIST].
Build a weekly plan that uses short sessions, retrieval practice, and one practice test every two weeks.
Do not schedule more than three new topics per week.
```

## Make the AI show its uncertainty

Add one of these lines to any prompt:

- "If you are not sure, say 'I am not sure' instead of guessing."
- "Mark each answer as high, medium, or low confidence, and explain why."
- "Separate what you know from what you are inferring."
- "Do not invent section numbers. If you do not know the citation, say so."
- "Ask me for the source text before answering a code-specific question."

The AI will still make mistakes, but these instructions make the mistakes easier to spot.

## A twenty-minute AI quiz session

Here is a complete session you can run tonight.

1. **Pick one topic** from your now list (1 minute).
2. **Paste the one-question-at-a-time prompt** with your trade and topic (1 minute).
3. **Answer five questions** without looking at your book (8 minutes).
4. **Review each answer** and write down the misses (5 minutes).
5. **Verify the two most important claims** in your official source (4 minutes).
6. **Add cards or error-log entries** for the misses (1 minute).

That is a full study session. You do not need a two-hour chat.

## Common failure modes and fixes

| Failure | What it looks like | Fix |
| --- | --- | --- |
| Invented citation | A section number that does not exist or does not match | Ask for no citations, then find the rule yourself |
| Outdated rule | An answer from an older edition | State your edition and verify in the current book |
| Overgeneralization | "Always" or "never" without exceptions | Ask for exceptions and check the code language |
| Wrong units | A calculation that mixes inches and feet | Write units in every step and recheck |
| Confident guessing | A polished answer with no uncertainty | Ask for confidence level and source |
| Too easy | Questions you can answer instantly | Ask for scenario and application questions |
| Too broad | A wall of text instead of a quiz | Ask for one question at a time |

## Keep an AI session log

Write one line after each AI session:

```text
Date | Topic | Questions | Correct | Verified? | Next step
```

Example:

```text
Nov 26 | Box fill | 6 | 4 | 2 citations checked, 1 corrected | Practice 5 more box-fill problems
```

The log helps you see whether AI study is actually improving your retrieval or just filling time.

## When to stop using AI for a topic

Switch to your code book, instructor, or a hands-on example when:

- The AI gives different answers to the same question.
- You cannot find the rule in your official source.
- The topic involves safety, legal requirements, or a local amendment.
- You are using AI to avoid the discomfort of retrieval. Retrieval is the point.

## Chapter checklist

- [ ] I know what not to paste into a cloud AI tool.
- [ ] I saved at least three prompt templates.
- [ ] I ran one twenty-minute AI quiz session.
- [ ] I verified every citation I plan to rely on.
- [ ] I started an AI session log.

Next: make cards that stick in [Flashcards](04-flashcards.md).
