"""Step 1: build the four disjoint article slices, validation and test text (NFKC-normalized)."""
import json, re, unicodedata, hashlib
from pathlib import Path
import numpy as np
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent
COMMIT = "b08601e04326c79dfdd32d625aee71d232d685c3"
REPO = "Salesforce/wikitext"
SUB = "wikitext-103-raw-v1"


def fetch(fname):
    """Download one parquet file at the pinned commit through the Hub cache (HF_HOME is honoured)."""
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(REPO, f"{SUB}/{fname}", repo_type="dataset", revision=COMMIT))
HEADING = re.compile(r"^ = [^=].* = $")
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

def read_lines(fnames):
    out = []
    for f in fnames:
        out.extend(pq.read_table(fetch(f)).column("text").to_pylist())
    return out

def split_articles(lines):
    arts, cur = [], []
    for ln in lines:
        ln = ln.rstrip("\n")
        if HEADING.match(ln) and cur:
            arts.append(cur); cur = []
        cur.append(ln)
    if cur:
        arts.append(cur)
    return arts

def nfkc_text(lines):
    return unicodedata.normalize("NFKC", "\n".join(lines)) + "\n"

if __name__ == "__main__":
    train_lines = read_lines(["train-00000-of-00002.parquet", "train-00001-of-00002.parquet"])
    arts = split_articles(train_lines)
    n = len(arts)
    print("train lines", len(train_lines), "articles", n)
    # sanity: articles start with a level-1 heading
    perm = np.random.default_rng(0).permutation(n)
    slices = {"lm_A": perm[0:1164], "lm_B": perm[1164:2328], "tail_A": perm[2328:4068], "tail_B": perm[4068:5808]}
    sets = {k: set(v.tolist()) for k, v in slices.items()}
    keys = list(sets)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            assert not (sets[keys[i]] & sets[keys[j]]), (keys[i], keys[j])
    info = {"n_articles": n, "slice_sizes": {k: len(v) for k, v in slices.items()}}
    for k, idx in slices.items():
        lines = []
        for a in idx.tolist():
            lines.extend(arts[a])
        txt = nfkc_text(lines)
        (DATA / f"{k}.txt").write_text(txt, encoding="utf-8")
        info[k + "_chars"] = len(txt)
        print(k, len(txt))
    for name, files in [("valid", ["validation-00000-of-00001.parquet"]), ("test", ["test-00000-of-00001.parquet"])]:
        lines = read_lines(files)
        txt = nfkc_text(lines)
        (DATA / f"{name}.txt").write_text(txt, encoding="utf-8")
        info[name + "_chars"] = len(txt)
    # alphabet (fixed across draws): word characters of the full normalized train, validation and test text,
    # plus the symbols '|', ' ' and '#'. Stored as a small JSON list instead of the full training text.
    chars = set()
    for txt in [nfkc_text(train_lines), (DATA / "valid.txt").read_text(encoding="utf-8"),
                (DATA / "test.txt").read_text(encoding="utf-8")]:
        chars |= set(c for c in set(txt) if re.fullmatch(r"[^\W_]|'", c))
    chars |= {"|", " ", "#"}
    (DATA / "alphabet.json").write_text(json.dumps(sorted(chars), ensure_ascii=False), encoding="utf-8")
    info["alphabet_size"] = len(chars)
    info["commit"] = COMMIT
    (ROOT / "results" / "data_info.json").write_text(json.dumps(info, indent=2))
    print(json.dumps(info, indent=2))
