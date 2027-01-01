import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import *
img=load_color()
b,g,r=cv2.split(img)
fig,axs=plt.subplots(2,3,figsize=(12,7))
for ax,im,title,cmap in [(axs[0,0],img,"Original",None),(axs[0,1],r,"Red channel","gray"),(axs[0,2],g,"Green channel","gray"),(axs[1,0],b,"Blue channel","gray")]:
    if cmap: ax.imshow(im,cmap=cmap)
    else: ax.imshow(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
    ax.set_title(title); ax.axis("off")
for ax,ch,col,title in [(axs[1,1],r,"r","Red histogram"),(axs[1,2],g,"g","Green histogram")]:
    ax.hist(ch.ravel(),256,[0,256],color=col); ax.set_title(title)
out=OUTPUT_ROOT/"Experiment_06"; out.mkdir(parents=True,exist_ok=True)
fig.tight_layout(); fig.savefig(out/"output.png",dpi=150); fig.savefig(out/"screenshot.png",dpi=150); plt.close(fig)
print("Experiment 06 completed.")
