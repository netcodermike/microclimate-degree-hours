import math


def valid_number(value):
    return type(value) in (int, float) and math.isfinite(value)


def positive_area(width, low, high):
    if high <= 0:
        return 0
    if low >= 0:
        return width * (low / 2 + high / 2)
    # Scale the crossing ratio to avoid squaring large temperatures or
    # subtracting two large values of opposite sign.
    scale = max(-low, high)
    high_scaled = high / scale
    positive_fraction = high_scaled / (high_scaled - low / scale)
    return width * (positive_fraction / 2) * high


def analyze(data):
    base, samples = data["base"], data["samples"]
    if not valid_number(base) or not isinstance(samples, list) or len(samples) < 2:
        raise ValueError("A finite numeric threshold and two samples are required")
    if any(not isinstance(sample, list) or len(sample) != 2 or not all(map(valid_number, sample)) for sample in samples):
        raise ValueError("Each sample needs two finite numeric values")
    above, below = [], []
    for (start, before), (end, after) in zip(samples, samples[1:]):
        width = end - start
        if width <= 0 or not math.isfinite(width):
            raise ValueError("Sample times must strictly increase")
        low, high = sorted((before - base, after - base))
        if not math.isfinite(low) or not math.isfinite(high):
            raise ValueError("Temperature difference is outside the supported range")
        above.append(positive_area(width, low, high))
        below.append(positive_area(width, -high, -low))
    above_total, below_total = math.fsum(above), math.fsum(below)
    if not math.isfinite(above_total) or not math.isfinite(below_total):
        raise ValueError("Integrated temperature is outside the supported range")
    return {
        "degree_hours": round(above_total, 6),
        "intervals": [round(area, 6) for area in above],
        "degree_hours_below": round(below_total, 6),
        "intervals_below": [round(area, 6) for area in below],
    }


if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
