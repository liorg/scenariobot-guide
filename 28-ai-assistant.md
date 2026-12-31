---
id: 28-ai-assistant
title: The AI assistant — ask, and build scenarios with it
label: AI assistant
terms: ["assistant", "ai assistant", "wizard"]
screen:
  - screen-assistant
  - screen-assistant-designer
url: /phones
keywords:
  - AI
  - AI assistant
  - assistant
  - chat with the assistant
  - ask a question
  - ask AI
  - AI button
  - AI icon
  - AI is grey
  - AI is off
  - AI inactive
  - is the AI on
  - assistant is not answering
  - search this page
  - search this page only
  - show me where
  - build a scenario with AI
  - build with AI
  - create a scenario with AI
  - scenario wizard
  - continue a scenario with AI
  - continue from the last step
  - update scenario
  - export the scenario from the assistant
  - new chat
  - stop the answer
  - resize the assistant
  - assistant dark mode
  - close the assistant
  - wrong answer
  - what does the AI see
related:
  - 05-scenarios
  - 06-components
  - 14-settings
  - 16-troubleshooting
actions:
  - id: open-assistant
    description: Show the AI button that opens the assistant
    screen: screen-assistant
    target: ai-badge
    type: highlight
  - id: ask-this-page
    description: Show how to search this page only
    screen: screen-assistant
    target: ast-page-only
    type: highlight
  - id: build-scenario-with-ai
    description: Show where to build a new scenario with AI
    screen: screen-scenarios
    target: sc-ai-new
    type: navigate-highlight
  - id: continue-scenario-with-ai
    description: Show where to continue a scenario with AI
    screen: screen-scenarios
    target: sc-0-ai
    type: navigate-highlight
  - id: update-scenario-from-assistant
    description: Show the button that puts the assistant's steps on the canvas
    screen: screen-assistant-designer
    target: ast-update
    type: highlight
  - id: export-scenario-from-assistant
    description: Show the assistant's Export to JSON button
    screen: screen-assistant-designer
    target: ast-export
    type: highlight
---
# 28. The AI assistant

**What it is:** a chat inside the product. It answers questions about how to do
something in ScenarioBot, shows you where on the screen, and builds a scenario
with you by asking one short question at a time.

**How to get there:** the **AI** button in the top bar — a square frame with
*AI* in it, where a triangle is the A, and a dot over a line is the i. It is also
on a phone's own screen, on every row of the **Scenarios** tab, and on the
designer's ribbon.

**URL:** none of its own. It opens beside whatever screen you are on, and stays
open as you move between screens.

## Opening the assistant, and what the button shows

