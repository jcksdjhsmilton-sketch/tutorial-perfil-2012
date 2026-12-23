import bpy, bmesh, math, json, sys, random
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def arg(n, d): return argv[argv.index(n)+1] if n in argv else d
PREVIEW = '--preview' in argv
SHARD, TOTAL = int(arg('--shard',0)), int(arg('--total',1))
TL = json.load(open('build/timeline.json'))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 8 if PREVIEW else 24
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.03
sc.cycles.max_bounces = 4
sc.cycles.transparent_max_bounces = 12
sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = 33 if PREVIEW else 100
sc.render.image_settings.file_format = 'JPEG'
sc.render.image_settings.quality = 95
sc.view_settings.view_transform = 'Standard'
WORLD = bpy.data.worlds.new('w'); sc.world = WORLD; WORLD.use_nodes = True

rad = math.radians
def T(p): return Matrix.Translation(Vector(p))
def S(x,y,z): return Matrix.Diagonal((x,y,z,1.0))
def Rx(a): return Matrix.Rotation(a,4,'X')
def Ry(a): return Matrix.Rotation(a,4,'Y')
def Rz(a): return Matrix.Rotation(a,4,'Z')
def I(): return Matrix.Identity(4)
def rgb(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return x*x*(3-2*x)

MATS, MESH = {}, {}
def mat(c, emit=0.0, alpha=1.0, rough=0.75):
    k = (c,emit,alpha,rough)
    if k not in MATS:
        m = bpy.data.materials.new('m'); m.use_nodes = True
        b = m.node_tree.nodes['Principled BSDF']
        col = (*rgb(c),1.0)
        b.inputs['Base Color'].default_value = col
        b.inputs['Roughness'].default_value = rough
        if emit:
            b.inputs['Emission Color'].default_value = col
            b.inputs['Emission Strength'].default_value = emit
        if alpha < 1: b.inputs['Alpha'].default_value = alpha
        MATS[k] = m
    return MATS[k]

def malha(kind, m):
    k = (kind, m.name)
    if k not in MESH:
        bm = bmesh.new()
        if kind[0]=='sph': bmesh.ops.create_uvsphere(bm, u_segments=kind[1], v_segments=max(6,kind[1]*2//3), radius=1)
        elif kind[0]=='cone': bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=1, radius2=kind[1], depth=1)
        else: bmesh.ops.create_cube(bm, size=1)
        me = bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free()
        if kind[0]=='sph':
            for p in me.polygons: p.use_smooth = True
        me.materials.append(m); MESH[k] = me
    return MESH[k]

def obj(data, M):
    o = bpy.data.objects.new('o', data); sc.collection.objects.link(o); o.matrix_world = M; return o
def box(M, p, s, c, rz=0, ry=0, emit=0.0): obj(malha(('cube',), mat(c,emit)), M @ T(p) @ Rz(rz) @ Ry(ry) @ S(*s))
def ball(M, p, r, c, seg=14, emit=0.0, alpha=1.0):
    if not isinstance(r,(tuple,list)): r = (r,r,r)
    obj(malha(('sph',seg), mat(c,emit,alpha)), M @ T(p) @ S(*r))
def cyl(M, p, r, h, c, top=1.0, emit=0.0): obj(malha(('cone',round(top,2)), mat(c,emit)), M @ T(p) @ S(r,r,h))
def seg(M, a, b, r1, r2, c, flat=1.0):
    a, b = Vector(a), Vector(b); v = b-a
    if v.length < 1e-4: return
    q = v.to_track_quat('Z','Y').to_matrix().to_4x4()
    obj(malha(('cone',round(r2/r1,2)), mat(c)), M @ T((a+b)/2) @ q @ S(r1, r1*flat, v.length))

P = {'voce':dict(skin='d99b73',shirt='7b46c4',hair='1a1210',style='curto'),
     'vo':dict(skin='e6b491',shirt='c23b55',hair='d6d6de',style='coque'),
     'tio':dict(skin='b97a55',shirt='2f7d4f',hair='2a1a12',style='careca'),
     'tia':dict(skin='8a5a3c',shirt='e8a41e',hair='241209',style='cacho'),
     'ela':dict(skin='e6b491',shirt='c23b55',hair='2a1a12',style='longo')}

def pessoa(who, pos, yaw, look=(0,0), hy=0, hp=0, hr=0, brow=0.0, bh=0.0, wide=1.0, pup=1.0, hands=None, stand=False, lift=0.0, lean=0.0, tears=None, juiz=False):
    c = P[who]; skin, shirt, hair = c['skin'], c['shirt'], c['hair']
    if juiz: shirt = '15131c'
    B = T(pos) @ Rz(yaw)
    hz = (0.86 if stand else 0.52) + lift
    for s in (-1,1):
        hip = (s*.11,0,hz)
        if stand: knee, foot = (s*.12,0,hz*.52), (s*.12,-.02,.08)
        else: knee, foot = (s*.13,-.36,hz), (s*.13,-.40,.08+lift*.5)
        seg(B,hip,knee,.085,.07,'2b3350'); seg(B,knee,foot,.07,.055,'2b3350'); ball(B,knee,.072,'2b3350')
        ball(B,(foot[0],foot[1]-.05,foot[2]-.02),(.07,.12,.055),'22202a')
    U = B @ T((0,0,hz)) @ Rx(lean)
    seg(U,(0,0,0),(0,0,.6),.19,.235,shirt,.72)
    ball(U,(0,0,.59),(.265,.17,.1),shirt)
    seg(U,(0,0,.6),(0,0,.76),.07,.065,skin)
    for i,s in enumerate((-1,1)):
        sh = Vector((0,0,hz)) + Rx(lean) @ Vector((s*.25,0,.55))
        if hands: h = Vector(hands[i])
        elif stand: h = Vector((s*.34,-.02,hz+.02))
        else: h = Vector((s*.17,-.37,.82))
        el = (sh+h)/2 + Vector((s*.11,.05,-.07))
        seg(B,sh,el,.068,.056,shirt); ball(B,el,.056,shirt); seg(B,el,h,.052,.04,skin); ball(B,h,(.062,.062,.052),skin)
        for k in (-1,0,1): ball(B,h+Vector((k*.033,-.06,0)),(.018,.035,.018),skin,8)
    H = U @ T((0,0,.9)) @ Rz(hy) @ Rx(hp) @ Ry(hr)
    ball(H,(0,0,0),(.24,.23,.265),skin,24)
    for s in (-1,1):
        ball(H,(s*.25,.01,0),(.048,.078,.11),skin)
        ball(H,(s*.272,-.03,0),(.026,.046,.068),'b5705a')
        e = Vector((s*.095,-.19,.035)); r = .084*wide
        ball(H,e,r,'f6f6ff',20,emit=.08)
        d = Vector((look[0]*.7,-1,look[1]*.7)).normalized()
        ball(H,e+d*(r*.93),.032*pup,'120e16',12)
        box(H,(s*.098,-.19,.035+r+.035+bh),(.11,.03,.022),'2a1a12',ry=s*brow)
        if tears is not None:
            for k in range(3):
                f = (tears*1.6 + k/3) % 1
                ball(H,(s*(.11+f*.08),-.25-f*.05,-.04-f*.3),(.022,.022,.038),'55b8ff',10,emit=.5)
    st = c['style']
    if juiz:
        for k in range(9):
            a = -.3 + k*(math.pi+.6)/8
            for z,rr in ((.2,.19),(.06,.25),(-.09,.27)):
                if z < .1 and (k<1 or k>7): continue
                ball(H,(math.cos(a)*rr,abs(math.sin(a))*.17,z),.085,'eeeae0',10)
    elif st=='careca':
        for s in (-1,1): ball(H,(s*.19,.09,.03),(.08,.11,.09),hair)
        ball(H,(0,.17,.0),(.17,.09,.1),hair)
    else:
        ball(H,(0,.047,.072),(.255,.235,.225),hair,24)
        if st=='coque':
            ball(H,(0,.19,.25),.11,hair)
            for s in (-1,1):
                pts = [(s*.095+math.cos(j*math.pi/5)*.1,-.29,.035+math.sin(j*math.pi/5)*.1) for j in range(11)]
                for j in range(10): seg(H,pts[j],pts[j+1],.008,.008,'3a2a50')
            seg(H,(-.005,-.29,.05),(.005,-.29,.05),.008,.008,'3a2a50')
        if st=='cacho':
            rnd = random.Random(3)
            for k in range(34):
                a, z = rnd.uniform(-.5,math.pi+.5), rnd.uniform(-.05,.27)
                rr = .25*math.sqrt(max(.2,1-(z/.3)**2))
                ball(H,(math.cos(a)*rr,.04+max(-.1,math.sin(a))*rr,z),.075,hair,10)

def cadeira(pos, yaw, c='9a5b2c'):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,.42),(.46,.46,.07),c)
    for x in (-.19,.19):
        for y in (-.19,.19): cyl(B,(x,y,.2),.028,.4,c)
        cyl(B,(x,.21,.72),.028,.62,c)
    for z in (.74,.88,1.01): box(B,(0,.21,z),(.42,.035,.08),c)

