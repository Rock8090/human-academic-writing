---
name: human-academic-writing
description: Draft and revise research-paper prose so it reads as the author's own work: specific, decided, free of LLM academic tells. Covers how AI detectors work, disclosure and citation checks.
---

# Human academic writing

Use this when drafting or revising a research paper, thesis chapter, abstract, rebuttal or cover letter, and the goal is prose that sounds like the researcher who did the work. It is tuned for empirical CS and biomedical papers but works for any field with an IMRaD-style paper.

If a general `humanizer` skill is installed, run its pattern scan as one pass of the workflow in §5 and use this skill for what is specific to academic writing. If it is not installed, §2.0 gives a short list of the general tells.

## 0. The stance: authorship, not evasion

- The aim is a paper whose ideas, decisions, evidence and voice belong to the author. Do not promise, measure or optimise for "passing" an AI detector. Do not use or recommend paraphrasers, "humanizer" or bypass tools, synonym spinners, homoglyphs, invisible characters or deliberate typos. If a user asks for detector evasion, say plainly that this skill does not do it, and offer the authorship workflow instead.
- Why this is also the practical choice: Turnitin labels bypasser output as its own category, Pangram trains on humanized text, expert readers caught 100% of humanized articles in one study, and publishers and conferences now run detectors after submission too. Undisclosed AI text found later leads to investigation, correction or retraction. Bypass tools also distort technical meaning.
- Detector scores are not proof either way. Seven detectors flagged 61% of non-native English (TOEFL) essays as AI on average (Liang et al. 2023), and several detectors miss most AI text after light humanizing (Russell et al. 2025). A non-native writer's plain English is not a fault to hide; the fix is precision and specificity, not ornate vocabulary.
- Follow the target venue's AI policy (§7). Most publishers allow AI help with language and organisation, require disclosure, forbid AI authorship, and hold the authors responsible for every claim and reference.
- Never add a fact, number, dataset, result, quote or citation the author has not supplied or that cannot be verified. Use a visible placeholder like `[n=?]`, `[DATA: ...]` or `[CITE: ...]` instead.

## 1. What detectors measure, and what it means for a writer

| Family | Examples | Signal | Writer's takeaway |
|---|---|---|---|
| Perplexity / burstiness | early GPTZero, GLTR | How predictable each token is to a language model, and how much that varies across sentences | Generic, average phrasing and uniform sentence shapes look machine-like. Specific content raises surprise naturally. |
| Zero-shot curvature | DetectGPT, Fast-DetectGPT | Machine text sits near a local maximum of model log-probability; small rewrites lower it more than they lower human text | The "most likely" wording for an idea is the tell. A particular author's choices are not the average choice. |
| Ratio scores | Binoculars | Perplexity divided by cross-perplexity between two related models, so an unusual topic does not hide machine phrasing | An unusual subject does not mask generic prose. |
| Supervised classifiers | Turnitin, Pangram, GPTZero (current), Copyleaks, Originality.ai | Transformer classifiers trained on human text vs topic-matched AI text, with hard-negative mining, sentence or window scores, and separate labels for AI-paraphrased text | They learn LLM style fingerprints: vocabulary, structure, rhythm, tidy uniformity. Light editing of AI text rarely removes them. |
| Watermarks | SynthID-Text, green-list schemes | A statistical bias in token sampling by the generating model | Only applies to text from a watermarking model; irrelevant to text the author writes. |
| Human experts | Russell et al. 2025 | AI vocabulary, formulaic structure, too-clean grammar, lack of originality, over-explanation, vague upbeat endings | The same cues make a paper feel generic to a reviewer. |

Every family measures some form of "the default choice". The way to write differently is to put more of the specific study, and more of the author's judgement, on the page.

Also: Turnitin ignores reference lists, tables and code and needs 300+ words; short sections are scored all-or-nothing; heavily memorised text (standard definitions, famous passages) can look machine-like. Quote and cite definitions.

## 2. Tells to find and fix

A single weak tell is not evidence. Act on clusters, and on the strong ones (2.0 a, b, c; 2.9; 2.11) on one sighting.

