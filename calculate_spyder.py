import os
import spyder
from tabulate import tabulate

def load_rttm_as_list(path):
    segments = []
    with open(path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 8:
                # SPEAKER file_id 1 start_time duration <NA> <NA> speaker_name <NA>
                start = float(parts[3])
                duration = float(parts[4])
                end = start + duration
                speaker = parts[7]
                segments.append((speaker, start, end))
    return segments

def run_spyder_evaluation(ref_path, hyp_path):
    print(f"--- Spyder-DER Evaluation ---")
    print(f"Reference: {os.path.basename(ref_path)}")
    print(f"Hypothesis: {os.path.basename(hyp_path)}")
    print("-" * 30)

    ref_list = load_rttm_as_list(ref_path)
    hyp_list = load_rttm_as_list(hyp_path)
    
    metrics = spyder.DER(ref_list, hyp_list)
    
    results = [
        ["Metric", "Value"],
        ["Total DER", f"{metrics.der*100:.2f}%"],
        ["Miss", f"{metrics.miss*100:.2f}%"],
        ["False Alarm", f"{metrics.falarm*100:.2f}%"],
        ["Confusion", f"{metrics.conf*100:.2f}%"],
        ["Duration (sec)", f"{metrics.duration:.2f}"]
    ]
    
    print(tabulate(results, headers="firstrow", tablefmt="fancy_grid"))

if __name__ == "__main__":
    base_path = "/Users/cleveres_tidiot/Documents/Vocab_AI/DER/RTTMS"
    ref_rttm = os.path.join(base_path, "GT_1.rttm")
    hyp_rttm = os.path.join(base_path, "DEEPGRAM_1.rttm")
    
    if os.path.exists(ref_rttm) and os.path.exists(hyp_rttm):
        run_spyder_evaluation(ref_rttm, hyp_rttm)
    else:
        print("Error: RTTM files not found.")
