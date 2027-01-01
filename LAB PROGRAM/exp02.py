import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img = load_color()
out = img.copy()
roi = img[55:190, 45:190].copy()
out[205:340, 270:415] = cv2.resize(roi,(145,135))
run_experiment(2, "Select, copy and paste a rectangular ROI", [(img,"Original",None),(roi,"Selected ROI",None),(out,"ROI pasted elsewhere",None)])
