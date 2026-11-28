---
id: overview
title: CyTools_PersonaRP
description: Create persistent characters, worlds and relationships, then run roleplay conversations with local language models. Separate assistant conversations, images, translation and voice tools complement the character workflow.
section: Guide
order: 0
previous:
next: installation#start
revision: 66402c11b8c28a72
---

Create persistent characters, worlds and relationships, then run roleplay conversations with local language models. Separate assistant conversations, images, translation and voice tools complement the character workflow.

## Getting started {#getting-started}

Work through this sequence with a short or disposable example before running a large job.

```steps
{"items": [{"title": "Set up the character", "body": "Install a supported language model and select its compute backend. Open or create a character and, when needed, its world.", "result": "An installed model can be selected for the character or assistant.", "troubleshooting": "Open **Models** and verify the conversation engine before creating a session."}, {"title": "Start a roleplay session", "body": "Edit the character sheet, relationships and memory, then start a session. Inspect proposals before applying them to stored character data.", "result": "The selected character and world provide the conversation context."}, {"title": "Try the assistant or add speech", "body": "Use the Assistant workspace for a conversation outside roleplay. Install a voice engine separately when you want spoken dialogue or voice batches.", "result": "The assistant can hold a separate conversation. Voice features use their own installed engine."}]}
```

```diagram
{"type": "flow", "title": "First workflow", "description": "See what comes before the first result.", "nodes": [{"id": "step-1", "label": "Set up the character", "x": 0, "y": 0}, {"id": "step-2", "label": "Start a roleplay session", "x": 285, "y": 0}, {"id": "step-3", "label": "Try the assistant or add speech", "x": 570, "y": 0}], "edges": [{"from": "step-1", "to": "step-2"}, {"from": "step-2", "to": "step-3"}]}
```

[Read the user guide](doc:guide-lisez-moi).

## Choose a topic {#topics}

- [Installation and models](doc:installation)
- [Settings and saved configurations](doc:settings)
- [Troubleshooting](doc:troubleshooting)
- [Automation and API](doc:operations)
