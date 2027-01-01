import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color()
half=cv2.resize(img,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
double=cv2.resize(img,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
run_experiment(7,"Resize image to half and twice its dimensions",[(img,"Original",None),(half,"Half size",None),(double,"Double size",None)])