def cachorro(pos, yaw, t=0.0, look=(0,0), hr=0.0):
    B = T(pos) @ Rz(yaw); c, e = 'c98a45', '7a4a22'
    ball(B,(0,.05,.3),(.17,.28,.18),c)
    for x in (-.1,.1):
        for y in (-.13,.22): seg(B,(x,y,.28),(x,y,.03),.05,.045,c); ball(B,(x,y-.02,.035),(.055,.07,.035),'f0d8b0')
    seg(B,(0,.3,.36),(math.sin(t*14)*.12,.45,.55),.04,.015,c)
    H = B @ T((0,-.22,.58)) @ Ry(hr)
    ball(H,(0,0,0),(.17,.16,.155),c,18)
    ball(H,(0,-.15,-.05),(.085,.085,.062),'f0d8b0'); ball(H,(0,-.235,-.03),.03,'1a1210')
    for s in (-1,1):
        ball(H,(s*.18,0,-.02),(.05,.075,.14),e)
        p = Vector((s*.066,-.135,.045)); ball(H,p,.056,'ffffff',emit=.08)
        ball(H,p+Vector((look[0]*.5,-1,look[1]*.5)).normalized()*.052,.022,'120e16')

def comida():
    M = I()
    for x,y in ((0,.33),(-.55,.3),(-.55,-.05),(.55,-.05)):
        cyl(M,(x,y,.772),.15,.018,'f4f4f8'); ball(M,(x-.02,y,.79),(.07,.06,.025),'f5efd8'); ball(M,(x+.05,y-.02,.79),(.045,.045,.022),'6b3018')
    cyl(M,(-.05,-.1,.775),.24,.025,'d8d8e0'); ball(M,(-.05,-.1,.86),(.17,.12,.095),'c8761f')
    for s in (-1,1): seg(M,(-.05+s*.09,-.17,.86),(-.05+s*.2,-.27,.92),.045,.022,'b8621a'); ball(M,(-.05+s*.21,-.28,.93),.025,'f4ecd8')
    cyl(M,(.4,-.25,.81),.11,.09,'3a7bd5',1.35); ball(M,(.4,-.25,.855),(.14,.14,.055),'e9b949')
    cyl(M,(-.45,-.33,.84),.045,.16,'e03a2f'); cyl(M,(-.45,-.33,.94),.02,.05,'f4f4f8')
    for x,y in ((.25,.3),(-.3,.15),(.55,.25)): cyl(M,(x,y,.83),.04,.13,'f0a030',1.2)

def mesa():
    M = I()
    box(M,(0,0,.72),(1.5,1.1,.06),'7a4320'); box(M,(0,0,.755),(1.38,.98,.01),'e8dcc8')
    for x in (-.65,.65):
        for y in (-.45,.45): cyl(M,(x,y,.35),.05,.7,'5c3016')
    comida()

def sala(parede='c8875a', chao='6e4a36', deco=True):
    M = I()
    box(M,(0,0,-.06),(12,12,.1),chao)
    box(M,(0,2.35,2),(10,.1,4.4),parede)
    if deco:
        box(M,(-.95,2.27,1.95),(.8,.05,.95),'f4ead8'); box(M,(-.95,2.24,1.95),(.68,.04,.83),'27406e',emit=.3)
        box(M,(-.95,2.21,1.95),(.04,.03,.83),'f4ead8'); ball(M,(-.78,2.22,2.18),(.09,.02,.09),'fff2c0',emit=1.5)
        for x,z,c in ((.6,2.0,'3a7bd5'),(1.15,1.75,'3aa655')):
            box(M,(x,2.27,z),(.42,.05,.5),'5c3016'); box(M,(x,2.24,z),(.33,.04,.41),c); ball(M,(x,2.21,z+.04),(.08,.02,.09),'d99b73')
        cyl(M,(0,.35,2.9),.012,.7,'222222'); cyl(M,(0,.35,2.48),.26,.2,'e04b3a',.35); ball(M,(0,.35,2.4),.08,'fff0c0',emit=6)

def mundo(c, f):
    bg = WORLD.node_tree.nodes['Background']
    bg.inputs[0].default_value = (*rgb(c),1); bg.inputs[1].default_value = f
def luz(tipo, pos, alvo, e, c='ffffff', size=1.0, ang=60):
    l = bpy.data.lights.new('l', tipo); l.energy = e; l.color = rgb(c)
    if tipo=='AREA': l.size = size
    if tipo=='SPOT': l.spot_size = rad(ang); l.spot_blend = .35; l.shadow_soft_size = .08
    d = Vector(alvo)-Vector(pos)
    obj(l, T(pos) @ d.to_track_quat('-Z','Y').to_matrix().to_4x4())
