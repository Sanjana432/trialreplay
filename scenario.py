from analysis import Pair, analyze

FIXTURES = {
    "consistent": [Pair(f"B{i+1:02}", base, base+change) for i,(base,change) in enumerate(zip(
        [71,160,92,144,80,122,107,165,98,140],[-8,-12,-6,-10,-9,-3,-11,-7,-4,-10],strict=True))],
    "mixed": [Pair(f"B{i+1:02}", base, base+change) for i,(base,change) in enumerate(zip(
        [87,153,128,91,118,102,160,107,142,89],[-23,-13,8,0,12,9,21,-6,3,-5],strict=True))],
}


def run(inputs):
    fixture, mode = inputs.get("fixture"), inputs.get("mode")
    if fixture not in FIXTURES or mode not in ("all","drop"):
        raise ValueError("Choose a bundled benchmark and sensitivity mode.")
    rows = FIXTURES[fixture]
    omitted = max(rows,key=lambda pair: abs(pair.delta)) if mode == "drop" else None
    result = analyze(pair for pair in rows if pair != omitted)
    low, high = (float(value) for value in result.bootstrap)
    return {
        "summary":f"Sensitivity run omits {omitted.name}, the largest absolute delta." if omitted else
                  "All pairs are included. A negative change means the candidate was faster.",
        "metrics":[["Mean delta",f"{float(result.mean):+.2f} ms"],["Exact two-sided p",f"{float(result.p_value):.4f}"],
                   ["Bootstrap interval",f"{low:+.1f} to {high:+.1f} ms"],["Included blocks",len(result.pairs)]],
        "chart":{"title":"Paired change by benchmark block (ms)","points":[
            {"label":p.name,"value":p.delta,"detail":f"{p.name} · {p.baseline} ms → {p.candidate} ms"} for p in result.pairs]},
        "table":{"title":"Benchmark evidence","columns":["Block","Baseline (ms)","Candidate (ms)","Delta (ms)","Included"],
                 "rows":[[p.name,p.baseline,p.candidate,p.delta,"No" if p==omitted else "Yes"] for p in rows]},
    }
