import os
from pyannote.metrics.diarization import DiarizationErrorRate
from pyannote.core import Annotation, Segment
from tabulate import tabulate

def load_rttm_as_pyannote(path):
    annotation = Annotation()
    with open(path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 8:
                start = float(parts[3])
                duration = float(parts[4])
                speaker = parts[7]
                annotation[Segment(start, start + duration)] = speaker
    return annotation

def run_pyannote_evaluation(ref_path, hyp_path):
    print(f"--- Pyannote-DER Evaluation ---")
    print(f"Reference: {os.path.basename(ref_path)}")
    print(f"Hypothesis: {os.path.basename(hyp_path)}")
    print("-" * 30)

    ref_ann = load_rttm_as_pyannote(ref_path)
    hyp_ann = load_rttm_as_pyannote(hyp_path)
    
    # 0ms collar
    metric_0 = DiarizationErrorRate(collar=0.0, skip_overlap=False)
    results_0 = metric_0(ref_ann, hyp_ann, detailed=True)
    
    # 250ms collar
    metric_250 = DiarizationErrorRate(collar=0.250, skip_overlap=False)
    results_250 = metric_250(ref_ann, hyp_ann, detailed=True)

    def get_row(label, key, res0, res250, is_percent=True, is_already_ratio=False):
        val0 = res0[key]
        val250 = res250[key]
        if is_percent:
            if is_already_ratio:
                p0 = val0 * 100
                p250 = val250 * 100
            else:
                total0 = res0['total']
                total250 = res250['total']
                p0 = (val0 / total0 * 100) if total0 > 0 else 0
                p250 = (val250 / total250 * 100) if total250 > 0 else 0
            return [label, f"{p0:.2f}%", f"{p250:.2f}%"]
        else:
            return [label, f"{val0:.2f}", f"{val250:.2f}"]

    table = [
        ["Metric", "0ms Collar", "250ms Collar"],
        get_row("Total DER", "diarization error rate", results_0, results_250, is_already_ratio=True),
        get_row("Miss", "missed detection", results_0, results_250),
        get_row("False Alarm", "false alarm", results_0, results_250),
        get_row("Confusion", "confusion", results_0, results_250),
        get_row("Total Speech (sec)", "total", results_0, results_250, is_percent=False)
    ]

    print(tabulate(table, headers="firstrow", tablefmt="fancy_grid"))

if __name__ == "__main__":
    base_path = "/Users/cleveres_tidiot/Documents/Vocab_AI/DER/RTTMS"
    ref_rttm = os.path.join(base_path, "GT_1.rttm")
    hyp_rttm = os.path.join(base_path, "DEEPGRAM_1.rttm")
    
    if os.path.exists(ref_rttm) and os.path.exists(hyp_rttm):
        run_pyannote_evaluation(ref_rttm, hyp_rttm)
    else:
        print("Error: RTTM files not found.")
