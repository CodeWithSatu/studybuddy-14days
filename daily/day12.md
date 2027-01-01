# Day 12 – Introduction to n8n

## Overview

On Day 12 of the 14 Days of AI Agents Challenge, I explored n8n, a visual workflow automation platform that allows us to connect applications, APIs and AI models without writing extensive boilerplate code.

After building AI chains and Retrieval-Augmented Generation (RAG) pipelines using Python and LangChain, I explored how similar AI workflows can be created visually using nodes in n8n.

## 1. What is n8n?

n8n is a node-based workflow automation platform used to connect different applications, APIs and AI services. It allows users to design workflows visually by connecting nodes.

It supports both traditional automation and AI-powered workflows.

## 2. Triggers and Action Nodes

**Triggers** start a workflow when a particular event or condition occurs.

Examples:
- Manual Trigger
- Schedule Trigger
- Webhook Trigger
- Chat Trigger

**Action Nodes** perform specific operations after a workflow starts.

Examples:
- HTTP Request
- Edit Fields
- IF
- Switch
- Merge

In my workflow, I used a Manual Trigger to start the execution.

## 3. How Data Moves Between Nodes

n8n passes data between nodes as JSON items. Each item contains structured information that the next node can access.

In my workflow, the HTTP Request node fetched a Wikipedia summary about Transformer architecture. The resulting JSON data was passed to the Edit Fields node and then to the Basic LLM Chain.

## 4. Understanding Expressions

Expressions allow us to access and manipulate data dynamically from previous nodes.

Examples:

- `{{ $json.title }}` – Retrieves the title field.
- `{{ $json.extract }}` – Retrieves the Wikipedia explanation.
- `{{ $json.extract.slice(0, 3000) }}` – Extracts the first 3000 characters of the explanation.

I used expressions in the Edit Fields node and Basic LLM Chain to pass the Wikipedia content dynamically.

## 5. Credentials

Credentials allow n8n to securely store authentication details such as API keys.

For this workflow, I configured Groq credentials to connect the Groq Chat Model with the Basic LLM Chain instead of directly placing the API key inside the prompt.

## 6. Workflow Implementation

I built a four-node AI workflow:

1. **Manual Trigger:** Starts the workflow manually.
2. **HTTP Request:** Fetches the Transformer architecture summary from the Wikipedia API.
3. **Edit Fields:** Extracts the title and explanation using expressions.
4. **Basic LLM Chain:** Sends the extracted information to the Groq Chat Model and generates three concise revision points.

**AI Model:** `openai/gpt-oss-20b` through Groq.

## 7. Execution Result

The workflow executed successfully, and StudyBuddy generated three revision points:

- Transformers convert inputs into tokens and embed each token into a vector.
- Multi-head self-attention allows tokens to interact and identifies important signals.
- Positional encodings or causal masking help the model understand token order.

All four main workflow nodes and the connected Groq Chat Model executed successfully.

## 8. Python LangChain vs n8n

In Python, I previously built prompt chains using LangChain components and code. In n8n, I created a similar AI pipeline visually by connecting nodes and configuring their parameters.

Both approaches can build AI-powered workflows, but n8n makes the workflow structure easier to visualize and connect with external applications.

## Key Learnings

- Understood the difference between trigger and action nodes.
- Learned how JSON items move between workflow nodes.
- Practised using expressions to access and transform data.
- Learned how to configure API credentials securely.
- Built and executed my first AI-powered workflow using n8n.

**Day 12 Status:** Completed – First n8n AI workflow successfully executed.