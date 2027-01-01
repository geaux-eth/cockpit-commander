# sharp 4x enlargement of flat ink art (RealESRGAN anime 6B weights, BSD) without torch: weights -> onnx -> onnxruntime. up.py in.png out.png
import zipfile,pickle,numpy as np,sys,onnx,cv2,os
from onnx import helper as h,TensorProto as T,numpy_helper as nh
if not os.path.exists('m.onnx'):
    z=zipfile.ZipFile('w.pth'); root=z.namelist()[0].split('/')[0]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2': return lambda st,off,size,stride,*a: np.lib.stride_tricks.as_strided(st[off:],size,[q*4 for q in stride]).copy()
            if n=='FloatStorage': return 'f4'
            if n=='OrderedDict': import collections; return collections.OrderedDict
            if n=='_rebuild_parameter': return lambda d,*a:d
            raise Exception((m,n))
        def persistent_load(s,p): return np.frombuffer(z.read(f'{root}/data/{p[2]}'),'f4')
    d=U(z.open(f'{root}/data.pkl')).load(); d=d.get('params_ema',d); N=[];I=[]; c=[0]
    def nm(): c[0]+=1; return f't{c[0]}'
    def conv(x,k): o=nm(); I.append(nh.from_array(d[k+'.weight'],k+'.w')); I.append(nh.from_array(d[k+'.bias'],k+'.b')); N.append(h.make_node('Conv',[x,k+'.w',k+'.b'],[o],pads=[1]*4,kernel_shape=[3,3])); return o
    def op(t,i,**a): o=nm(); N.append(h.make_node(t,i,[o],**a)); return o
    lr=lambda x:op('LeakyRelu',[x],alpha=.2); I.append(nh.from_array(np.float32(.2),'s')); I.append(nh.from_array(np.float32([1,1,2,2]),'sc'))
    f=conv('x','conv_first'); y=f
    for b in range(6):
        r=y
        for q in(1,2,3):
            p=f'body.{b}.rdb{q}.conv'; L=[y]
            for i in range(1,5): L.append(lr(conv(L[0] if len(L)==1 else op('Concat',L,axis=1),p+str(i))))
            y=op('Add',[op('Mul',[conv(op('Concat',L,axis=1),p+'5'),'s']),y])
        y=op('Add',[op('Mul',[y,'s']),r])
    y=op('Add',[conv(y,'conv_body'),f]); up=lambda x:op('Resize',[x,'','sc'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric')
    y=lr(conv(up(y),'conv_up1')); y=lr(conv(up(y),'conv_up2')); y=conv(lr(conv(y,'conv_hr')),'conv_last'); N[-1].output[0]='y'
    m=h.make_model(h.make_graph(N,'g',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],I),opset_imports=[h.make_opsetid('',13)]); m.ir_version=8; onnx.save(m,'m.onnx')
import onnxruntime as ort; s=ort.InferenceSession('m.onnx',providers=['CPUExecutionProvider'])
a=cv2.imread(sys.argv[1]).astype(np.float32)/255; H,W=a.shape[:2]; O=np.zeros((H*4,W*4,3),np.uint8); t,p=200,12; b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REFLECT)
for y in range(0,H,t):
    for x in range(0,W,t):
        c=b[y:min(y+t,H)+2*p,x:min(x+t,W)+2*p]; r=s.run(None,{'x':c[...,::-1].transpose(2,0,1)[None].copy()})[0][0].transpose(1,2,0)[...,::-1]; hh,ww=c.shape[0]-2*p,c.shape[1]-2*p
        O[y*4:(y+hh)*4,x*4:(x+ww)*4]=np.clip(r[p*4:-p*4,p*4:-p*4]*255+.5,0,255)
cv2.imwrite(sys.argv[2],O)
