# Tokenizer choice and word frequency prediction

## Summary

This survey checks whether any prior work reports a per-word Spearman rank correlation between a character n-gram score and held-out English word frequency, comparing Byte Pair Encoding (BPE) with unigram tokenization at matched vocabulary size. Seven works were read in full text via HTML and seven more were checked through search results. No surveyed work reports this comparison. The closest results each cover only part of the planned test: Bostrom and Durrett compare the two at 20,000 tokens but report only token-level statistics, the Languini Kitchen paper compares them at 32,768 tokens with rank-frequency plots and no correlation, and Zhemchuzhina et al. show Zipf-law token distributions regardless of tokenization without a correlation statistic or character model. The closest methodological match, "Revisiting the Optimality of Word Lengths," computes word-level Spearman with per-word surprisal from a 32,000-vocabulary unigram model, but does not compare BPE with unigram. The survey also gathered norms: unigram initialization keeps substrings occurring more than once, SentencePiece offers a hard vocabulary limit setting, and reported vocabulary-size mismatches are attributed to a final pruning step. No standard bootstrap convention, minimum-count threshold, tie-handling protocol or explicit length control was found, so the planned comparison is open and the norms must be set in the experiments themselves.

## Research Findings

Verdict. No surveyed work reports a per-word Spearman correlation between a character n-gram score and held-out word frequency under both tokenizers at matched vocabulary. The planned comparison is open in this survey [1][2][3][4][5][6][7].

Partial coverage. Bostrom and Durrett compare BPE and unigram at 20,000 tokens on English Wikipedia (2.5 billion words) and report tokens per word type (BPE 4.721, unigram 4.633) and token frequency profiles, but no per-word correlation [2]. The Languini Kitchen paper compares BPE and unigram at 32,768 tokens with rank-frequency plots and notes an "almost identical frequency distribution," but reports no correlation and no character model [3]. Zhemchuzhina et al. find that Zipf-law token distributions emerge regardless of tokenization on WikiText-103 (BPE, WordPiece, Unigram at 5,000 to 1,000,000 tokens) but report no correlation statistic and no character n-gram [1]. He, Zeng and Jiang fit log-log rank-frequency lines with R-squared and use BPE only [4]. The protein and English paper evaluates BPE only on English, with no Spearman and no character models [5]. The recursive BPE paper studies BPE only on IMDB, with no correlation and no unigram comparison [6]. "Revisiting the Optimality of Word Lengths" computes Spearman and Pearson at the word level using per-word surprisal from a 32,000-vocabulary UnigramLM model, sums subword surprisals, keeps the top 25,000 words and weights errors by frequency. It does not state how tied ranks are handled, describes no explicit length control, and does not compare BPE with unigram; it is the closest methodologically [7]. From search snippets only: a 2025 multilingual study finds frequent-word coverage differs between BPE and unigram [8], and a study of character and subword models on lexical decision finds character models perform well on frequent words [9].

Confounds. Word length correlates with frequency, and the frequency confound in language-model surprisal is an active topic [10][11].

Norms. Frequency floors: Bostrom and Durrett's unigram initialization keeps "all substrings occurring more than once in D (not crossing words)," and marks word starts with "_" [2]. Vocabulary-size control: SentencePiece's hard_vocab_limit option, when off, shrinks the output vocabulary to the largest size the data supports [12]. A forum thread reports that a requested Unigram vocabulary size could not be reproduced [13], and a 2025 paper attributes possible mismatch to a final pruning step that ignores token interactions [14]. No surveyed work reported tie handling, explicit length control, bootstrap conventions or minimum counts for word-type correlations.

Confidence. Moderate. The survey is not systematic: seven works were read in full text via HTML (several PDF fetches returned unreadable binary), and the remaining sources are search snippets. The verdict would change if a paper reported Spearman between a character model's per-word scores and held-out frequency under both tokenizers.

## Sources

