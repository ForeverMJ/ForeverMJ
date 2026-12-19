<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
  <img alt="tao@rikkyo:~$ whoami → Tao Zewen, graduate student at Rikkyo University (AI and Science), working on LLM multi-agent systems and automated program repair. Nothing counts as done until the checker agrees." src="assets/terminal-light.svg" width="100%">
</picture>

[![readme verifier](https://github.com/ForeverMJ/ForeverMJ/actions/workflows/verify.yml/badge.svg)](https://github.com/ForeverMJ/ForeverMJ/actions/workflows/verify.yml)

```yaml
# ~/.config/tao.yaml
now:      graduate student @ Rikkyo University (AI and Science)
research: [LLM multi-agent systems, automated program repair]
loop:     generate -> verify -> search -> accumulate
belief:   "keep the verifier inside the loop"
before:   ~6y Java / Spring / SQL   # finance, securities, telecom
langs:    { zh: native, ja: JLPT N2, en: papers & docs }
```

<pre>
<b>$ ls ~/projects --featured</b>
<a href="https://github.com/ForeverMJ/boulder-swarm">boulder-swarm/</a>   goal-driven multi-agent system for long-horizon work
                 deterministic checkers · auto-reverting merge gate
<a href="https://github.com/ForeverMJ/agent-baton">agent-baton/</a>     one local memory shared by Claude Code, Codex and opencode
<a href="https://github.com/ForeverMJ/THEMIS">THEMIS/</a>          stage-aware LLM program repair with observable traces
                 EMNLP 2026 · ReALM Workshop
</pre>

<pre>
<b>$ tail -n 6 ~/.activity.log</b>   <i># refreshed daily by GitHub Actions</i>
<!--START_SECTION:activity-->2026-12-19  <a href="https://github.com/ForeverMJ/assay-judge">assay-judge</a>           Let the Claude Code plugin fetch assay itself on fi…
2026-12-19  <a href="https://github.com/ForeverMJ/assay-judge">assay-judge</a>           Use /usr/bin/true in the CLI test, which macOS also…
2026-12-17  <a href="https://github.com/ForeverMJ/verified-data-kernels">verified-data-kernels</a> Record complete XXH3 short replay and isolate class…
2026-12-16  <a href="https://github.com/ForeverMJ/verified-data-kernels">verified-data-kernels</a> Record Boulder xxHash state-input repair and compar…
2026-12-13  <a href="https://github.com/ForeverMJ/fp16-port">fp16-port</a>             Run FP16 migration through Boulder dispatch, superv…
2026-12-13  <a href="https://github.com/ForeverMJ/fp16-port">fp16-port</a>             Port the complete FP16 host API to Rust and verify …<!--END_SECTION:activity-->
</pre>

<details>
<summary><code>$ cat publications.bib</code></summary>

```bibtex
@inproceedings{tao-ishikawa-2026-externalizing,
  title     = "Externalizing Requirement-to-Repair Artifacts as Observable Traces
               for {LLM}-Based Program Repair",
  author    = "Tao, Zewen and Ishikawa, Shin-nosuke",
  booktitle = "Proceedings of the Second Workshop for {RE}search on Agent
               Language Models ({REALM} 2026)",
  year      = "2026",
  address   = "Budapest, Hungary",
  publisher = "Association for Computational Linguistics",
  pages     = "451--460",
  url       = "https://aclanthology.org/2026.realm-1.30/"
}
```

</details>

<pre>
<b>$ cat ~/.links</b>
web     <a href="https://forevermj.github.io">forevermj.github.io</a>   # 日本語 / English / 中文
x       <a href="https://x.com/Tao199607">@Tao199607</a>
paper   <a href="https://aclanthology.org/2026.realm-1.30/">aclanthology.org/2026.realm-1.30</a>
</pre>

<sub>every link in this README is checked by a verifier on each push and every week · exit 0</sub>