def quente():
    mundo('9a7a66',.55)
    luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
    luz('AREA',(.8,-1.2,2.7),(0,.4,1),45,'ffd9a8',1.4)
def camera(pos, alvo, lens, shake=0.0, t=0.0):
    cd = bpy.data.cameras.new('c'); cd.lens = lens; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
    p, a = Vector(pos), Vector(alvo)
    if shake > 0:
        o = Vector((math.sin(t*97),0,math.cos(t*83)))*shake; p += o; a -= o*.5
    sc.camera = obj(cd, T(p) @ (a-p).to_track_quat('-Z','Y').to_matrix().to_4x4())
def texto(body, pos, size, c):
    cu = bpy.data.curves.new('t','FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = .008; cu.offset = size*.015
    cu.materials.append(mat(c,.7))
    obj(cu, T(pos) @ Rx(rad(90)))
def nuvem(c, k):
    if k <= 0: return
    rnd = random.Random(7)
    for i in range(16):
        d = Vector((rnd.uniform(-1,1),rnd.uniform(-.15,.7),rnd.uniform(-.3,1))).normalized()
        p = Vector(c) + d*(.08+.45*ease(k*1.4))*rnd.uniform(.5,1) + Vector((0,0,k*.15))
        r = (.05+.11*ease(k*2.5))*rnd.uniform(.6,1.2)*(1-.3*clamp(k-1))
        ball(I(),p,r,'8fe04a',10,emit=.7,alpha=.33)

SEAT = {'voce':((0,.85,0),0), 'tia':((-.64,.85,0),rad(8)), 'vo':((-1.05,.02,0),rad(62)), 'tio':((1.05,.02,0),rad(-62))}
def frente(who):
    y = SEAT[who][1]; return Vector((math.sin(y),-math.cos(y),0))
def cabeca(who): return Vector(SEAT[who][0]) + Vector((0,0,1.42))
def olhar(de, para, hp=0.0):
    a = frente(de); b = cabeca(para)-cabeca(de)
    ang = math.atan2(a.x*b.y-a.y*b.x, a.x*b.x+a.y*b.y)
    return dict(hy=max(-1.0,min(1.0,ang*.8)), look=(max(-.6,min(.6,ang*.4)),0), hp=hp)

def jantar(t, ov={}, sem=(), cad_sem=(), dog=True):
    sala(); mesa()
    for i,(who,(pos,yaw)) in enumerate(SEAT.items()):
        if who not in cad_sem: cadeira((pos[0],pos[1],0),yaw)
        if who in sem: continue
        kw = dict(hp=.04*math.sin(t*2.3+i*2), look=(.25*math.sin(t*1.3+i),0))
        kw.update(ov.get(who,{}))
        pessoa(who,pos,yaw,**kw)
    if dog: cachorro((.9,-.75,0), rad(-25), t, (-.4,.5))

def close(who, dist, lens=55, dz=0.0, lado=0.0):
    h = cabeca(who); f = Matrix.Rotation(lado,4,'Z') @ frente(who)
    camera(h + f*dist + Vector((0,0,.1+dz)), h + Vector((0,0,-.02+dz*.3)), lens)

def larga(u, z=0.0):
    camera((0,-4.7+.35*u,2.85-z), (0,.25,.98), 36)

# ---------- helpers do vídeo 2012 ----------
def telefone(tela='perfil', extra=None):
    B = I()
    box(B,(0,0,0),(.36,.035,.72),'1c1c26')
    box(B,(0,-.02,0),(.325,.006,.66),'bfe3ff',emit=.55)
    if tela=='perfil':
        ball(B,(0,-.028,.16),(.11,.012,.11),'7b46c4')
        box(B,(0,-.028,-.02),(.22,.006,.045),'ffffff',emit=.4)
        box(B,(0,-.028,-.11),(.26,.006,.035),'9ad1ff',emit=.4)
        box(B,(0,-.028,-.19),(.18,.006,.035),'9ad1ff',emit=.4)
        for i,x in enumerate((-.1,0,.1)):
            box(B,(x,-.028,-.28),(.08,.006,.08),'ffd9a8',emit=.35)
    if extra: extra(B)
    return B

def dedo(B, p):
    ball(B,p,(.032,.032,.065),'d99b73')
    ball(B,(p[0],p[1],p[2]+.06),(.028,.028,.04),'e8b98a')

def texto_x(body, pos, size, c):
    cu = bpy.data.curves.new('t','FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = .008; cu.offset = size*.015
    cu.materials.append(mat(c,.7))
    obj(cu, T(pos) @ Rz(rad(90)) @ Rx(rad(90)))

def palmeira(pos, yaw, balanco=0.0):
    B = T(pos) @ Rz(yaw)
    cyl(B,(0,0,.7),.09,1.4,'8a5a30',.7)
    cyl(B,(.12,0,1.65),.07,1.0,'8a5a30',.55)
    topo = Vector((.30,0,2.05))
    for k in range(7):
        a = k*6.283/7 + balanco*.1
        d = Vector((math.cos(a),math.sin(a),.55)).normalized()
        seg(B,topo,topo+d*1.05,.045,.012,'2f9e4f')
        seg(B,topo+d*1.05,topo+d*1.05+Vector((d.x*.3,d.y*.3,-.35)),.012,.005,'2f9e4f')
    ball(B,topo,.09,'6b4423')

def prateleira(pos, yaw):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,1.0),(2.2,.5,2.0),'7a4320')
    cores = ['e03a2f','f0a030','3aa655','3a7bd5','e8a41e','c23b55']
    rnd = random.Random(4)
    for prateleira_z in (.45,.95,1.45):
        box(B,(0,-.26,prateleira_z),(2.1,.05,.04),'c98a3c')
        for i in range(7):
            x = -.9 + i*.3 + rnd.uniform(-.03,.03)
            cyl(B,(x,-.28,prateleira_z+.16),.075,.28,cores[(i+int(prateleira_z*10))%6])

def relogio(pos, yaw, hora='3:00'):
    B = T(pos) @ Rx(rad(90)) @ Rz(yaw)
    cyl(B,(0,0,0),.34,.05,'22202a')
    cyl(B,(0,-.03,0),.30,.02,'f6f2e8')
    seg(B,(0,-.05,0),(.10,-.05,.16),.018,.018,'22202a')
    seg(B,(0,-.05,0),(-.02,-.05,.24),.013,.013,'e03a2f')
    texto(hora,(0,-.06,-.42),.13,'ffd860')

