import os
import spyder
from pyannote.metrics.diarization import DiarizationErrorRate
from pyannote.core import Annotation, Segment
import pprint

def load_rttm_as_list(path):
    segments = []
    with open(path, 'r') as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) >= 8:
                start = float(parts[3])
                duration = float(parts[4])
                end = start + duration
                speaker = parts[7]
                segments.append((speaker, start, end))
    return segments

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

def debug_raw_dump(ref_path, hyp_path):
    print("=== RAW DUMP OF DER METRICS ===")
    
    # 1. Spyder
    ref_list = load_rttm_as_list(ref_path)
    hyp_list = load_rttm_as_list(hyp_path)
    spyder_metrics = spyder.DER(ref_list, hyp_list)
    print("\n[Spyder-DER RAW OBJECT]")
    print(f"der: {spyder_metrics.der}")
    print(f"miss: {spyder_metrics.miss}")
    print(f"falarm: {spyder_metrics.falarm}")
    print(f"conf: {spyder_metrics.conf}")
    print(f"duration: {spyder_metrics.duration}")

    # 2. Pyannote
    ref_ann = load_rttm_as_pyannote(ref_path)
    hyp_ann = load_rttm_as_pyannote(hyp_path)
    der_metric = DiarizationErrorRate(collar=0.25, skip_overlap=True)
    pyannote_dict = der_metric(ref_ann, hyp_ann, detailed=True)
    
    print("\n[Pyannote-DER RAW DICTIONARY (results for 0ms collar)]")
    pprint.pprint(pyannote_dict)

if __name__ == "__main__":
    base_path = "/Users/cleveres_tidiot/Documents/Vocab_AI/DER/RTTMS"
    ref_rttm = os.path.join(base_path, "GT_1.rttm")
    hyp_rttm = os.path.join(base_path, "DEEPGRAM_1.rttm")
    debug_raw_dump(ref_rttm, hyp_rttm)
