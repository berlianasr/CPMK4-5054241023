from pathlib import Path

import pandas as pd

from pipeline import survey

ROOT = Path(__file__).resolve().parent
response_file = ROOT / "outputs" / "Evaluasi Visual Hasil Image Matting & Compositing (Responses) - Form Responses 1.csv"
raw = pd.read_csv(response_file, encoding="utf-8-sig")
answers = raw.iloc[:, 1:5]
if answers.shape[1] != 4:
    raise ValueError(f"Dibutuhkan 4 pertanyaan, ditemukan {answers.shape[1]}.")
if answers.isna().any().any():
    raise ValueError("Ada respons kosong; periksa kembali ekspor Google Form.")

pairs = ["p01", "p02", "p03", "p04"]
rows = []
for respondent, values in enumerate(answers.itertuples(index=False, name=None), start=1):
    for pair, value in zip(pairs, values):
        label = str(value).strip().upper()
        if label not in {"A", "B", "C", "D"}:
            raise ValueError(f"Pilihan tidak valid untuk responden {respondent}, {pair}: {value!r}")
        rows.append({"respondent": respondent, "pair": pair, "label": label})

votes = pd.DataFrame(rows)
votes.to_csv(ROOT / "data" / "votes.csv", index=False)
survey(pd.read_csv(ROOT / "data" / "pairs.csv"))

print(f"Respons diproses: {len(answers)}; jumlah suara: {len(votes)}")
print(pd.read_csv(ROOT / "outputs" / "votes_summary.csv").to_string())