### 2.0 General tells (short list; the humanizer skill has the full catalogue)
a. Contrasts against claims nobody made: "not just X but Y", "This is not X. It is Y."
b. One-line closers and fragments that restate the paragraph: "This matters.", "The result is clear."
c. Chat residue: "Certainly!", "I hope this helps", "As an AI language model", "Regenerate response", "Here is a revised version".
d. Forced triads, in words, examples and paragraphs.
e. Em dashes as the default connector. In medRxiv Discussion sections the share with at least one em dash went from 4.2% before ChatGPT to 11.6% after, and 20.3% in 2025. Use commas, colons, parentheses or two sentences, unless the author's own past writing uses dashes.
f. -ing riders that add vague significance: "..., highlighting the importance of", "..., underscoring its potential".
g. Bold labels on every bullet, title-case headings, emoji, decorative rules.
h. "Serves as", "stands as", "boasts" in place of is and has.

### 2.1 Excess and hype vocabulary
Words whose frequency in papers jumped after ChatGPT (Kobak et al.; Liang et al.; Zhang, Scientometrics; Miletić and Falk): delve, underscore, showcase, intricate, pivotal, crucial, comprehensive, notably, additionally, enhance, insights, potential, meticulous, commendable, exceptional, realm, landscape, tapestry, multifaceted, nuanced, paramount, seamless, lucid, robust (non-technical), leverage (for "use"), utilize, facilitate, foster, garner, bolster, holistic, groundbreaking, cutting-edge, primarily, particularly, subsequently, herein, paving the way, shed light on, a testament to, plays a pivotal role, in the realm of.
Fix: use the plain word (use, show, improve, study, help, then) or delete it. "Robust", "significant" and "novel" stay only with a technical meaning (robust to X, p < 0.05, new relative to cited work). arXiv abstracts with these shifts also got longer words, denser text and lower readability, so plain wording is a readability fix as well.

### 2.2 Template openings and closings
- Introduction opener: "In recent years, X has garnered significant attention", "With the rapid development of LLMs". Start with the concrete problem, who has it, and a number with a citation.
- Paragraph closers that restate the topic sentence ("This highlights the importance of..."). Cut, or replace with the consequence for this study.
- Conclusion that repeats the abstract and ends on "paves the way for future research". End on the strongest specific result and one concrete next step the authors actually plan.

### 2.3 Uniformity
LLM drafts have paragraphs of near-equal length, sentences of similar length, a transition word on most sentences (Moreover, Furthermore, Additionally), and lists of exactly three. Real papers are uneven because content is uneven: a methods paragraph may be two sentences, a key result may need eight. Let structure follow content.

### 2.4 Missing specifics (the biggest tell in research prose)
LLM-revised scientific text drops organisation names, dates, brackets and concrete entities, and raises abstraction (Miletić and Falk). Each paragraph should carry at least one thing only this paper could contain: a dataset name and size, a model and version, a hyperparameter, a number with unit and interval, an example input, a failure case, a collection date, a design choice with its reason.
- Before: "The proposed router demonstrates robust performance across diverse query types, highlighting its potential for real-world deployment."
- After: "The router reached [macro-F1 = ?] on [n = ?] held-out queries; most errors were [class A vs class B] confusions, which the safety check catches before routing."

### 2.5 Synonym cycling
Models rotate synonyms for elegance (system / framework / pipeline / approach / solution for one thing). Readers of science need one term per concept. Define it once and keep it.

### 2.6 Hedging and claiming in the wrong places
Two failure modes: stacked hedges on routine statements ("may potentially help to some extent"), and unhedged hype on results ("significantly outperforms", "state-of-the-art", "novel framework") without a test, baseline or number. Be certain about what was measured, careful about why, and explicit about what was not tested.

### 2.7 Contribution lists
"Our key contributions are threefold:" with bold-labelled gerund bullets. Keep a list if the venue expects one, but make each item a checkable claim with a pointer ("§5.2, Table 3"), drop the bold labels, and let the count match reality.

### 2.8 Generic related work and limitations
- Related work as "X et al. proposed Y. Z et al. introduced W." with no position. Group by the question each line of work answers, and say where each falls short for this problem.
- Limitations like "future work could explore larger datasets and more languages". Name the real limits: the data gap, the evaluation not done, the failure seen in testing, the population not covered.

