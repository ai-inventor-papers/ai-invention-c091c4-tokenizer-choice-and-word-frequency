# How the survey was conducted

## Date

2026-12-21.

## Tools

The survey used the WebSearch tool in standard mode only. No API keys or environment variables were used. Pages were fetched with WebFetch.

## Searches

Eight searches were run in the following order:

1. "tokenization word frequency Spearman correlation character n-gram"
2. "BPE unigram segmentation log word frequency correlation"
3. "Zipf law subword vocabulary alignment tokenizer"
4. "word length confound word frequency language model surprisal"
5. "Kneser-Ney character n-gram word frequency prediction"
6. "lexical frequency character-level language model word-level correlation surprisal"
7. "SentencePiece unigram final vocabulary size differs from target vocab_size issue"
8. "BPE vs unigram tokenization word frequency per-word analysis tokenizer comparison"

## Full-text reads and failures

Seven works were read in full text. PDF URLs for papers 2309.11197, 2507.22543, 2411.17669, and 2312.03897 returned binary content that could not be parsed. Each was resolved by fetching the HTML version at the corresponding arxiv.org/html/ URL instead. The paper 2211.11041 was first read at its abstract page and then read in full via its HTML URL.

The Languini Kitchen paper (2309.11197) was read for its first roughly 100,000 characters. The EMNLP Zipf-alignment PDF and the ACL Findings 2020 version of Bostrom and Durrett were not read in full. Sources [8] through [14] were checked through search snippets only, not full text.

## How to retrace

Run each of the eight searches listed above in a standard web search tool. For each result that matches the source list in the main report, fetch the HTML version at arxiv.org/html/ followed by the paper identifier. Read each fetched page and check for the following terms: Spearman, Pearson, R-squared, character n-gram, BPE, unigram, word frequency, correlation, bootstrap, tied ranks, length control, minimum count, vocabulary size. Record for each work whether it reports a per-word correlation between a character n-gram score and held-out word frequency under both BPE and unigram tokenization at matched vocabulary size. The verdict is "open" if no such report is found.
