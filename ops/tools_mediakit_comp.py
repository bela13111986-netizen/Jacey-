import cv2,numpy as np,glob,subprocess
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
D='/tmp/claude-0/s/430902471402/scratchpad/comp/'
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=D+'seg.tflite'),output_confidence_masks=True))
fs=sorted(glob.glob(D+'f*.png')); N=len(fs); FPS=24
W,H=720,1280
shot=cv2.imread('/home/user/Jacey-/assets/refs_incoming/mediakit/jacey_profile_screenshot_2026-12-25.png')
sc=W/shot.shape[1]; shot=cv2.resize(shot,(W,int(round(shot.shape[0]*sc))),interpolation=cv2.INTER_AREA)
Y0=100; bg=shot[Y0:Y0+H].astype(np.float32)
AV=np.array([176*sc,555*sc-Y0])
eL=np.median(np.stack([cv2.imread(f) for f in fs[50:70]]).astype(np.float32),0)
eR=np.median(np.stack([cv2.imread(f) for f in fs[38:50]]).astype(np.float32),0)
early=eR.copy(); early[:, :240]=eL[:, :240]
ev=early.max(2)
pre=np.median(np.stack([cv2.imread(f) for f in fs[132:180:2]]).astype(np.float32),0)
def alpha(bgr,i):
    hsv=cv2.cvtColor(bgr,cv2.COLOR_BGR2HSV).astype(np.float32)
    s=hsv[...,1]/255; v=hsv[...,2]/255
    m=np.maximum(np.clip((s-0.30)/0.12,0,1)*np.clip((v-0.25)/0.1,0,1), np.clip((0.33-v)/0.08,0,1))
    r=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)))
    p=np.squeeze(r.confidence_masks[0].numpy_view()).astype(np.float32)
    m=np.maximum(m,np.clip((p-0.25)/0.4,0,1))
    if i>=int(9.3*FPS):
        d=np.abs(bgr.astype(np.float32)-pre).max(2)
        dm=np.clip((d-28)/25,0,1); dm[:, :int(0.55*bgr.shape[1])]=0
        m=np.maximum(m,dm)
    if i>=int(3.0*FPS):
        h,w=v.shape; band=np.zeros((h,w),np.float32)
        band[:int(0.22*h)]=1; band[int(0.82*h):]=1; band[:,:int(0.22*w)]=1; band[:,int(0.78*w):]=1
        lit=np.clip((bgr.astype(np.float32).max(2)-ev-10)/20,0,1)*band
        warm=np.clip((v-0.80)/0.08,0,1)*np.clip((s-0.12)/0.08,0,1)
        m=np.maximum(m,np.maximum(lit,warm))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
    return cv2.GaussianBlur(m,(5,5),0)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','/home/user/Jacey-/renders/mediakit/mediakit_profile_lights_montage_v1_2026-12-25.mp4'],stdin=subprocess.PIPE)
for i,f in enumerate(fs):
    src=cv2.imread(f); a=alpha(src,i)
    fg=cv2.resize(src,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    A=cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
    t=i/FPS
    if t<1.6:
        e=ease(t/1.6); s=0.15+0.85*e
        ys,xs=np.nonzero(A>0.5); c=np.array([xs.mean(),ys.mean()]) if len(xs) else AV
        tgt=AV*(1-e)+c*e
        M=np.array([[s,0,tgt[0]-s*c[0]],[0,s,tgt[1]-s*c[1]]],np.float32)
        fg=cv2.warpAffine(fg,M,(W,H)); A=cv2.warpAffine(A,M,(W,H))
    out=fg*A[...,None]+bg*(1-A[...,None])
    p.stdin.write(np.clip(out,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
