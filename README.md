# human-academic-writing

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
%%{init: {"theme":"base","themeVariables":{"fontFamily":"Inter, Helvetica, Arial, sans-serif","fontSize":"17px","lineColor":"#64748b","primaryTextColor":"#0f172a"},"flowchart":{"curve":"basis","nodeSpacing":35,"rankSpacing":50}}}%%
flowchart TB
    subgraph P1["① Prepare"]
        direction LR
        A["Collect author material"] --> B["Agree argument<br/>3–6 bullets"]
    end
    subgraph P2["② Write"]
        direction LR
        C["Draft or revise<br/>in author's words"]
    end
    subgraph P3["③ Review"]
        direction LR
        D["Style reviewer"]
        E["Fidelity checker"]
        G{"Issues?"}
        D --> G
        E --> G
    end
    subgraph P4["④ Verify"]
        direction LR
        H["Citation checker"] --> I{"All found<br/>and matching?"}
    end
    subgraph P5["⑤ Submit"]
        direction LR
        K["Residue search<br/>+ AI disclosure"] --> L(["Submit<br/>keep draft history"])
    end

    B --> C
    C --> D
    C --> E
    G -- "yes · author revises" --> C
    G -- no --> H
    I -- "no · author fixes" --> H
    I -- yes --> K

    classDef prep fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#78350f
    classDef write fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e
    classDef rev fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#3b0764
    classDef ver fill:#fce7f3,stroke:#db2777,stroke-width:2px,color:#831843
    classDef sub fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    class A,B prep
    class C write
    class D,E,G rev
    class H,I ver
    class K,L sub
    style P1 fill:#fffbeb,stroke:#fcd34d,color:#92400e
    style P2 fill:#f0f9ff,stroke:#7dd3fc,color:#0369a1
    style P3 fill:#faf5ff,stroke:#c4b5fd,color:#6d28d9
    style P4 fill:#fdf2f8,stroke:#f9a8d4,color:#9d174d
    style P5 fill:#f0fdf4,stroke:#86efac,color:#166534
```

Colour key: amber = author input, blue = skill core, purple = reviewer agents, pink = citation verification, green = output. Static copies of both diagrams (PNG and Mermaid source) are in `docs/` for viewers that do not render Mermaid.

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

## License

Text: CC BY 4.0. Script: MIT. See `LICENSE`.