def cama(pos, yaw, abre=0.0, dorme=True):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,.32),(1.5,2.3,.28),'6b3a1a')
    box(B,(0,0,.50),(1.4,2.2,.12),'f2ead8')
    box(B,(0,-1.12,.85),(1.5,.08,1.1),'6b3a1a')
    # travesseiro + cabeça deitada de lado
    box(B,(0,-.82,.62),(.85,.5,.16),'ffffff')
    H = B @ T((.02,-.82,.78)) @ Rz(rad(88))
    ball(H,(0,0,0),(.24,.23,.25),'e6b491',24)
    ball(H,(0,.05,.06),(.255,.235,.22),'3a2418',24)
    box(H,(0,.20,-.20),(.40,.10,.55),'3a2418')
    for s in (-1,1):
        ball(H,(s*.25,.01,0),(.048,.078,.11),'e6b491')
    if dorme:
        box(H,(-.095,-.205,.03),(.10,.015,.02),'2a1a12')
        box(H,(.095,-.205,.03),(.10,.015,.02),'2a1a12')
    if abre > 0:
        e = Vector((.095,-.19,.035)); r = .084*(0.4+0.8*abre)
        ball(H,e,r,'f6f6ff',20,emit=.08)
        ball(H,e+Vector((0,-1,0))*r*.93,.032,'120e16',12)
    # cobertor
    box(B,(0,.25,.60),(1.42,1.5,.16),'3a7bd5')
    box(B,(0,.25,.69),(1.42,1.5,.03),'5a9be0')
    return B

def deitado(pos, yaw):
    B = T(pos) @ Rz(yaw)
    ball(B,(0,0,.16),(.24,.62,.15),'7b46c4')
    for s in (-1,1):
        box(B,(s*.11,.78,.10),(.13,.5,.11),'2b3350')
        box(B,(s*.11,1.08,.08),(.12,.16,.08),'22202a')
        seg(B,(s*.27,.1,.18),(s*.32,-.25,.12),.06,.045,'7b46c4')
        ball(B,(s*.32,-.3,.12),(.06,.06,.05),'d99b73')
    H = B @ T((0,-.62,.20)) @ Rx(rad(-72))
    ball(H,(0,0,0),(.24,.23,.265),'d99b73',24)
    ball(H,(0,.047,.072),(.255,.235,.225),'1a1210',24)
    for s in (-1,1):
        ball(H,(s*.25,.01,0),(.048,.078,.11),'d99b73')
        e = Vector((s*.095,-.19,.035))
        ball(H,e,.084,'f6f6ff',20,emit=.08)
        ball(H,e+Vector((0,-1,.25)).normalized()*.078,.032,'120e16',12)
        box(H,(s*.098,-.19,.16),(.11,.03,.022),'2a1a12')

def rua():
    M = I()
    box(M,(0,0,-.06),(12,12,.1),'5a5a66')
    box(M,(0,.5,-.005),(12,.18,.01),'f4d03a')
    for x in (-2.6,2.6):
        box(M,(x,2.6,1.3),(2.4,.3,2.6),'c8875a')
        box(M,(x,2.42,1.95),(.7,.05,.8),'27406e',emit=.5)
        box(M,(x,2.42,.75),(.9,.05,1.3),'5c3016')
    cyl(M,(-1.4,1.6,1.7),.035,3.4,'3a3a44')
    ball(M,(-1.4,1.6,3.45),.09,'fff0c0',10,emit=5)
    luz('POINT',(-1.4,1.4,3.3),(0,0,1),30,'ffd9a0')

def quarto():
    M = I()
    box(M,(0,0,-.06),(12,12,.1),'4a3628')
    box(M,(0,2.35,2),(10,.1,4.4),'2c3a5e')
    box(M,(-1.3,2.28,2.3),(.9,.05,1.2),'1c2a4a',emit=.35)
    ball(M,(-1.5,2.24,2.62),.11,'f4ecd8',12,emit=.8)
    box(M,(1.4,2.28,1.9),(.8,.05,.95),'f4ead8')
    box(M,(1.4,2.24,1.9),(.68,.04,.83),'5a4a7a',emit=.25)

def escada_tapete(pos, yaw):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,.015),(1.5,2.2,.03),'8a2f3f')
    box(B,(0,0,.032),(1.3,2.0,.005),'c25a6a')

