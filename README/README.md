Daily Reflection Tree

1-Introduction

This project is a deterministic reflection tool designed to help a person think through their day in a structured way.

The reflection process is built around three psychological dimensions:

Agency / Locus of Control** – how a person understands control, responsibility, and response to setbacks

Contribution / Entitlement** – whether a person focuses more on what they gave or what they expected

Radius of Concern** – whether attention is centered on self, team, or a larger purpose

The goal is not to score a person or classify them, but to guide them toward honest self-reflection through fixed choices and branching paths.



2-How it Works?

The tool asks a sequence of multiple-choice questions.

Each answer:

* leads to a defined next step
* records a behavioral signal
* changes the reflection path in a deterministic way

At the end of the session, the system produces a summary based on the path taken.

There is no randomness and no runtime AI involved.

---

3-Files Included

text id="x9u3ld"
DT_Assignment/
│
├── agent/
│   └── run_reflection.py
│
├── tree/
│   ├── reflection-tree.json
│   └── reflection-tree.mmd
│
├── transcripts/
│   ├── persona-1-transcript.md
│   └── persona-2-transcript.md
│
├── README.md
└── write-up.md

4- Design Approach

I first designed the question flow visually using a branching tree structure.

After finalizing the flow, I converted it into JSON so that each node could be represented as structured data with:

1.node id
2.question / reflection type
3.answer options
4.signal capture
5.next-node mapping

A small Python script was then written to load this structure and execute the reflection path.

5-Sample Reflection Patterns

Different answer combinations produce different behavioral signal paths.

For example:

Path 1

```text id="j2m8sv"
ownership → adaptation → contribution → initiative → shared_success → growth
```

Path 2

```text id="v6k1ne"
helplessness → completion → cooperation → comfort → reward
```

These are not labels, but indicators of where reflection may be useful.

---

6-Final Note

This project helped me think about how psychology can be translated into structured systems.

The most challenging part was not coding the engine, but designing questions that feel natural, meaningful, and capable of producing different reflection paths without using free text.