[1] [Pragmatic Constraint on Distributional Semantics (Zhemchuzhina, Filippov, Yamshchikov)](https://arxiv.org/html/2211.11041v1) — Full text: WikiText-103; BPE, WordPiece and Unigram compared at 5,000 to 1,000,000 vocabulary sizes; Zipf-law token distribution across tokenizers; no Spearman/Pearson; no character n-gram.

[2] [Byte Pair Encoding is Suboptimal for Language Model Pretraining](https://arxiv.org/html/2004.03720v1) — Full text: English Wikipedia (2.5B words); BPE and unigram both at 20,000 tokens; tokens per word type and token frequency profiles; unigram initialization keeps substrings occurring more than once; no per-word correlation; no character n-gram.

[3] [Languini Kitchen paper (BPE and unigram rank-frequency comparison)](https://arxiv.org/html/2309.11197) — BPE vs unigram at 32,768 tokens on the Languini Books training split; rank-frequency plots only, 'almost identical frequency distribution'; no correlation; no character model. First ~100k characters read.

[4] [Pre-trained Models Perform the Best When Token Distributions Follow Zipf's Law](https://arxiv.org/html/2507.22543v1) (Yanjin He, Qingkai Zeng, Meng Jiang; 2025) — BPE only; Zipf alignment via least-squares fit of log-log rank-frequency with R-squared; no Spearman/Pearson; no unigram comparison; no character n-gram.

[5] [Linguistic Laws Meet Protein Sequences: A Comparative Analysis of Subword Tokenization Methods](https://arxiv.org/html/2411.17669) — BPE trained on English text; protein tokenizers 400 to 6,400 tokens; Zipf via log-log slopes; no Spearman; no character n-gram; unigram used only for protein experiments.

[6] [Recursive BPE merges and Zipf's law](https://arxiv.org/html/2601.03368) — BPE only, IMDB and 20 Newsgroups; OLS fits of Zipf exponents; no rank correlation; no unigram comparison; no character n-gram model.

[7] [Revisiting the Optimality of Word Lengths](https://arxiv.org/html/2312.03897) — Spearman and Pearson at word level for word-length hypotheses; per-word surprisal from a 32k UnigramLM model summing subword surprisals; top 25k words; frequency-weighted error; tie handling not stated; no explicit length control; does not compare BPE with unigram.

[8] [Tokenization Impacts Multilingual Language Modeling: Assessing Vocabulary Allocation and Overlap Across Languages](https://arxiv.org/pdf/2305.17179) — Search snippet only: BPE vs unigram token frequency differences across languages; BPE vocabularies carry more frequent units.

[9] [Subword models struggle with word learning, but surprisal hides it](https://arxiv.org/html/2502.12835v2) — Search snippet only: character-level and subword models on forced-choice lexical decision; character models near-perfect on frequent words.

[10] [The Frequency Confound in Language-Model Surprisal and Metaphor Novelty](https://arxiv.org/pdf/2605.06506) — Search snippet only: frequency confound in LM surprisal; uses negative log frequency controls.

[11] [Disambiguatory Signals are Stronger in Word-initial Positions](https://arxiv.org/pdf/2102.02183) — Search snippet only: position and word length confound in positional surprisal analyses; word length correlates with frequency.

[12] [SentencePiece Training Options](https://google.github.io/sentencepiece/doc/options/) — Search snippet only: hard_vocab_limit option; when false, training shrinks the output vocabulary to the largest size the data supports.

[13] [Unigram vocab_size doesn't fit (Hugging Face forum)](https://discuss.huggingface.co/t/unigram-vocab-size-doesnt-fit/26856) — Search snippet only: a requested Unigram vocabulary size could not be reproduced in the tokenizers library.

[14] [Which Pieces Does Unigram Tokenization Really Need?](https://arxiv.org/pdf/2512.12641) — Search snippet only: Unigram pruning to about 1.1 times target, then a final selection step that prunes lowest-probability tokens regardless of interactions; plausible source of size mismatch.

## Verification

Numbered citations resolve to unique listed sources. Passage checks test text occurrence, not claim truth or entailment. Author/year metadata and locators are not independently verified. Details: `research_verification.json`.

No optional exact passages supplied; no passage checks performed.

## Follow-up Questions

- Does any work report a per-word Spearman between a character n-gram's scores and held-out frequency under both BPE and unigram at matched vocabulary, and does it control for word length?
- Is the final unigram vocabulary size reported after training, and does it match the requested size at 8k and 16k?
- Which bootstrap unit (word types or tokens), resample count and interval method do word-frequency correlation papers use, and what minimum word count do they apply?

---
*Generated by AI Inventor Pipeline*
