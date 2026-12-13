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
