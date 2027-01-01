import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
path=make_sample(); img=cv2.imread(path)
if img is None: raise RuntimeError("Image loading failed")
h,w=img.shape[:2]; channels=1 if img.ndim==2 else img.shape[2]
print("Image loaded successfully"); print("Width:",w); print("Height:",h); print("Channels:",channels)
run_experiment(9,"Read image and display image properties",[(img,f"Width={w}, Height={h}, Channels={channels}",None)])
