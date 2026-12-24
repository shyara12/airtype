"""Offline change detection on rectangular frames of channel magnitudes."""

import json
from math import isfinite
from statistics import median


def detect(frames, baseline=8, threshold=.08):
    if not 2 <= baseline < len(frames) or threshold <= 0:
        raise ValueError("Need calibration frames, an observation and a positive threshold")
    width = len(frames[0])
    if width < 3 or any(len(row) != width or any(
            not isfinite(x) or x < 0 for x in row) for row in frames):
        raise ValueError("Expected consistent, nonnegative subcarrier magnitudes")
    reference = [median(column) for column in zip(*frames[:baseline])]
    if min(reference) <= 0:
        raise ValueError("Calibration contains a dead subcarrier")
    result = []
    consecutive = 0
    for t, row in enumerate(frames[baseline:], baseline):
        if not any(row):
            result.append(dict(frame=t, score=None, state="dropout"))
            consecutive = 0
            continue
        ratios = [x / base for x, base in zip(row, reference)]
        shift = median(ratios)
        score = median(abs(r - shift) for r in ratios)
        consecutive = consecutive + 1 if score >= threshold else 0
        state = "change" if consecutive >= 3 else "candidate" if consecutive else "quiet"
        result.append(dict(frame=t, score=round(score, 4), state=state))
    return result


def experiment():
    results = []
    for label in ("Still", "Gain shift", "Brief flicker", "Movement", "Signal lost"):
        frames = []
        for t in range(40):
            row = [100 + (t * 7 + k * 3) % 5 for k in range(8)]
            if 18 <= t < 30:
                if label == "Gain shift":
                    row = [x * 1.5 for x in row]
                if label == "Movement" or (label == "Brief flicker" and t == 18):
                    row = [x + (-1) ** (t + k) * (12 + t % 7) for k, x in enumerate(row)]
                if label == "Signal lost":
                    row = [0] * 8
            frames.append(row)
        results.append(dict(label=label, trace=detect(frames)))
    return results


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2))