# ---------- cenas ----------
def cena(sid, t, dur):
    u = t/dur if dur > 0 else 0
    if sid=='s01':
        mundo('241a3d',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),50,'b8d0ff',1.2)
        B = T((0,0,1.15)) @ Rx(rad(-8)) @ Rz(rad(6))
        def tela(B):
            if u > .68:
                box(B,(0,-.032,.02),(.28,.004,.10),'e03a2f',emit=1.2)
                texto('VISUALIZOU',(0,-.045,.02),.062,'ffffff')
        telefone('perfil', tela) if False else None
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'bfe3ff',emit=.55)
        ball(B,(0,-.028,.16),(.11,.012,.11),'7b46c4')
        box(B,(0,-.028,-.02),(.22,.006,.045),'ffffff',emit=.4)
        box(B,(0,-.028,-.11),(.26,.006,.035),'9ad1ff',emit=.4)
        box(B,(0,-.028,-.19),(.18,.006,.035),'9ad1ff',emit=.4)
        for i,x in enumerate((-.1,0,.1)):
            box(B,(x,-.028,-.28),(.08,.006,.08),'ffd9a8',emit=.35)
        if u > .68:
            box(B,(0,-.032,.02),(.28,.004,.10),'e03a2f',emit=1.2)
            texto('VISUALIZOU',(0,-.045,.02),.062,'ffffff')
        dedo(B,Vector((.09,-.09,-.16+ (0.03*math.sin(t*22) if u<.68 else 0))))
        camera((0,-1.75+.55*ease(u),1.35),(0,0,1.12),52,.02*ease((u-.68)*4) if u>.68 else 0,t)
    elif sid=='s02':
        mundo('3a3f5e',.7); luz('SUN',(-2,-3,4),(0,0,0),1.2,'cfd8ff')
        box(I(),(0,0,-.06),(12,12,.1),'4a4a58')
        torce = ease(min(1,u*1.6)); voo = clamp((u-.3)/.7)
        pessoa('voce',(0,0,0),0, stand=True, hr=torce*.5, hy=-torce*.4, brow=.25, wide=1.15,
               hands=[(-.3,-.15,.9+torce*.4),(.3,-.15,.9-torce*.2)])
        px = .3 + voo*2.2; pz = 1.1 + math.sin(voo*math.pi)*1.1 - voo*voo*.9
        B = T((px,1.2,pz)) @ Rz(voo*4) @ Rx(voo*2)
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'bfe3ff',emit=.55)
        camera((0,-3.0+.5*ease(u),2.0),(0.3,.2,1.15),46)
    elif sid=='s03':
        mundo('7a4fd0',.9); luz('SUN',(2,-4,3),(0,0,0),1.8)
        pessoa('voce',(0,0,0),0, wide=1.0+.38*ease(u*2), pup=1-.25*ease(u*2), brow=.3, bh=.04)
        camera((0,-1.7+.5*ease(u),1.43),(0,0,1.4),60)
    elif sid=='s04':
        mundo('c8875a',.55); luz('SUN',(-2,-3,4),(0,0,0),1.4,'fff0dd'); luz('AREA',(.8,-1.2,2.7),(0,.4,1),40,'ffd9a8',1.4)
        sala('c8875a','6e4a36',deco=True)
        box(I(),(0,0,.72),(1.5,1.1,.06),'7a4320'); box(I(),(0,0,.755),(1.38,.98,.01),'e8dcc8')
        cyl(I(),(-.2,.1,.79),.16,.03,'f4f4f8')
        for k in range(4):
            ball(I(),(-.26+k*.09,.1,.84),.045,'e8b84a')
        cadeira((.3,.85,0),0)
        pessoa('ela',(-.15,.3,0),rad(-18), hy=.5*ease(u*2), look=(.4*ease(u*2),.1), wide=1.05+.25*ease(u*2), pup=.8, brow=.2)
        camera((0,-2.2+.5*ease(u),1.8),(0,.3,1.1),50)
    elif sid=='s05':
        mundo('c8875a',.55); luz('AREA',(1,-1,2.2),(0,.4,1),45,'ffd9a8',1.2)
        sala('c8875a','6e4a36',deco=False)
        box(I(),(0,0,.72),(1.5,1.1,.06),'7a4320')
        cadeira((0,.6,0),0)
        mao = (-.2,-.42,1.02+ .02*math.sin(t*2))
        bal = .06*math.sin(t*1.6)
        pessoa('ela',(0,.6,0),0, hy=bal, hr=bal*.7, look=(.3,.25), wide=1.25, pup=.7, brow=.3, bh=.03,
               hands=[mao,(-.17,-.37,.82)])
        B = T((0,.6,0)) @ Rz(0)
        ball(B,mao,.055,'e8b84a')
        camera((-.7,-1.5+.3*ease(u),1.75),(0,.4,1.35),58)
    elif sid=='s06':
        mundo('1a1230',1.0); luz('SUN',(0,-2,3),(0,0,1),1.7,'ffe8b0'); luz('AREA',(0,-2,1.5),(0,0,1.3),35,'ffd9a8',1.2)
        box(I(),(0,0,-.06),(8,8,.1),'241a3d')
        box(I(),(0,.9,.7),(5.5,.08,1.4),'2e2850')
        for i,x in enumerate((-1.3,0,1.3)):
            ap = ease((u-i*.22)*3)
            if ap > .05:
                obj(malha(('cone',1.0),mat('f0c040')), T((x,0,1.35)) @ Rx(rad(90)) @ S(.46,.46,.07))
                texto(str(i+1),(x,-.07,1.35),.52*ap+.04,'1a1230')
        camera((0,-3.4+.4*ease(u),1.55),(0,0,1.3),45)
    elif sid=='s07':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'b8d0ff',1.2)
        B = T((0,0,1.15)) @ Rx(rad(-6))
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'bfe3ff',emit=.55)
        ball(B,(0,-.028,.16),(.11,.012,.11),'c23b55')
        box(B,(0,-.028,-.04),(.22,.006,.045),'ffffff',emit=.4)
        if u < .6:
            box(B,(0,-.032,-.18),(.24,.004,.09),'3a7bd5',emit=.8)
            texto('SEGUIR',(0,-.045,-.18),.06,'ffffff')
        else:
            box(B,(0,-.032,-.18),(.24,.004,.09),'3aa655',emit=.8)
            texto('SEGUINDO',(0,-.045,-.18),.052,'ffffff')
        dedo(B,Vector((.05,-.09,-.18)))
        camera((0,-1.6+.3*ease(u),1.3),(0,0,1.12),52)
    elif sid=='s08':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        pessoa('ela',(.45,1.35,0),rad(180), stand=True, lift=abs(math.sin(t*7))*.04, hands=[(-.3,-.1,.95),(.3,-.1,.95)])
        pessoa('voce',(-.4,.1-.5*u,0),rad(180), stand=True, lift=abs(math.sin(t*7+1))*.05, brow=.2, wide=1.1, look=(.2,0))
        camera((-1.7,-2.3+.4*u,1.75),(.1,.8,1.1),48)
    elif sid=='s09':
        if u < .5:
            w = u*2
            mundo('8a6a4a',.6); luz('AREA',(0,-1,2.6),(0,.5,1),45,'ffe0b0',1.4)
            box(I(),(0,0,-.06),(12,12,.1),'6e4a36')
            box(I(),(0,2.35,2),(10,.1,4.4),'c8875a')
            prateleira((0,1.8,0),rad(180))
            pessoa('ela',(.3,1.0,0),rad(180), stand=True, hp=.25, look=(0,-.4), hands=[(.25,-.35,1.15),(-.3,-.05,.9)])
            cyl(I(),(.48,.68,1.18),.07,.2,'e03a2f')
            pessoa('voce',(-.35,.15,0),rad(180), stand=True, lift=abs(math.sin(t*6))*.04, wide=1.15, brow=.2, look=(.3,0))
            camera((0,-2.3+.4*w,1.75),(0,.9,1.05),48)
        else:
            w = (u-.5)*2
            mundo('3a6a8a',.7); luz('AREA',(0,-1.5,2.6),(0,.5,1.2),50,'d8ecff',1.3)
            box(I(),(0,0,-.06),(12,12,.1),'8a8a94')
            box(I(),(0,2.0,1.6),(3.2,.15,1.1),'f0c040')
            texto('LOTÉRICA',(0,1.9,1.6),.34,'7a1a08')
            box(I(),(0,1.15,.55),(3.0,.5,1.1),'5a7a9a')
            box(I(),(0,1.15,1.12),(3.0,.55,.06),'d8dce8')
            for i,x in enumerate((-.8,0,.8)):
                pessoa('ela' if i==1 else 'voce',(x,.35-.2*w,0),0, stand=True, lift=abs(math.sin(t*5+i*2))*.03, wide=1.1 if i==1 else 1.05)
            camera((0,-2.6+.4*w,1.8),(0,.8,1.1),48)
    elif sid=='s10':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        vira = ease((u-.35)*3)
        pessoa('ela',(0,1.2,0),rad(180), stand=True, hy=-.9*vira, look=(-.5*vira,0), wide=1.0+.3*vira, brow=.25*vira)
        if vira < .9:
            pessoa('voce',(-.1,.0,0),rad(180), stand=True, lift=abs(math.sin(t*7))*.05*(1-vira), wide=1.1, brow=.2)
        else:
            palmeira((-.1,-.05,0),0, math.sin(t*3)*.5)
            pessoa('voce',(-.1,.18,0),rad(180), stand=True, wide=1.3, pup=.65, brow=.35, hands=[(-.5,-.15,2.0),(.55,-.15,2.05)])
            for sx in (-1,1):
                seg(I(),(-.1+sx*.5,.05,2.0),(-.1+sx*.85,.05,2.35),.04,.012,'2f9e4f')
        camera((0,-3.5+.4*ease(u),2.0),(0,.8,1.2),46)
    elif sid=='s11':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'ffb8d8',1.2)
        B = T((0,0,1.15)) @ Rx(rad(-6))
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'fdf2f8',emit=.5)
        cores = ['e8a41e','3aa655','3a7bd5','c23b55','f0a030','7b46c4','2f9e4f','e03a2f','ffd9a8']
        for i in range(9):
            gx = -.105 + (i%3)*.105; gz = .20 - (i//3)*.20
            box(B,(gx,-.026,gz),(.09,.004,.16),cores[i],emit=.25)
            ap = ease((u*1.15 - i*.09)*4)
            if ap > .05:
                ball(B,(gx,-.04,gz+.03),(.032*ap,.012,.032*ap),'e03a2f',10,emit=.8)
        dedo(B,Vector((.08,-.09,-.05+.06*math.sin(t*9))))
        camera((0,-1.55+.35*ease(u),1.3),(0,0,1.12),52)
    elif sid=='s12':
        mundo('3a2c5e',.85); luz('SUN',(2,-4,3),(0,0,0),1.6,'ffe8b0')
        pan = (u-.5)*1.6
        for i,x in enumerate((-1.15,0,1.15)):
            bob = .05*math.sin(t*2+i*2)
            B = T((x,-.2,1.25+bob)) @ Rz(rad((i-1)*4))
            box(B,(0,0,0),(.82,.04,1.05),'ffffff')
            box(B,(0,-.025,0),(.70,.006,.93),'bfe3ff',emit=.3)
            if i==0:
                box(B,(0,-.04,.18),(.5,.01,.06),'1a1210')
                box(B,(0,-.04,.24),(.56,.01,.05),'e8a41e')
                box(B,(.2,-.04,.05),(.05,.01,.3),'e03a2f')
                box(B,(0,-.04,-.22),(.4,.01,.3),'f4ead8')
            elif i==1:
                box(B,(0,-.04,.08),(.42,.01,.58),'f6f2e8')
                ball(B,(0,-.045,.22),(.11,.008,.13),'d99b73')
                box(B,(0,-.04,-.18),(.34,.01,.10),'3a7bd5')
                box(B,(0,-.04,-.30),(.28,.01,.06),'22202a')
            else:
                box(B,(0,-.035,-.05),(.7,.006,.55),'f4d03a',emit=.2)
                ball(B,(0,-.05,.05),(.16,.01,.22),'e8b98a')
                for k in range(3):
                    ball(B,(-.08+k*.08,-.055,-.14),(.035,.008,.05),'e8b98a')
        camera((pan,-2.0,1.55),(pan*.6,0,1.25),48)
    elif sid=='s13':
        mundo('101830',.9); luz('SUN',(-2,-3,4),(0,0,0),.7,'8aa0ff'); luz('POINT',(-1.4,1.2,3.2),(0,0,1),26,'ffd9a0')
        box(I(),(0,0,-.06),(12,12,.1),'3a3a44')
        box(I(),(0,1.3,.8),(5,.35,1.6),'8a8a94')
        box(I(),(0,1.3,1.63),(5,.4,.06),'c23b55')
        ball(I(),(-2.2,2.6,3.2),.28,'f4ecd8',16,emit=1.2)
        relogio((1.9,.4,2.5),0)
        pulo = clamp((u-.12)/.65)
        x = -1.6 + pulo*3.2; z = math.sin(pulo*math.pi)*1.4
        pessoa('voce',(x,.55,z),rad(90), stand=True, lift=0, lean=rad(15), brow=.25, wide=1.2,
               hands=[(-.35,-.2,1.1),(-.1,-.35,1.3)])
        camera((0,-3.9+.4*ease(u),2.0),(0,.8,1.45),40)
    elif sid=='s14':
        mundo('141c3d',1.0); luz('AREA',(-1.2,1.6,2.2),(0,0,.8),26,'9ab8ff',1.0); luz('POINT',(1.8,-.8,1.9),(0,-.3,1),14,'ffd9a0')
        quarto()
        cama((-.4,.5,0),0, abre=0)
        box(I(),(.85,-.55,.02),(.95,1.3,.03),'8a2f3f')
        pessoa('voce',(1.05,-.3,0),rad(-90), stand=True, wide=1.25, pup=.7, brow=.15, look=(.3,.1), hands=[(-.25,-.2,1.05),(.25,-.2,1.05)])
        camera((2.7,-1.7,1.7),(0,-.3,.95),44)
    elif sid=='s15':
        mundo('141c3d',1.0); luz('SPOT',(1.6,-.3,2.3),(0,-.3,.8),130,'9ab8ff',ang=36); luz('AREA',(1.5,-1,2),(0,0,.8),18,'ffd9a0',1.0)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=0)
        camera((1.55,-.32,1.02),(0,-.3,.8),58)
    elif sid=='s16':
        mundo('141c3d',1.0); luz('SPOT',(1.8,-.6,2.2),(0,-.3,.85),110,'9ab8ff',ang=38); luz('AREA',(1.5,-1,2),(0,0,.8),18,'ffd9a0',1.0)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=0)
        pessoa('voce',(.95,-.28,0),rad(-90), stand=True, wide=1.2, pup=.7, brow=.15, hands=[(-.25,-.2,1.0),(.25,-.2,1.0)])
        camera((2.1,-1.15,1.45),(0,-.3,.88),50)
    elif sid=='s17':
        mundo('0c0a20',1.0); luz('SPOT',(.8,1.2,2.4),(0,-.3,.8),120,'fff2c8',ang=36)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=0)
        camera((.18,1.45,1.08),(0,-.32,.8),62)
    elif sid=='s18':
        abre = ease((u-.30)*4)
        mundo('141c3d',1.0); luz('SPOT',(1.5,-.3,2.2),(0,-.3,.82),120,'fff2c8',ang=34)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=abre)
        sh = .03*(1-abre) if abre>0 else 0
        camera((1.3,-.3,1.0),(.02,-.3,.82),60,sh,t)
    elif sid=='s19':
        mundo('0c0a20',1.0); luz('SPOT',(1.6,-.2,2.3),(.1,-.3,.9),115,'fff2c8',ang=38)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((-.35,.5,0),0, abre=1)
        pessoa('voce',(.85,-.3,0),rad(-90), stand=True, wide=1.35, pup=.55, brow=.3, hp=-.12, hands=[(-.28,-.2,1.1),(.28,-.2,1.1)])
        camera((2.15,.75,1.45),(-.1,-.3,.92),48)
    elif sid=='s20':
        mundo('141c3d',1.0); luz('SPOT',(1.6,-.4,2.3),(0,-.3,.9),110,'ffd9a8',ang=38)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((-.35,.5,0),0, abre=1)
        incl = ease(u*1.8)
        pessoa('voce',(.55,-.28,0),rad(-90), stand=True, lean=rad(10+14*incl), hp=.35*incl, hy=.2*incl, wide=1.2, pup=.6, brow=.28,
               hands=[(-.2,-.3,1.0),(.22,-.3,1.05)])
        if u > .45:
            b = ease((u-.45)*3)
            box(I(),(.28,-.3,1.72),(.03,.66,.2),'ffffff',emit=.4)
            texto_x('foi sem querer',(.25,-.3,1.72),.085*b+.01,'22202a')
        camera((1.95,-1.05,1.4),(-.05,-.3,.98),50)
    else:
            box(B,(0,-.032,-.18),(.24,.004,.09),'3aa655',emit=.8)
            texto('SEGUINDO',(0,-.045,-.18),.052,'ffffff')
        dedo(B,Vector((.05,-.09,-.18)))
        camera((0,-1.6+.3*ease(u),1.3),(0,0,1.12),52)
    elif sid=='s08':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        pessoa('ela',(.45,1.35,0),rad(180), stand=True, lift=abs(math.sin(t*7))*.04, hands=[(-.3,-.1,.95),(.3,-.1,.95)])
        pessoa('voce',(-.4,.1-.5*u,0),rad(180), stand=True, lift=abs(math.sin(t*7+1))*.05, brow=.2, wide=1.1, look=(.2,0))
        camera((-1.7,-2.3+.4*u,1.75),(.1,.8,1.1),48)
    elif sid=='s09':
        if u < .5:
            w = u*2
            mundo('8a6a4a',.6); luz('AREA',(0,-1,2.6),(0,.5,1),45,'ffe0b0',1.4)
            box(I(),(0,0,-.06),(12,12,.1),'6e4a36')
            box(I(),(0,2.35,2),(10,.1,4.4),'c8875a')
            prateleira((0,1.8,0),rad(180))
            pessoa('ela',(.3,1.0,0),rad(180), stand=True, hp=.25, look=(0,-.4), hands=[(.25,-.35,1.15),(-.3,-.05,.9)])
            cyl(I(),(.48,.68,1.18),.07,.2,'e03a2f')
            pessoa('voce',(-.35,.15,0),rad(180), stand=True, lift=abs(math.sin(t*6))*.04, wide=1.15, brow=.2, look=(.3,0))
            camera((0,-2.3+.4*w,1.75),(0,.9,1.05),48)
        else:
            w = (u-.5)*2
            mundo('3a6a8a',.7); luz('AREA',(0,-1.5,2.6),(0,.5,1.2),50,'d8ecff',1.3)
            box(I(),(0,0,-.06),(12,12,.1),'8a8a94')
            box(I(),(0,2.0,1.6),(3.2,.15,1.1),'f0c040')
            texto('LOTÉRICA',(0,1.9,1.6),.34,'7a1a08')
            box(I(),(0,1.15,.55),(3.0,.5,1.1),'5a7a9a')
            box(I(),(0,1.15,1.12),(3.0,.55,.06),'d8dce8')
            for i,x in enumerate((-.8,0,.8)):
                pessoa('ela' if i==1 else 'voce',(x,.35-.2*w,0),0, stand=True, lift=abs(math.sin(t*5+i*2))*.03, wide=1.1 if i==1 else 1.05)
            camera((0,-2.6+.4*w,1.8),(0,.8,1.1),48)
    elif sid=='s10':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        vira = ease((u-.35)*3)
        pessoa('ela',(0,1.2,0),rad(180), stand=True, hy=-.9*vira, look=(-.5*vira,0), wide=1.0+.3*vira, brow=.25*vira)
        if vira < .9:
            pessoa('voce',(-.1,.0,0),rad(180), stand=True, lift=abs(math.sin(t*7))*.05*(1-vira), wide=1.1, brow=.2)
        else:
            palmeira((-.1,-.05,0),0, math.sin(t*3)*.5)
            pessoa('voce',(-.1,.18,0),rad(180), stand=True, wide=1.3, pup=.65, brow=.35, hands=[(-.5,-.15,2.0),(.55,-.15,2.05)])
            for sx in (-1,1):
                seg(I(),(-.1+sx*.5,.05,2.0),(-.1+sx*.85,.05,2.35),.04,.012,'2f9e4f')
        camera((0,-3.5+.4*ease(u),2.0),(0,.8,1.2),46)
    elif sid=='s11':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'ffb8d8',1.2)
        B = T((0,0,1.15)) @ Rx(rad(-6))
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'fdf2f8',emit=.5)
        cores = ['e8a41e','3aa655','3a7bd5','c23b55','f0a030','7b46c4','2f9e4f','e03a2f','ffd9a8']
        for i in range(9):
            gx = -.105 + (i%3)*.105; gz = .20 - (i//3)*.20
            box(B,(gx,-.026,gz),(.09,.004,.16),cores[i],emit=.25)
            ap = ease((u*1.15 - i*.09)*4)
            if ap > .05:
                ball(B,(gx,-.04,gz+.03),(.032*ap,.012,.032*ap),'e03a2f',10,emit=.8)
        dedo(B,Vector((.08,-.09,-.05+.06*math.sin(t*9))))
        camera((0,-1.55+.35*ease(u),1.3),(0,0,1.12),52)
    elif sid=='s12':
        mundo('3a2c5e',.85); luz('SUN',(2,-4,3),(0,0,0),1.6,'ffe8b0')
        pan = (u-.5)*1.6
        for i,x in enumerate((-1.15,0,1.15)):
            bob = .05*math.sin(t*2+i*2)
            B = T((x,-.2,1.25+bob)) @ Rz(rad((i-1)*4))
            box(B,(0,0,0),(.82,.04,1.05),'ffffff')
            box(B,(0,-.025,0),(.70,.006,.93),'bfe3ff',emit=.3)
            if i==0:
                box(B,(0,-.04,.18),(.5,.01,.06),'1a1210')
                box(B,(0,-.04,.24),(.56,.01,.05),'e8a41e')
                box(B,(.2,-.04,.05),(.05,.01,.3),'e03a2f')
                box(B,(0,-.04,-.22),(.4,.01,.3),'f4ead8')
            elif i==1:
                box(B,(0,-.04,.08),(.42,.01,.58),'f6f2e8')
                ball(B,(0,-.045,.22),(.11,.008,.13),'d99b73')
                box(B,(0,-.04,-.18),(.34,.01,.10),'3a7bd5')
                box(B,(0,-.04,-.30),(.28,.01,.06),'22202a')
            else:
                box(B,(0,-.035,-.05),(.7,.006,.55),'f4d03a',emit=.2)
                ball(B,(0,-.05,.05),(.16,.01,.22),'e8b98a')
                for k in range(3):
                    ball(B,(-.08+k*.08,-.055,-.14),(.035,.008,.05),'e8b98a')
        camera((pan,-2.0,1.55),(pan*.6,0,1.25),48)
    elif sid=='s13':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'b8d0ff',1.2)
        B = T((0,0,1.15)) @ Rx(rad(-6))
        box(B,(0,0,0),(.36,.035,.72),'1c1c26')
        box(B,(0,-.02,0),(.325,.006,.66),'bfe3ff',emit=.55)
        box(B,(0,-.026,.18),(.7,.004,.5),'ffd9a8',emit=.2)
        ball(B,(-.08,-.03,.18),(.09,.008,.12),'c23b55')
        balao = ease((u-.25)*3)
        if balao > .05:
            box(B,(-.02,-.032,-.08),(.26*balao,.004,.11),'ffffff',emit=.5)
            texto('sumida',(0,-.045,-.08),.065*balao,'22202a')
        box(B,(.10,-.032,-.24),(.12,.004,.07),'3aa655',emit=.6)
        camera((0,-1.6+.35*ease(u),1.3),(0,0,1.12),52)
    elif sid=='s14':
        mundo('101830',.9); luz('SUN',(-2,-3,4),(0,0,0),.7,'8aa0ff'); luz('POINT',(-1.4,1.2,3.2),(0,0,1),26,'ffd9a0')
        box(I(),(0,0,-.06),(12,12,.1),'3a3a44')
        box(I(),(0,1.2,.8),(5,.35,1.6),'8a8a94')
        box(I(),(0,1.2,1.63),(5,.4,.06),'c23b55')
        ball(I(),(-2.2,2.6,3.4),.28,'f4ecd8',16,emit=1.2)
        relogio((1.9,.4,2.5),rad(180))
        pulo = clamp((u-.15)/.6)
        x = -1.2 + pulo*2.4; z = math.sin(pulo*math.pi)*1.5
        pessoa('voce',(x,1.15,z),rad(90), stand=True, lift=0, lean=rad(18), brow=.25, wide=1.2,
               hands=[(-.35,-.2,1.1),( -.1,-.35,1.3)])
        camera((0,-2.6+.5*ease(u),1.9),(0,.9,1.2),48)
    elif sid=='s15':
        mundo('141c3d',1.0); luz('AREA',(-1.2,1.6,2.2),(0,0,.8),26,'9ab8ff',1.0); luz('POINT',(0,-.8,1.8),(0,0,1),7,'ffd9a0')
        quarto()
        cama((-.4,.5,0),0, abre=0)
        box(I(),(.75,-.7,.02),(.9,1.4,.03),'8a2f3f')
        pessoa('voce',(1.05,.5,0),rad(-72), stand=True, wide=1.25, pup=.7, brow=.15, look=(.3,.1), hands=[(-.25,-.2,1.05),(.25,-.2,1.05)])
        camera((0,-3.1+.5*ease(u),2.1),(0,.4,.9),42)
    elif sid=='s16':
        mundo('141c3d',1.0); luz('AREA',(-1.0,1.2,2.0),(0,0,.8),30,'9ab8ff',1.0)
        quarto()
        cama((0,.5,0),0, abre=0)
        camera((-.9,-1.15,1.25+.15*ease(u)),(.05,-.3,.85),58)
    elif sid=='s17':
        mundo('0c0a20',1.0); luz('SPOT',(0,-1.4,2.8),(0,0,.8),120,'fff2c8',ang=36)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=0)
        texto('PERFIL',(0,-.9,1.9),.20,'ffd860')
        camera((1.15,-1.5+.3*ease(u),1.25),(0,-.3,.85),55)
    elif sid=='s18':
        abre = ease((u-.30)*4)
        mundo('141c3d',1.0); luz('SPOT',(0,-1.2,2.4),(0,0,.85),110,'fff2c8',ang=34)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=abre)
        sh = .03*(1-abre) if abre>0 else 0
        camera((.55,-1.35,1.15),(.05,-.32,.85),62,sh,t)
    elif sid=='s19':
        mundo('0c0a20',1.0); luz('SPOT',(0,-1.2,2.4),(0,0,.9),100,'fff2c8',ang=38)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((-.55,.5,0),0, abre=1)
        pessoa('voce',(.75,-.35,0),rad(-95), stand=True, wide=1.35, pup=.55, brow=.3, hp=-.12, hands=[(-.28,-.2,1.1),(.28,-.2,1.1)])
        camera((.1,-1.7+.45*ease(u),1.2),(.1,-.2,1.0),55)
    elif sid=='s20':
        mundo('141c3d',1.0); luz('SPOT',(0,-1.2,2.4),(0,0,.9),105,'ffd9a8',ang=38)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((-.55,.5,0),0, abre=1)
        incl = ease(u*1.8)
        pessoa('voce',(.35,-.15,0),rad(-95), stand=True, lean=rad(10+14*incl), hp=.35*incl, hy=.2*incl, wide=1.2, pup=.6, brow=.28,
               hands=[(-.2,-.3,1.0),(.22,-.3,1.05)])
        if u > .45:
            b = ease((u-.45)*3)
            box(I(),(-.15,-.75,1.75),(.62*b,.02,.20),'ffffff',emit=.4)
            texto('foi sem querer',(-.15,-.78,1.75),.075*b,'22202a')
        camera((.15,-1.75+.4*ease(u),1.3),(-.1,-.2,1.05),55)
    else:
        mundo('2c2440',.9); luz('AREA',(1,-1.2,2.4),(0,0,.8),40,'ffd9a8',1.2)
        box(I(),(0,0,-.06),(10,10,.1),'4a3628')
        box(I(),(0,2.3,2),(9,.1,4),'5a4a6a')
        escada_tapete((0,.1,0),0)
        deitado((0,.15,0),rad(180))
        if u > .78:
            texto('Educadamente.',(0,-1.15,1.85),.17,'ffd860')
        camera((0,-2.5+.7*ease(u),1.9),(0,.2,.7),46)

def limpar():
    for o in list(sc.collection.objects): bpy.data.objects.remove(o)
    for col in (bpy.data.lights, bpy.data.cameras, bpy.data.curves):
        for d in list(col):
            if d.users == 0: col.remove(d)

def render(c, t, path):
    limpar(); cena(c['id'], t, c['dur']); sc.render.filepath = path; bpy.ops.render.render(write_still=True)

import os
if PREVIEW:
    for i,c in enumerate(TL['cenas']):
        render(c, c['dur']*(.9 if c['id'] in ('s01','s17') else .5), os.path.abspath('build/preview/%02d.jpg'%i))
else:
    for n in range(SHARD, TL['quadros'], TOTAL):
        c = next(c for c in TL['cenas'] if c['q0'] <= n < c['q1'])
        render(c, (n-c['q0'])/TL['fps'], os.path.abspath('build/frames/f%05d.jpg'%n))
