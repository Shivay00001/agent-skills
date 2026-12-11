---
name: ai-papers-reading-roadmap
description: Learn AI from foundational research papers — Ilya Sutskever's rumoured ~30-paper list for John Carmack plus modern additions (InstructGPT, CoT, RAG, ReAct, LoRA). Three-pass reading method, ordered roadmap, VQ research/AAAI prep use.
---

# AI Papers Reading Roadmap (triaged 2026-12-11)

Trigger reel: @rachit.speaks https://www.instagram.com/reel/DfpoF2sOrF6/ (12 Nov 2026, 11.1K likes, 27.8K comments — comment-funnel pattern). Caption sirf "You need this if you wanna learn AI!" + #researchpaper #openai hai; video ka exact claim CLI se verify nahi hua — isliye ye skill reel ke claim par nahi, public verified list par based hai.

## Claim check
- Carmack ne interview me kaha: Ilya ne ~40 papers ki list di, "really learn all of these, you'll know 90% of what matters today" — ye hissa sach hai (Lex Fridman interview, Carmack tweet 6 Feb 2023).
- Exact list kabhi officially publish nahi hui. Circulating ~27-30 item versions reconstruction hain, provenance disputed (HN discussion). Papers khud canonical hain, list ki authenticity claim mat karo.
- "90%" marketing line hai, measured fact nahi. Papers padhna foundation deta hai, building experience alag chahiye.

## Core list (reconstruction, topic order)
1. Foundations: AlexNet (2012), ResNet x2 (2015/16), CS231n notes, Karpathy RNN blog, Colah LSTM blog
2. Sequence/attention: RNN Regularization, Pointer Networks, Neural Turing Machines, Bahdanau NMT (2014), Attention Is All You Need (2017), Annotated Transformer
3. Systems/scaling: GPipe, Scaling Laws for Neural Language Models (2020), Deep Speech 2
4. Theory (Ilya signature): MDL tutorial, Kolmogorov Complexity, Keeping Neural Networks Simple (Hinton 1993), Coffee Automaton, First Law of Complexodynamics, Machine Super Intelligence
5. Misc: Relational RNN, Relational Reasoning, Order Matters, Dilated Convolutions, Neural Message Passing for Quantum Chemistry, Variational Lossy Autoencoder

## Modern additions (list me nahi, aaj zaroori)
GPT-3 Few-Shot (2020), InstructGPT/RLHF (2022), Chain-of-Thought (2022), RAG (2020), ReAct (2022), LoRA (2021), Chinchilla (2022). Agent era ke liye ReAct + CoT sabse relevant VQ Agent Core ke liye.

## Method — three-pass (Keshav)
Pass 1 (5 min): abstract + figures + conclusion. Pass 2 (10-15 min): intro + method skim, related work skip. Pass 3: sirf tab jab implement karna ho — code ke sath.
Har paper ke baad 3 line note: problem, trick, VQ me kahan use hoga. Note bina padhna = bhoolna.

## VQ use
- Shivay research lane + AAAI-28 pack prep: hafte me 2 papers, pehle Attention/Scaling/ReAct/InstructGPT.
- Content: "30 papers" comment-funnel format distribution lane me reuse (honest: list reconstruction hai, ye bolo).
- Sources: turingpost.com/p/ilya-sutskever-reading-list, developersdigest.tech/blog/ilya-sutskever-30-papers-ml-reading-list, mfaulk.github.io/2024/06/19/ilya-papers.html
