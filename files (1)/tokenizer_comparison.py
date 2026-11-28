# # Task 2: Tokenizer Comparison (BPE vs WordPiece vs SentencePiece)
# 
# **Goal:** train three tokenizers on the *same* small corpus and compare how they split the same sentences.
# 
# | Tokenizer | Library | Marker for word pieces |
# |---|---|---|
# | BPE (Byte Pair Encoding) | Hugging Face `tokenizers` | none (words split by pre-tokenizer) |
# | WordPiece | Hugging Face `tokenizers` | `##` before continuation pieces |
# | SentencePiece (Unigram) | `sentencepiece` | `▁` before the start of a word |

# Run this once if the libraries are missing
# pip install tokenizers sentencepiece pandas matplotlib

import os
import pandas as pd
import matplotlib.pyplot as plt
from tokenizers import Tokenizer, models, trainers, pre_tokenizers
import sentencepiece as spm

CORPUS = "corpus.txt"
VOCAB_SIZE = 300   # kept small because the corpus is small

with open(CORPUS, encoding="utf-8") as f:
    lines = [l.strip() for l in f if l.strip()]
print("Sentences in corpus:", len(lines))
print("Example:", lines[0])

# ## 1. Train BPE

bpe = Tokenizer(models.BPE(unk_token="[UNK]"))
bpe.pre_tokenizer = pre_tokenizers.Whitespace()
bpe_trainer = trainers.BpeTrainer(vocab_size=VOCAB_SIZE, special_tokens=["[UNK]"])
bpe.train([CORPUS], bpe_trainer)
print("BPE vocab size:", bpe.get_vocab_size())

# ## 2. Train WordPiece

wp = Tokenizer(models.WordPiece(unk_token="[UNK]"))
wp.pre_tokenizer = pre_tokenizers.Whitespace()
wp_trainer = trainers.WordPieceTrainer(vocab_size=VOCAB_SIZE, special_tokens=["[UNK]"])
wp.train([CORPUS], wp_trainer)
print("WordPiece vocab size:", wp.get_vocab_size())

# ## 3. Train SentencePiece (Unigram model)

spm.SentencePieceTrainer.train(
    input=CORPUS,
    model_prefix="sp_model",
    vocab_size=VOCAB_SIZE,
    model_type="unigram",
    hard_vocab_limit=False,   # avoids an error if the corpus is too small for the vocab size
)
sp = spm.SentencePieceProcessor(model_file="sp_model.model")
print("SentencePiece vocab size:", sp.get_piece_size())

# ## 4. Helper functions: one common interface for all three

def tokenize_bpe(text):
    return bpe.encode(text).tokens

def tokenize_wp(text):
    return wp.encode(text).tokens

def tokenize_sp(text):
    return sp.encode(text, out_type=str)

TOKENIZERS = {
    "BPE": tokenize_bpe,
    "WordPiece": tokenize_wp,
    "SentencePiece": tokenize_sp,
}

def count_unknown(tokens):
    return sum(1 for t in tokens if t in ("[UNK]", "<unk>"))

# ## 5. Test sentences
# The first two are close to the training corpus. The others contain **rare or unseen words**,
# which is where tokenizers behave differently.

test_sentences = [
    "Tokenization is the first step in processing text.",
    "Machine learning models learn patterns from data.",
    "Unbelievably, the transformer outperformed expectations.",
    "Supercalifragilisticexpialidocious is a very long word.",
    "ChatGPT and LLMs are trending in 2026!",
    "Chennai monsoon vibes are the best",
]

for s in test_sentences:
    print("\nSENTENCE:", s)
    for name, fn in TOKENIZERS.items():
        print(f"  {name:14}", fn(s))

# ## 6. Comparison table

rows = []
for s in test_sentences:
    row = {"Sentence": s[:40] + ("..." if len(s) > 40 else "")}
    for name, fn in TOKENIZERS.items():
        toks = fn(s)
        row[f"{name} tokens"] = len(toks)
        row[f"{name} [UNK]"] = count_unknown(toks)
    rows.append(row)

df = pd.DataFrame(rows)
df

summary = pd.DataFrame({
    "Tokenizer": list(TOKENIZERS.keys()),
    "Vocab size": [bpe.get_vocab_size(), wp.get_vocab_size(), sp.get_piece_size()],
    "Avg tokens per test sentence": [
        sum(len(fn(s)) for s in test_sentences) / len(test_sentences)
        for fn in TOKENIZERS.values()
    ],
    "Total [UNK] on test set": [
        sum(count_unknown(fn(s)) for s in test_sentences)
        for fn in TOKENIZERS.values()
    ],
})
summary

plt.figure(figsize=(6, 4))
plt.bar(summary["Tokenizer"], summary["Avg tokens per test sentence"])
plt.ylabel("Average tokens per sentence")
plt.title("Token count by tokenizer (lower = more compact)")
plt.tight_layout()
plt.savefig("token_counts.png", dpi=150)
plt.show()

# ## 7. Look inside: sample of each vocabulary

print("BPE        :", list(bpe.get_vocab().keys())[:25])
print("WordPiece  :", list(wp.get_vocab().keys())[:25])
print("SentencePc :", [sp.id_to_piece(i) for i in range(25)])

# ## 8. Observations (fill in after running the notebook)
# 
# Write 4 to 5 sentences using **your own output**. Things to look at:
# 
# 1. Which tokenizer used the fewest tokens on average?
# 2. Which tokenizer produced `[UNK]` on the unusual sentences (emoji-free but unusual words, numbers, punctuation)?
# 3. How do the markers differ? (`##` in WordPiece, `▁` in SentencePiece, nothing in BPE.)
# 4. How did each one split the very long rare word?
# 
# **Background to help you explain the results**
# 
# - **BPE** starts from characters and repeatedly merges the most *frequent* pair of symbols.
# - **WordPiece** is similar, but chooses the merge that most increases the *likelihood* of the training data. BERT uses it.
# - **SentencePiece** works on raw text (it treats the space as the symbol `▁`), so it does not depend on a separate word-splitting step and works for languages without spaces. The Unigram model starts with a big vocabulary and prunes it down.
# - With a very small corpus and vocab, all three break unseen words into many small pieces. Real models train on huge corpora with vocabularies of 30k to 100k+.