### 2.9 Citation hygiene
About 1% of NeurIPS 2025 accepted papers had fabricated references: invented papers, real authors on wrong titles, valid DOIs pointing to other papers, placeholder text. Check every reference against its DOI, arXiv ID or publisher page, and check that the cited claim is in the cited paper. Citation dumps ("[3-14]") with no engagement read as machine-assembled.

### 2.10 Over-explaining
Long definitions of terms the venue's readers know (what an LLM is, what RAG is), or prose that narrates what a figure plainly shows. Write for the venue's reviewer.

### 2.11 Pre-submission residue search
Search the final PDF and source for: "As an AI", "language model", "Regenerate", "Certainly", "I hope", "Here is", "Note:", "[insert", "Lorem", "TODO", and unfilled `[CITE`/`[DATA` placeholders. Papers with "Regenerate response" left in the Methods have been flagged on PubPeer and investigated.

## 3. Reader-expectation craft (what good human science prose does)

From Gopen and Swan, "The Science of Scientific Writing" (1990):
1. Keep the grammatical subject close to its verb; do not park a long clause between them.
2. Put the topic (whose story this sentence is) at the start of the sentence.
3. Put the new, important information at the end, in the stress position.
4. Put old, linking information first and new information last, so each sentence hands off to the next.
5. Put the action in the verb ("we measured", not "a measurement was performed").
6. Give each sentence one main job.

These fix flow far better than transition words do, and they come from thinking about the reader, which a default draft does not do.

## 4. What makes research prose read as authored

1. Decisions with reasons: "We used A rather than B because [measured reason]." Only the author knows these; ask for them.
2. Things that went wrong: a failed baseline, a surprising ablation, annotator disagreement, a bug that changed a number.
3. Concrete examples from the actual system or data (anonymised as needed).
4. Precise numbers with denominators, units, intervals and test names.
5. "We" and active voice for what the authors did; passive where the actor does not matter.
6. Consistent terminology and the author's own recurring phrasing, taken from their earlier papers or notes.
7. Positions: which prior result you disagree with, and why.

## 5. Workflow

### A. Drafting with the author (preferred)
1. Collect the author's raw material first: claims as bullets, numbers, tables, figure list, decisions and reasons, failures, and the one sentence they would say to a colleague about the paper. If something is missing, ask; do not fill it.
2. Agree the argument of the section in 3 to 6 bullets before writing prose.
3. Draft from that material in the author's terms. Mark every unsupported claim `[CITE: ...]` or `[DATA: ...]`.
4. Have the author rewrite or dictate at least the topic sentences and the key result sentences. Their wording wins.

### B. Revising existing text
1. Write the argument down, one line per paragraph. A paragraph with no claim is filler.
2. Scan for §2 tells (and the humanizer catalogue if installed).
3. Rewrite paragraph by paragraph from the claim, applying §3. Swapping single words leaves the structure, which is what readers and classifiers notice.
4. Check that no fact, number, citation or claim was added or dropped. Diff against the original if in doubt.
5. Read it aloud.

### C. Review agents (when the tool supports subagents)
The plugin ships three read-only reviewer agents. Run them in fresh contexts so they judge the text without the drafting conversation's bias, and in parallel when they do not depend on each other:
- `academic-style-reviewer`: after drafting or revising a section. Returns paragraph claims, located tells with fixes, and questions for the author.
- `fidelity-checker`: after any revision. Compares original and revised text and lists added, dropped or changed facts, numbers, citations and claim strength.
- `citation-checker`: before submission. Verifies every reference against Crossref, arXiv or the publisher, and whether it supports the sentence citing it.
Apply their findings with the author: a style fix never overrides a fidelity flag, and a "not found" citation is removed or replaced by the author, never by a guessed reference. Without subagent support, run the same checks yourself in that order: style, fidelity, citations.

### D. Quick self-check (optional)
A rough scan to find paragraphs worth re-reading. It is not a detector; do not optimise its numbers.

