import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color(); roi=img[55:190,45:210].copy()
run_experiment(10,"Extract and save a selected ROI",[(img,"Original image",None),(roi,"Extracted ROI",None)], [("roi_saved.png",roi)])
