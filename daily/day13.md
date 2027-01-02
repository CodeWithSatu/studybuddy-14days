# Day 13 – Building Your First AI Agent with n8n

## Overview

On Day 13 of the 14 Days of AI Agents Challenge, I built an AI Agent workflow for StudyBuddy using n8n.

## What I Built

Created an AI Agent workflow using:
- **Chat Trigger** – Receives messages from the user.
- **Groq Chat Model** – Powers the AI Agent.
- **Simple Memory** – Remembers previous conversations.
- **Wikipedia Tool** – Retrieves factual information.
- **Calculator Tool** – Performs mathematical calculations.

## System Instructions

Configured StudyBuddy to:
- Use Wikipedia for background facts and dates.
- Use Calculator for arithmetic.
- Provide beginner-friendly explanations under 150 words.
- End every explanation with a check-your-understanding question.
- Remember the student's study topic and conversation context.
- Automatically select the appropriate tool.

## Testing Results

| Test | Expected Behaviour | Result |
|---|---|---|
| Study topic message | Introduce the topic | Passed |
| Transformer paper question | Retrieve information using Wikipedia | Passed |
| 512 × 512 calculation | Calculate 262,144 cells | Passed |
| Previous topic question | Recall attention mechanisms | Passed |

## Key Learnings

- Understood how AI Agents work in n8n.
- Learned how to connect an LLM with external tools.
- Explored conversational memory using Simple Memory.
- Understood how an AI Agent selects tools based on user queries.
- Observed the difference between a fixed workflow and an AI Agent that can choose its next action.

## Workflow File

`n8n/day13-studybuddy-agent.json`

## Conclusion

Successfully built and tested a StudyBuddy AI Agent that can answer questions, perform calculations, and remember conversation context using n8n.