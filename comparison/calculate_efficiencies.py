"""Recalculate the Round C verification table from the three power summaries."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASES = {"C2.1": "C_2.1", "C2.2": "C_2.2"}
MODELS = {"tracer": "Tracer", "soltrace": "SolTrace", "bmcrt": "GPU BMCRT"}
POWER = (
    "Qall (kW)", "Qshade+cos (kW)", "Qblock (kW)", "Qfield_abs (kW)",
    "Qspil (kW)", "Qrefl (kW)", "Qabs (kW)",
)
METRICS = ("Eta_cos_sha", "Eta_blo", "Eta_int", "Eta_opt")


def read_cases(model):
    path = ROOT / "results" / model / "summary.csv"
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            key = row["Case name"]
            if key in CASES.values():
                if key in records:
                    raise ValueError(f"Duplicate case {key} in {path}")
                records[key] = tuple(float(row[name]) for name in POWER)
    if set(records) != set(CASES.values()):
        raise ValueError(f"Missing C2.1 or C2.2 in {path}")
    return records


def efficiencies(power):
    total, cosine_shade_loss, blocking_loss, mirror_abs, spill, reflected, absorbed = power
    after_shading = total - cosine_shade_loss
    after_reflection = after_shading - mirror_abs
    receiver_incident = absorbed + reflected
    return (
        100 * after_shading / total,
        100 * (1 - blocking_loss / after_reflection),
        100 * receiver_incident / (receiver_incident + spill),
        100 * receiver_incident / total,
    )


def main():
    series = {model: read_cases(model) for model in MODELS}
    output = ROOT / "comparison" / "Optical_efficiency_comparison.csv"
    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["Case", "Model", *(f"{m}_pct" for m in METRICS),
                         *(f"{m}_vs_SolTrace_pp" for m in METRICS),
                         *(f"{m}_vs_Tracer_pp" for m in METRICS)])
        for label, key in CASES.items():
            results = {model: efficiencies(data[key]) for model, data in series.items()}
            for model, values in results.items():
                delta = []
                if model == "bmcrt":
                    for reference in ("soltrace", "tracer"):
                        delta.extend(f"{a - b:.8f}" for a, b in zip(values, results[reference]))
                else:
                    delta = [""] * (2 * len(METRICS))
                writer.writerow([label, MODELS[model], *(f"{v:.8f}" for v in values), *delta])
    print(output)


if __name__ == "__main__":
    main()