| The AI button | What it means |
|---|---|
| in colour, with a green dot | the AI is on — click to open or close the chat |
| grey | the AI is off right now — see [When the AI button is grey](#when-the-ai-button-is-grey) |

![The AI assistant beside the page](img/screen-assistant.svg)

| # | What it is |
|---|---|
| **1** | The AI button — opens and closes the assistant |
| **2** | The edge — drag it to make the assistant wider or narrower |
| **3** | Light or dark, for the assistant only |
| **4** | Close. The conversation is kept |
| **5** | The answer, written as it is generated |
| **6** | **Show where** — takes you to the screen and marks the button |
| **7** | **Search this page only** |
| **8** | **New chat** — clears the conversation |

On a computer the assistant is a panel of its own at the side, and the page
makes room for it. On a phone it covers the page; close it, or press a *Show
where* button, to get back.

## Asking a question

Type a question the way you would ask a colleague — *how do I connect a phone?*,
*why is publish blocked?* — and press **Enter**. **Shift + Enter** starts a new
line. Three moving shapes mean it is thinking; the answer then appears word by
word. **Stop** ends it early.

**Ask in any language.** The assistant answers in the language of the question,
whatever language the interface is in.

**It takes the screen you are on into account.** *How do I delete one?* on the
Schedules screen is a question about schedules. If an answer is about the wrong
thing, name it: *how do I delete a scenario?*

**Show where buttons** may appear under an answer. Pressing one opens the right
screen and puts a ring around the button in question. Inside the designer and
playback, buttons that lead to another screen are greyed out, so that you don't
lose unsaved work — close that window first.

## Searching this page only

Tick **Search this page only**, above the question box, to have the answer come
only from the part of the guide about the screen in front of you.

- Not there? The assistant says so, and answers from the whole guide instead.
- **Search the whole guide**, under such an answer, asks the same question again
  without the limit.
- The tick clears itself when you move to another screen.

## What the assistant knows, and what it does not

**It knows this guide.** It does not look at your phones, your calls, your bill
or anybody's messages, so *why did yesterday's call fail?* gets you how to find
out, not the reason itself ([Chapter 11](11-reading-a-call.md)).

**It does nothing by itself.** It never sends a message, runs a schedule,
publishes a scenario or changes a setting. The one thing it creates is a draft
scenario, and only after you gave it a name.

**It can be wrong.** An answer about money, deleting or a customer is worth
checking against the screen. When it does not find an answer in the guide it
says so rather than guess.

**What is sent to it:** your question and which screen you are on. When it
builds a scenario in the designer, also that scenario's name, description, steps
and timings — not the bot (agent) or the phone number set in its settings.
Questions are recorded without your name, to improve the answers, so leave
passwords and personal details out of them.

## Building a new scenario with AI

1. Go to **Top bar → Phones → Scenarios tab**.
2. Press the **AI** button shaped like a **plus**, beside the button that adds
   a scenario. Hold the mouse over it to see its name, *Build with AI*.
3. The assistant asks **what the scenario is called**, then **which phone** it
   is for, then **which bot (agent)** it talks to. The phones and the bots are
   shown as lists; type to filter a long one. You can choose *Without a bot*
   and pick one later.
4. The **draft is created** and opens in the designer, with the assistant beside
   it.
5. Answer the questions about the conversation: who opens it, how long to wait
   between steps, what the bot sends, and what to answer.
6. Press **Update scenario** to put the steps on the canvas, then **Save**.
   Publishing is the same as always
   ([Chapter 05](05-scenarios.md#saving-vs-publishing)).

Whatever you already filled in the form — name, description, phone, bot — is
used and not asked again. A question with only one possible answer is skipped:
one phone, or a phone with no active bots (agents).

**Leaving half way** keeps the draft in the list, with whatever you saved.

## Continuing an existing scenario with AI

Press the **AI** button on the scenario's row in the **Scenarios** tab. The
designer opens and the assistant goes on **from the last step**: after an EXPECT
step it asks what to answer, after a SEND step it asks what the bot sends next.

Already in the designer? Press **AI** on the ribbon, then **Continue from the
last step**. The steps that are there are never changed; new ones are added
after them.

**A published scenario cannot be continued**, because it cannot be edited.
Unpublish it first.

## The assistant inside the designer

![The assistant beside the designer](img/screen-assistant-designer.svg)

| # | What it is |
|---|---|
| **1** | **AI** on the ribbon — opens and closes the assistant |
| **2** | The scenario as it is on the canvas now, saved or not — as steps or as JSON |
| **3** | The question, with its possible answers as buttons |
| **4** | **Update scenario** — puts the finished steps on the canvas |
| **5** | **Export to JSON** — the scenario as a file |

**Update scenario works at every stage**, not only at the end. The number on it
is how many finished steps are waiting; a step counts once its last question is
answered. Press it as often as you like and go on answering.

- **It changes the canvas, not the database.** Nothing is kept until you press
  **Save**.
- **Undo** takes the added steps off again, and they go back to waiting on the
  button.
- **Deleted one of them by mistake?** The button offers to put it back, at the
  end of the scenario.
- **Scenario updated** on the button means there is nothing new to add.

**Export to JSON** writes the same file as **Export** on the ribbon, including
steps that are not on the canvas yet
([Chapter 05](05-scenarios.md#export-and-import)).

**The designer has a chat of its own.** It starts empty each time you open a
scenario and is gone when you close the designer; the conversation you had
before is waiting outside. Steps you neither updated nor exported go with it.

## What the wizard asks

One question at a time, most of them answered with a button:

| Question | Notes |
|---|---|
| Who opens the conversation? | the bot (**Trigger**), or we do on a schedule (**Scheduler**) |
| Wait between steps? | the default, or one of the presets |
| What does the bot send now? | text, menu, buttons, a code by SMS, a code by mail, a transfer to an agent — or **Done** |
| How should the reply be compared? | exactly, contains, by a pattern, any message |
| Anything special for this step? | ignore replies that don't match, what to do when the reply is wrong, how long the step may wait |
| And what do we answer? | only the answers that fit the step above ([the pairs](06-components.md#steps-that-come-in-pairs)) |

**By a pattern** means you describe the message in words and the regular
expression is written for you ([Chapter 06](06-components.md#pattern-mode-writes-the-pattern-for-you)).

Some things are finished in the designer, and the assistant lists them at the
end: the template of the first message in a *Scheduler* scenario, the code of a
Code card, and an SMS or mail step that catches something other than a code of
4, 6 or 3+3 digits.

**Leave the scenario wizard**, above the box, ends the questions and lets you
ask something else. Finished steps stay on the **Update scenario** button.

You can also type *build me a scenario* in the chat, on any screen. Outside the
designer that ends in a JSON file to copy or download and then import.

## The conversation: new chat, and how long it is kept

The conversation stays while you move between screens, close the assistant or
refresh the page. It is gone when you press **New chat**, sign out, or close the
browser tab. It belongs to you: other members of the application do not see it.

## Who can use the assistant

Everyone who is signed in can ask questions, whatever their permission.
Building a scenario needs a permission that can edit: with **Read only** the
Build and row buttons are not shown ([Chapter 27](27-team.md#three-permissions)).

## When the AI button is grey

**The AI is off right now** — it runs on a machine of its own that is not always
on. Everything else in the product works as usual, and so do scenarios that were
built with it: a running call does not use the assistant.

Every AI button is grey and cannot be pressed: in the top bar, on a phone's
screen, on the **Scenarios** tab and on the designer's ribbon. An open chat
closes, and the conversation is kept. The buttons check by themselves every
minute and come back in colour. While the AI is off, build in the designer by hand
([Chapter 05](05-scenarios.md#creating-a-new-scenario)) and type a pattern into
the regex field yourself.

**The button is in colour but no answer comes** — *The assistant is not
answering* means the machine is busy or restarting. Try again in a minute. Your
question stays in the chat.

---

**Next:** [Building a scenario](05-scenarios.md) · [Scenario components](06-components.md)
