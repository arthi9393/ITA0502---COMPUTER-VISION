import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img = load_color()
size = (720,540)
near = cv2.resize(img,size,interpolation=cv2.INTER_NEAREST)
linear = cv2.resize(img,size,interpolation=cv2.INTER_LINEAR)
cubic = cv2.resize(img,size,interpolation=cv2.INTER_CUBIC)
run_experiment(3, "Nearest-neighbour, bilinear and bicubic resizing", [(img,"Original",None),(near,"Nearest neighbour",None),(linear,"Bilinear",None),(cubic,"Bicubic",None)])
