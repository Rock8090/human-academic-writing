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
flowchart TB
    subgraph Plugin["human-academic-writing plugin"]
        direction TB
        subgraph Skill["skills/human-academic-writing"]
            SK["SKILL.md<br/>stance, detector primer, tells, craft rules,<br/>workflow, checklists, disclosure"]
            RN["references/research_notes.md<br/>sources and findings"]
            TS["scripts/tell_scan.py<br/>watch words, sentence spread,<br/>dashes, chat residue"]
        end
        subgraph Agents["agents/ (read-only reviewers)"]
            SR["academic-style-reviewer"]
            FC["fidelity-checker"]
            CC["citation-checker"]
        end
        MF[".claude-plugin/<br/>plugin.json, marketplace.json"]
    end
    Author(["Author: claims, numbers,<br/>decisions, failures"]) --> SK
    SK --> SR & FC & CC
    SR -. runs .-> TS
    SK -. cites .-> RN
    CC -->|"metadata only"| EXT[("Crossref / arXiv /<br/>publisher pages")]
    MF -. packages .-> Skill & Agents
```

The skill holds the rules and the workflow. The agents run in fresh contexts as independent reviewers, and none of them edits your files. Only reference metadata leaves your machine, and only during citation checks.

## Workflow

```mermaid
flowchart TD
    A["1. Collect author material<br/>claims, numbers, reasons, failures"] --> B["2. Agree section argument<br/>3 to 6 bullets"]
    B --> C["3. Draft or revise in the author's terms<br/>placeholders for missing DATA / CITE"]
    C --> D["4. academic-style-reviewer<br/>tells, flow, questions for author"]
    C --> E["5. fidelity-checker<br/>added / dropped / changed facts"]
    D --> F{"Issues or<br/>open questions?"}
    E --> F
    F -- yes --> G["Author answers, rewrites<br/>key sentences"] --> C
    F -- no --> H["6. citation-checker<br/>verify every reference"]
    H --> I{"Not found or<br/>mismatched?"}
    I -- yes --> J["Author fixes or removes<br/>never a guessed reference"] --> H
    I -- no --> K["7. Residue search and<br/>AI-use disclosure"]
    K --> L(["Submit, keep draft history"])
```

Static copies of both diagrams (PNG and Mermaid source) are in `docs/` for viewers that do not render Mermaid.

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
