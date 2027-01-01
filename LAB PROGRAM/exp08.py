import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color(); rot=cv2.rotate(img,cv2.ROTATE_180)
h,w=rot.shape[:2]
print("Original dimensions (width x height):",img.shape[1],"x",img.shape[0])
print("Rotated dimensions (width x height):",w,"x",h)
run_experiment(8,"Rotate 180 degrees clockwise and verify dimensions",[(img,"Original",None),(rot,f"Rotated: {w} x {h}",None)])