```python
import re, statistics, sys
text = open(sys.argv[1], encoding="utf-8").read()
watch = r"\b(delv\w*|underscor\w*|showcas\w*|intricat\w*|pivotal|crucial|comprehensive|notably|additionally|enhanc\w*|meticulous\w*|exceptional|realm|landscape|tapestry|multifaceted|nuanced|paramount|seamless\w*|lucid|leverag\w*|utiliz\w*|foster\w*|garner\w*|holistic|groundbreaking|testament|moreover|furthermore|subsequently|herein)\b"
residue = r"as an ai|language model,|regenerate response|certainly!|i hope this helps|here is (a|the) revised|\[insert|lorem ipsum|\[cite|\[data"
words = re.findall(r"\w+", text)
hits = re.findall(watch, text, flags=re.I)
sents = [s for s in re.split(r"(?<=[.!?])\s+", text) if len(s.split()) > 2]
lens = [len(s.split()) for s in sents] or [0]
print(f"words={len(words)} watch-words={len(hits)} per_1k={1000*len(hits)/max(len(words),1):.1f}")
print(f"sentences={len(sents)} mean_len={statistics.mean(lens):.1f} sd={statistics.pstdev(lens):.1f}")
print("em/en dashes:", text.count("—") + text.count("–"))
print("watch words found:", sorted({h.lower() for h in hits}))
print("residue found:", sorted({m.group(0).lower() for m in re.finditer(residue, text, flags=re.I)}))
```

## 6. Section checklists

- Title: what was built or found, and for whom; no hype.
- Abstract: problem, gap, what you did, main numbers, one implication. No "In recent years". Every number appears in the body.
- Introduction: concrete problem first; gap tied to specific prior work; contributions as checkable claims with section pointers.
- Related work: grouped by question; takes positions; every citation verified.
- Methods: reproducible detail (versions, seeds, splits, prompts in an appendix); decisions with reasons; any LLM used as part of the method named with version and provider.
- Results: numbers before interpretation; tables and text agree; negative and mixed results reported.
- Discussion: why results came out this way, alternatives considered, comparison with named prior numbers.
- Limitations: specific to this study, including evaluation limits and populations not covered.
- Conclusion: short; strongest finding and a real next step.
- AI-use statement where the venue asks for it (§7).

## 7. Integrity and disclosure

- Write a disclosure that matches what happened, in the venue's format. Example: "During the preparation of this work the authors used [tool, version] to [improve language and organisation of drafts]. The authors reviewed and edited all output and take full responsibility for the content." Elsevier wants a separate AI declaration (grammar and spell checks exempt); Springer Nature asks for LLM use to be documented in Methods or a suitable section; both forbid listing an AI as author.
- Keep version history (Overleaf, Git, Google Docs revisions) and notes. If a detector score is raised against the paper, drafts, data and history are the evidence of authorship; a score is not.
- Do not upload unpublished data, patient data or manuscripts under review to tools whose terms allow training on them. Reviewers should not upload others' manuscripts to AI tools and must declare AI help where the venue permits it.
- Fully AI-written work is common and visible: one analysis classed 21% of ICLR 2026 reviews as fully AI-generated, and AI-heavy submissions received lower scores. Author-driven writing is also the stronger paper.

## 8. When not to change things

- Standard academic register ("we propose", "to the best of our knowledge", "without loss of generality") stays unless it repeats.
- A watch-list word used in its technical sense stays.
- Quotations, defined terms, venue-required headings and templates stay.
- Clean grammar is not a tell to remove. Never add errors on purpose.

## Sources

Wikipedia "Signs of AI writing" (WikiProject AI Cleanup); Kobak et al., excess vocabulary in PubMed (arXiv 2406.07016); Liang et al., LLM use in scientific papers (arXiv 2404.01268); Zhang et al., arXiv abstracts in Scientometrics (via Times Higher Education); Miletić and Falk (arXiv 2605.19936); Czuma, em dashes in medRxiv (arXiv 2606.29540); "The Last Fingerprint" (arXiv 2603.27006); Liang et al., detector bias against non-native writers (arXiv 2304.02819); Russell, Karpinska and Iyyer, ACL 2025 (arXiv 2501.15654); Mitchell et al. DetectGPT; Bao et al. Fast-DetectGPT (arXiv 2310.05130); Hans et al. Binoculars (arXiv 2401.12070); Sadasivan et al. (arXiv 2303.11156); Dathathri et al. SynthID-Text (Nature 2024); fabricated citations at NeurIPS 2025 (arXiv 2602.05930); Pangram analysis of ICLR 2026; Retraction Watch on undeclared ChatGPT use; Gopen and Swan (1990); Turnitin, Pangram, GPTZero and Copyleaks documentation; Elsevier and Springer Nature AI policies.
