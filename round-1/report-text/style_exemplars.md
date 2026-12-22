Sentence style of these field papers: medium-to-long sentences that set a short sentence against them, first person plural ("we") throughout, hedges used sparingly and only where the evidence is thin, and dense citation in the introduction and related-work passages. Passages below are verbatim from the full texts in `domain_corpus/` (PDF line breaks rejoined; no other change). They are exemplars of style only.

## Byte Pair Encoding is Suboptimal for Language Model Pretraining (Bostrom and Durrett, 2020)
URL: https://arxiv.org/abs/2004.03720

Abstract:
The success of pretrained transformer language models (LMs) in natural language processing has led to a wide range of pretraining setups. In particular, these models employ a variety of subword tokenization methods, most notably byte-pair encoding (BPE) (Sennrich et al., 2016; Gage, 1994), the WordPiece method (Schuster and Nakajima, 2012), and unigram language modeling (Kudo, 2018), to segment text. However, to the best of our knowledge, the literature does not contain a direct evaluation of the impact of tokenization on language model pretraining. We analyze differences between BPE and unigram LM tokenization, finding that the latter method recovers subword units that align more closely with morphology and avoids problems stemming from BPE's greedy construction procedure. We then compare the fine-tuned task performance of identical transformer masked language models pretrained with these tokenizations. Across downstream tasks and two languages (English and Japanese), we find that the unigram LM tokenization method matches or outperforms BPE. We hope that developers of future pretrained LMs will consider adopting the unigram LM method over the more prevalent BPE.

Introduction, opening paragraph after the first sentence:
In this work, we characterize the space of proposed subword tokenization algorithms and analyze the differences between the two methods with publicly available implementations: BPE (merging tokens based on bigram frequency) and unigram language modeling (pruning tokens based on unigram LM perplexity). While the vocabularies resulting from these schemes are heavily overlapping, we compare each method to reference morphological segmentations and find that the unigram LM method produces tokens better aligned with morphology. To understand whether this more natural tokenization leads to improved performance, we pretrain separate language models using the RoBERTa objective (Liu et al., 2019) with each tokenization for both English and Japanese, two typologically distant languages. On downstream tasks, we find a performance gap across tasks and languages, with the unigram LM method providing an improvement over BPE of up to 10% in our Japanese QA experiments, indicating the benefits of adopting this technique in the context of language model pretraining.

Section headings (partial, from the text as extracted): Abstract; 1 Introduction; 2 Algorithms.

## Neural Machine Translation of Rare Words with Subword Units (Sennrich, Haddow and Birch, 2016)
URL: https://arxiv.org/abs/1508.07909

Abstract:
Neural machine translation (NMT) models typically operate with a fixed vocabulary, but translation is an open-vocabulary problem. Previous work addresses the translation of out-of-vocabulary words by backing off to a dictionary. In this paper, we introduce a simpler and more effective approach, making the NMT model capable of open-vocabulary translation by encoding rare and unknown words as sequences of subword units. This is based on the intuition that various word classes are translatable via smaller units than words, for instance names (via character copying or transliteration), compounds (via compositional translation), and cognates and loanwords (via phonological and morphological transformations). We discuss the suitability of different word segmentation techniques, including simple character n-gram models and a segmentation based on the byte pair encoding compression algorithm, and empirically show that subword models improve over a back-off dictionary baseline for the WMT 15 translation tasks English→German and English→Russian by up to 1.1 and 1.3 BLEU, respectively.

Section headings (partial): 1 Introduction; 2 Neural Machine Translation; 3 Subword Translation (3.1 Related Work; 3.2 ...); 4 Evaluation (4.1 Subword statistics).

## Pragmatic Constraint on Distributional Semantics (Zhemchuzhina, Filippov and Yamshchikov, 2022)
URL: https://arxiv.org/abs/2211.11041

Abstract:
This paper studies the limits of language models' statistical learning in the context of Zipf's law. First, we demonstrate that Zipf-law token distribution emerges irrespective of the chosen tokenization. Second, we show that Zipf distribution is characterized by two distinct groups of tokens that differ both in terms of their frequency and their semantics. Namely, the tokens that have a one-to-one correspondence with one semantic concept have different statistical properties than those with semantic ambiguity. Finally, we demonstrate how these properties interfere with statistical learning procedures motivated by distributional semantics.

Section headings (from the text): Abstract; Introduction; Experiments; Pragma and Idea; Discussion; Conclusion; Limitations; References; Appendix.

## Outlines (for the publishable paper step)

- Byte Pair Encoding is Suboptimal for Language Model Pretraining (Bostrom and Durrett, 2020): Abstract; 1 Introduction; 2 Algorithms; the remaining headings were not recovered from the extracted text.
- Neural Machine Translation of Rare Words with Subword Units (Sennrich, Haddow and Birch, 2016): 1 Introduction; 2 Neural Machine Translation; 3 Subword Translation (3.1 Related Work, 3.2 Segmentation); 4 Evaluation (4.1 Subword statistics); the rest not recovered.
- Pragmatic Constraint on Distributional Semantics (Zhemchuzhina, Filippov and Yamshchikov, 2022): Abstract; Introduction; Experiments; Pragma and Idea; Discussion; Conclusion; Limitations; References; Appendix.
- Method organisation: by pipeline stage (segmentation, then model training, then scoring) in the two method-style papers.
- Results organisation: by research question and dataset, main comparison then descriptive analyses.
