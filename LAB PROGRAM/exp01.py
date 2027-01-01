import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img = load_color()
a = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
b = cv2.rotate(img, cv2.ROTATE_180)
c = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
run_experiment(1, "Rotate image by 90, 180 and 270 degrees", [(img,"Original",None),(a,"90 degrees",None),(b,"180 degrees",None),(c,"270 degrees",None)])
