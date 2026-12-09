Title: Klow Studio: Build Workflows by Connecting Boxes
Date: 2026-11-10
Category: Automation
Tags: klow-studio, workflow-automation, low-code, n8n, ai-agent, telegram, mongodb, vercel
Summary: Klow Studio is a low-code workflow builder, comparable to n8n, where you connect triggers and steps on a canvas. This post covers its triggers, nodes, built-in AI agents, credential handling, real-world examples and how to get started.

Most small businesses run on repeated tasks: totalling yesterday's sales, sending a daily report, checking two lists against each other, posting updates. Klow Studio is a low-code workflow builder for these jobs. You place steps on a canvas, connect them, and the workflow runs on its own when a message, a schedule or a web request arrives.

Klow Studio works like n8n. It runs in the browser, keeps its data in MongoDB, and is deployed on Vercel.

## How a workflow is built

Every workflow starts with a **trigger** and continues with **steps**. Each step can use the output of earlier steps by writing `{{body.<step>.<field>}}`, for example `{{body.read_excel.rows}}`.

Click the **+** on the canvas or on any connection to add a step. The editor has three tabs:

- **Build**: design the workflow.
- **Activity**: every run, with the inputs and outputs of each step.
- **Monitor**: an overview of runs.

## Triggers

- **Manual Trigger**: run it with the Run button, with your own inputs (text, number, date, file, yes/no, email).
- **Schedule Trigger**: once at a date and time, every N minutes or hours, or daily at a time, in your timezone.
- **Webhook**: run when an HTTP request arrives, and reply with a **Respond to Webhook** step.
- **Telegram Trigger**: run when someone messages your Telegram bot.
- **Execute Workflow Trigger**: run when another workflow calls this one.

## Nodes

**Flow**

- Continue If, Wait, Loop Until, For Each
- Stop and Error, No Operation
- Execute Workflow (call another workflow and use its result)

**Data**

- Edit Fields, Code (safe expressions), Filter
- Merge, Sort, Limit, Remove Duplicates
- Aggregate, Split Out, Summarize (like a pivot table)
- Compare Datasets (what is only in A, only in B, the same, or changed)
- Date & Time, Crypto (hash, base64, UUID), HMAC
- HTML / XML / Markdown conversion

**Files**

- Read Excel (.xlsx and .csv, from an upload, a URL or an earlier step)
- Extract from File (CSV, Excel, JSON, PDF, text)
- Convert to File (CSV, Excel, JSON, text, HTML table)

**Connect**

- HTTP Request, GraphQL
- Web scraping and link extraction
- MongoDB (find, insert, update, delete)

**Apps and messaging**

- Telegram (23 actions: send text, photos and documents, edit messages, answer buttons, and more)
- LinkedIn (create and delete posts)
- Brave Search (web and news search)
- Send Email (SMTP), Slack, Discord

## AI built in

The **AI Agent** step answers questions, writes text and calls tools. You attach:

- a **Chat Model**: Gemini, OpenAI, Groq, Ollama or llama.cpp,
- optional **Memory**, so it remembers the conversation,
- **Tools**: HTTP, web page reader, calculator, data analysis, MongoDB, Brave Search, or another workflow.

Any step can **cache** its result for a period you choose. Asking the same question again with the same data reuses the last answer, so it costs no AI tokens.

**Text to Workflow** builds a workflow from a plain-language description. Write "every morning, search AI news and send me 5 headlines on Telegram", and it places the nodes, connects them, and lists what you still need to fill in.

## Credentials stay safe

API keys, bot tokens and passwords are entered once under **Settings → Credentials**. They are encrypted with AES-256-GCM before they are stored, and the app never shows a saved secret again, only its last 4 characters. Workflows refer to a credential by name, so a secret never sits inside a workflow.

## What people build with it

### Fuel station daily report on Telegram

The station's Excel workbook has one tab per shift. Send `/report` to the bot and it finds the latest date, adds up the day and night shifts, and replies in under a second:

```text
Report for 07/12/2026

1. Daily sales: ₹1,57,250.37
2. Petrol: 857.46 L
3. Diesel: 624.96 L
4. Cash: ₹75,950
5. UPI: ₹52,307.09
```

`/report 01/12/2026` gives any earlier day. No AI is involved, so the numbers are exact.

### Salon sales assistant

The owner keeps sales in Google Sheets. In Telegram, `report` gives yesterday's customers, average sale and top service. Questions like "which stylist earned most this week?" are answered by an AI Agent that calculates from the sheet instead of guessing.

### Daily AI news

A Telegram command searches Brave News on several topics and sends a short summary of five stories.

### Customer list reconciliation

Compare Datasets matches the customer list from two systems by ID and lists who is missing and which fields changed.

### Signed receipts API

A webhook receives an order, creates a receipt ID, timestamps it, signs it with HMAC, and returns the signed receipt as JSON.

## Getting started

1. Sign in and click **New workflow**.
2. Pick a trigger, for example Manual Trigger.
3. Click **+** and add your first step.
4. Fill in its settings. Use the dynamic content picker to insert outputs from earlier steps.
5. Click **Run** and open **Activity** to see what each step did.
6. When it works, click **Publish** and switch it to **Active**, so scheduled, webhook and Telegram runs start.

Start small: one trigger, one or two steps, and a Telegram message at the end. Add steps once that works.
