import subprocess, json
R='/home/user/Jacey-/ops/renders/portofino97/'
P='eq=contrast=1.02,noise=alls=4:allf=t'
M='colorbalance=rs=0.05:gs=0.01:bs=-0.05:rm=0.04:bm=-0.04,eq=saturation=1.05:contrast=1.03,noise=alls=10:allf=t,vignette=PI/5'
F=1/24
segs=[ # src,in,out,grade,crop, transition INTO next, duration
 ('partA.mp4',0.0,3.0-F,P,'', 'fade',0.3),
 ('partA.mp4',3.0,5.375-F,P,'', 'fade',0.3),
 ('partA.mp4',5.375,7.292-F,P,'', 'fadewhite',0.6),
 ('partA.mp4',7.292,10.833-F,M,'', 'fade',0.4),
 ('partA.mp4',10.833,15.0,M,'', 'fade',0.35),
 ('partB.mp4',0.0,1.708-F,M,'', 'fade',0.3),
 ('partB.mp4',1.708,4.125-F,M,'', 'fade',0.45),
 ('partB.mp4',11.8,15.0,M,'', 'fade',0.45),
 ('partC.mp4',0.375,2.25-F,M,'', 'fade',0.3),
 ('partC.mp4',2.25,5.792-F,M,'', 'fade',0.35),
 ('partC.mp4',5.792,8.95,M,'crop=384:682:48:0,', 'fade',0.45),
 ('POL',0,2.1,'','', 'fade',0.5),
 ('partC.mp4',9.0,12.292-F,P,'', 'fade',0.35),
 ('partC.mp4',12.292,15.0,P,'', None,0),
]
files=[]
for i,(src,a,b,g,c,_,_) in enumerate(segs):
  o=f'{R}edit2/x{i:02d}.mp4'; d=round(b-a,4)
  if src=='POL':
    cmd=['ffmpeg','-v','error','-y','-loop','1','-t',str(d),'-i',R+'edit/polaroid_bella.png','-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo','-vf','scale=480:854:flags=lanczos,noise=alls=5:allf=t,fps=24,format=yuv420p,setsar=1','-c:v','libx264','-crf','16','-c:a','aac','-b:a','192k','-shortest',o]
  else:
    cmd=['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(d),'-i',R+src,'-vf',f'{c}{g},scale=480:854,fps=24,format=yuv420p,setsar=1','-af','aresample=48000,aformat=channel_layouts=stereo','-c:v','libx264','-crf','16','-c:a','aac','-b:a','192k',o]
  subprocess.run(cmd,check=True); files.append(o)
dur=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode()) for f in files]
# xfade chain
fc=[];t=dur[0];lv='[0:v]';la='[0:a]';flash=None
for i in range(1,len(files)):
  tr,td=segs[i-1][5],segs[i-1][6]
  off=round(t-td,4)
  if tr=='fadewhite': flash=off+td/2
  fc.append(f'{lv}[{i}:v]xfade=transition={tr}:duration={td}:offset={off}[v{i}]')
  fc.append(f'{la}[{i}:a]acrossfade=d={td}[a{i}]')
  lv=f'[v{i}]';la=f'[a{i}]';t=off+dur[i]
args=['ffmpeg','-v','error','-y']
for f in files: args+=['-i',f]
args+=['-filter_complex',';'.join(fc),'-map',lv,'-map',la,'-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k',R+'edit2/film_nomusic_480.mp4']
subprocess.run(args,check=True)
json.dump({'flash':flash,'total':t},open(R+'edit2/meta.json','w'))
print('flash',flash,'total',t)
