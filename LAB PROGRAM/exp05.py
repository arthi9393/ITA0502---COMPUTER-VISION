import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color(); gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
run_experiment(5,"Convert colour image to grayscale",[(img,"Colour image",None),(gray,"Grayscale","gray")])
