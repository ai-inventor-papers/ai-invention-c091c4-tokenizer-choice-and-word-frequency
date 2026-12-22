# Pre-registration: tokenizer gap in character n-gram word-frequency prediction

Date: 2026-12-21 (written before any draw is run)

## Question

Does the choice of sub-word tokenizer change how well a character-level language model predicts held-out word frequency? The two tokenizers are BPE and unigram, both trained with HuggingFace tokenizers 0.21.1 using Whitespace pre-tokenization, at matched vocabulary sizes of 8000 and 16000. The language model is an interpolated Kneser-Ney 5-gram over character sequences within each sub-word piece. The prediction target is the Spearman rank correlation (rho) between per-word log-probability under the model and log tail count in a held-out word-frequency list. The metric of interest is d = rho(BPE) minus rho(unigram) on the same set of word types. A negative d means unigram tokenization yields a better correlation.

## Primary metric

Order-5 total-score d at vocabulary sizes 8000 and 16000.

## Replication rule

A draw replicates the 16k gap if d is at or below -0.02 and the 95 percent percentile bootstrap confidence interval excludes zero. The 8k verdict is the mean d across draws, with mean absolute d compared against 0.02.

## Secondary metrics

Three additional d values are computed at each vocabulary size:

- Partial d, the Spearman correlation controlling for piece count and word length through residual correlation.
- Per-symbol d, computed from total score divided by the number of scored symbols (string length plus one end symbol).
- Order-3 variants of all metrics above.

## Discount selection

Kneser-Ney discount is selected on the official WikiText-103 validation split only, never on the tail data. The primary grid is {0.5, 0.6, 0.7, 0.8, 0.9}. A sensitivity grid of {0.10, 0.15, 0.20, ..., 0.95, 0.99} runs on draw 0 at order 5 only.

## Data

Source: Salesforce/wikitext, configuration wikitext-103-raw-v1, dataset revision SHA b08601e04326c79dfdd32d625aee71d232d685c3. Text is NFKC-normalized without lowercasing. Articles are split at title lines matching the pattern `^ = [^=].* = \s*$`. Empty lines are dropped.

## Draws

Three disjoint draws indexed k in {0, 1, 2}. Each draw samples from the pool of training articles not used by earlier draws, with random.Random(k) as the random source. Each draw produces a language-model stream of at least 20 million normalized characters and a tail of at least 5 million word tokens. A word is a maximal run matching `[^\W_]+(?:'[^\W_]+)*`.

## Pilot sizes

1 MB and 5 MB of draw 0's language-model stream, taken in article order.

## Bootstrap

Paired bootstrap over word types, 2000 resamples, seed 20260101, with percentile 95 percent confidence intervals.

## Vocabulary sizes

8000 and 16000, matched across the two tokenizers.

## Audit steps

Two checks run after each draw:

- Placebo test: tail counts are permuted across word types with a fixed seed, and d is recomputed. A large placebo d would indicate a confound unrelated to the model scores.
- Independent re-derivation: draw 0's 16k order-5 d is recomputed from the saved per-type table and compared with the pipeline output.

## Reproduction check

Draw 0 d is expected to fall near -0.0139 at 8k and -0.0281 at 16k, based on prior run reference values. The tolerance is 0.005 in absolute terms. A miss outside that tolerance is reported in run_log.txt, not tuned away.

## Scope and limitations

The threshold of 0.02 is inherited from the prior plan with no power analysis. Three draws give a rough spread, not a formal confidence bound. The claim is restricted to English WikiText-103, a corpus of Wikipedia text. No other language or domain is covered.

## Deviation rule

This file is not edited after the first draw runs. Any change is logged as a deviation with a reason in run_log.txt.
