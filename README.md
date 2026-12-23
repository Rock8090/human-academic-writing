# human-academic-writing

[![tests](https://github.com/Rock8090/human-academic-writing/actions/workflows/tests.yml/badge.svg)](https://github.com/Rock8090/human-academic-writing/actions/workflows/tests.yml)

An Agent Skill for researchers who use AI assistants while writing papers. It helps you draft and revise so the paper reads as your own work: specific, decided and clear, without the generic phrasing that large language models default to.

It is not a detector-bypass tool. It does not promise any AI-detector score, and it tells the assistant not to use paraphrasers, "humanizer" tools or tricks. The skill aims at better papers and honest authorship, and it includes the disclosure and citation checks that journals now expect.

## What is inside

- `skills/human-academic-writing/SKILL.md`: the skill. It covers how current AI detectors work (perplexity, curvature, Binoculars, supervised classifiers such as Turnitin and Pangram, watermarks), academic AI-writing tells with fixes, reader-expectation craft from Gopen and Swan, a drafting workflow that keeps the author in charge, section checklists, and disclosure guidance.
- `skills/human-academic-writing/references/research_notes.md`: the research behind it, with links.
- `agents/`: three read-only reviewer agents. `academic-style-reviewer` finds generic phrasing and weak flow and asks the author for missing specifics; `fidelity-checker` lists every fact, number, citation or claim-strength change between two versions; `citation-checker` verifies references against Crossref and arXiv and checks they support the cited claim.
- `skills/human-academic-writing/scripts/tell_scan.py`: a rough self-check that counts watch-list words, sentence-length spread, dashes and leftover chat text. Run `python tell_scan.py draft.txt`. It is not a detector.

## Architecture

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Helvetica, Arial, sans-serif","fontSize":"15px","lineColor":"#64748b","primaryTextColor":"#0f172a"},"flowchart":{"curve":"basis","nodeSpacing":40,"rankSpacing":60}}}%%
flowchart LR
    IN["✍️ <b>Author input</b><br/>claims · numbers<br/>decisions · failures"]

    subgraph CORE["🧠 Skill core"]
        direction TB
        SK["<b>SKILL.md</b><br/>rules + workflow"]
        RN["📚 research_notes.md<br/>sources"]
        TS["🔎 tell_scan.py<br/>quick self-check"]
    end

    subgraph REV["🛡️ Reviewer agents · read-only"]
        direction TB
        SR["<b>Style reviewer</b><br/>tells · flow · questions"]
        FC["<b>Fidelity checker</b><br/>facts kept the same"]
        CC["<b>Citation checker</b><br/>references verified"]
    end

    EXT[("🌐 Crossref · arXiv<br/>publisher pages")]
    OUT["📄 <b>Author-owned draft</b><br/>verified citations<br/>AI-use disclosure"]

    IN --> SK
    SK --> SR
    SK --> FC
    SK --> CC
    SK -.- RN
    SR -.- TS
    CC <-->|metadata only| EXT
    SR --> OUT
    FC --> OUT
    CC --> OUT

    classDef input fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f
    classDef core fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e
    classDef aux fill:#f8fafc,stroke:#94a3b8,stroke-width:1px,color:#334155
    classDef agent fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#3b0764
    classDef ext fill:#f1f5f9,stroke:#64748b,stroke-width:1.5px,color:#1e293b
    classDef out fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    class IN input
    class SK core
    class RN,TS aux
    class SR,FC,CC agent
    class EXT ext
    class OUT out
    style CORE fill:#f0f9ff,stroke:#7dd3fc,stroke-width:1px,color:#0369a1
    style REV fill:#faf5ff,stroke:#c4b5fd,stroke-width:1px,color:#6d28d9
```

The skill holds the rules and the workflow. The agents run in fresh contexts as independent reviewers, and none of them edits your files. Only reference metadata leaves your machine, and only during citation checks.

## Workflow

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Helvetica, Arial, sans-serif","fontSize":"15px","lineColor":"#64748b","primaryTextColor":"#0f172a"},"flowchart":{"curve":"basis","nodeSpacing":45,"rankSpacing":55}}}%%
flowchart LR
    A["✍️ <b>① Prepare</b><br/>author material<br/>argument in 3–6 bullets"]
    B["📝 <b>② Write</b><br/>draft in author's words<br/>DATA / CITE placeholders"]

    subgraph REV["🛡️ ③ Review · run in parallel"]
        direction TB
        R1["<b>Style reviewer</b><br/>tells · flow · questions"]
        R2["<b>Fidelity checker</b><br/>no facts added or lost"]
    end

    G1{{"<b>Review gate</b><br/>issues open?"}}
    C["🔗 <b>④ Verify</b><br/>citation checker<br/>DOI · arXiv · claim support"]
    G2{{"<b>Citation gate</b><br/>all verified?"}}
    S["📄 <b>⑤ Submit</b><br/>residue search<br/>AI-use disclosure<br/>keep draft history"]

    A --> B
    B --> R1
    B --> R2
    R1 --> G1
    R2 --> G1
    G1 -->|clear| C
    G1 -. "issues · author revises" .-> B
    C --> G2
    G2 -. "missing · author fixes" .-> C
    G2 -->|verified| S

    classDef prep fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f
    classDef write fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e
    classDef agent fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#3b0764
    classDef gate fill:#fff7ed,stroke:#ea580c,stroke-width:2px,color:#7c2d12
    classDef ver fill:#fce7f3,stroke:#db2777,stroke-width:2px,color:#831843
    classDef out fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    class A prep
    class B write
    class R1,R2 agent
    class G1,G2 gate
    class C ver
    class S out
    style REV fill:#faf5ff,stroke:#c4b5fd,stroke-width:1px,color:#6d28d9
    linkStyle 6 stroke:#ea580c,stroke-width:1.5px
    linkStyle 8 stroke:#ea580c,stroke-width:1.5px
```

Colour key: amber = author input, blue = skill core, purple = reviewer agents, pink = citation verification, orange = quality gates (dotted lines loop back to the author), green = output. Static copies of both diagrams (PNG and Mermaid source) are in `docs/` for viewers that do not render Mermaid.

## Install

The skill follows the open [Agent Skills](https://agentskills.io) format, a folder with a `SKILL.md`.

- **Claude (claude.ai and desktop):** zip the `skills/human-academic-writing` folder and upload it under Settings > Capabilities > Skills.
- **Claude Code (skill + agents, recommended):** run `/plugin marketplace add Rock8090/human-academic-writing`, then `/plugin install human-academic-writing@human-academic-writing`.
- **Claude Code (manual):** copy the agent files to `~/.claude/agents/` and the folder to `~/.claude/skills/human-academic-writing/` (or `.claude/skills/` in a project).
- **Other agents that read SKILL.md** (for example Codex CLI, Gemini CLI, Cursor and others listed on agentskills.io): copy the folder into that tool's skills directory.
- **Any chat assistant without skills support:** paste the contents of `SKILL.md` at the start of the conversation or into custom instructions.

## Use it well

1. Give the assistant your raw material first: claims, numbers, decisions and reasons, things that failed.
2. Let it draft or revise from that, with placeholders where data or citations are missing.
3. Run the reviewer agents: style, then fidelity, then citations before submission.
4. Rewrite the key sentences yourself. Verify every reference.
5. Disclose AI assistance as your venue requires, and keep your draft history.

## Tests

The tests cover `tell_scan.py` and need only Python:

```bash
python -m unittest discover -s tests -v
```

## License

Text: CC BY 4.0. Script: MIT. See `LICENSE`.
