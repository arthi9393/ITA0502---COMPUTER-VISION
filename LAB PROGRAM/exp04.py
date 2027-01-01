import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color()
rot=cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
rot=cv2.rotate(rot,cv2.ROTATE_180) # equivalent to 270 degrees clockwise
run_experiment(4,"Rotate exactly 270 degrees clockwise",[(img,"Original",None),(rot,"270 degrees clockwise",None)])
