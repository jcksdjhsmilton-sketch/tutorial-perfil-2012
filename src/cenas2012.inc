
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
    box(M,(0,0,-.06),(14,14,.1),'6a6a72')
    box(M,(0,0,-.01),(5.2,14,.02),'3f3f47')
    box(M,(-3.4,0,.0),(2.4,14,.03),'9a9aa2')
    box(M,(3.4,0,.0),(2.4,14,.03),'9a9aa2')
    for yy in range(-6,7):
        box(M,(0,yy*1.15,.005),(.14,.6,.012),'f4f4f4')
    casa((-3.7,3.6,0),0,'e8a0a8')
    casa((3.9,4.0,0),0,'a8c8e8','5a4a6a')
    casa((-3.9,-1.8,0),0,'f4d8a8','3a7a5a')
    casa((3.9,-2.4,0),0,'b8e0b8','8a3a2a')
    arvore((-2.9,1.6,0)); arvore((2.9,-.6,0),1.2); arvore((-2.9,-3.4,0),.9); arvore((2.9,2.8,0),1.1)
    carro((2.25,1.9,0),rad(90),'e03a2f')
    carro((-2.25,-2.3,0),rad(90),'3a7bd5')
    for lx,ly in ((-2.7,.8),(2.7,-1.8)):
        cyl(M,(lx,ly,1.7),.035,3.4,'2f3542')
        ball(M,(lx,ly,3.45),.10,'fff0c0',10,emit=5)
    luz('POINT',(-2.7,.6,3.3),(0,0,1),22,'ffd9a0')
    mercado_fachada((0,5.2,0))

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


def texto_rot(body, pos, size, c, a=0.0):
    cu = bpy.data.curves.new('t','FONT'); cu.body = body; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = .008; cu.offset = size*.015
    cu.materials.append(mat(c,.7))
    obj(cu, T(pos) @ Ry(a) @ Rx(rad(90)))

def celular_ui(pos, usuario='@julia78', nome='Julia78', seguindo=False, visualizou=False, curtidas=0, grade=True, ang=0.0):
    B = T(pos) @ Ry(ang)
    ca, sa = math.cos(ang), math.sin(ang)
    def P(dx, dy, dz): return (pos[0]+dx*ca+dz*sa, pos[1]+dy, pos[2]-dx*sa+dz*ca)
    box(B,(0,0,0),(.44,.045,.98),'15151f')
    box(B,(0,-.024,0),(.40,.006,.90),'edf3ff',emit=.35)
    box(B,(0,-.028,.415),(.40,.004,.07),'ffffff',emit=.3)
    texto_rot(usuario, P(-.07,-.036,.415), .052, '22202a', ang)
    ball(B,(-.185,-.03,.415),(.02,.006,.02),'e03a2f',10,emit=.8)
    ball(B,(.185,-.03,.415),(.016,.006,.016),'3a7bd5',10,emit=.6)
    obj(malha(('cone',1.0),mat('c23b55')), B @ T((-.11,-.03,.26)) @ Rx(rad(90)) @ S(.105,.105,.015))
    texto_rot(nome[0], P(-.11,-.045,.26), .11, 'ffffff', ang)
    texto_rot(nome, P(.075,-.032,.295), .070, '1a1210', ang)
    texto_rot(usuario, P(.075,-.032,.22), .046, '5a6a8a', ang)
    for num, lab, x in (('128','posts',-.13),('2,4 mil','seguidores',0),('312','seguindo',.13)):
        texto_rot(num, P(x,-.032,.095), .056, '1a1210', ang)
        texto_rot(lab, P(x,-.032,.04), .029, '5a6a8a', ang)
    box(B,(0,-.028,-.045),(.34,.006,.085),'8a8a94' if seguindo else '3a7bd5',emit=.25)
    texto_rot('SEGUINDO' if seguindo else 'SEGUIR', P(0,-.036,-.045), .055, 'ffffff', ang)
    box(B,(0,-.028,-.105),(.40,.004,.012),'c9d4e8')
    if grade:
        cores = ['e8a41e','3aa655','3a7bd5','c23b55','f0a030','7b46c4','2f9e4f','e03a2f','ffd9a8']
        for i in range(9):
            gx = -.125 + (i%3)*.125; gz = -.185 - (i//3)*.115
            box(B,(gx,-.028,gz),(.108,.005,.108),cores[i],emit=.18)
            ball(B,(gx,-.034,gz+.02),(.022,.006,.022),'f2ead8',8)
            box(B,(gx,-.033,gz-.028),(.05,.005,.035),'22202a')
            if i < curtidas:
                ball(B,(gx+.032,-.037,gz+.032),(.017,.007,.017),'e03a2f',8,emit=.8)
    if visualizou:
        box(B,(0,-.034,-.16),(.32,.006,.10),'e03a2f',emit=.9)
        texto_rot('VISUALIZOU', P(0,-.042,-.16), .060, 'ffffff', ang)
    return B

def casa(pos, yaw, cor, telh='8a3a2a'):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,.9),(2.0,1.6,1.8),cor)
    obj(malha(('cone',0.0),mat(telh)), B @ T((0,0,2.25)) @ S(1.35,1.05,.9))
    box(B,(-.52,-.82,1.15),(.5,.05,.55),'ffd9a8',emit=.9)
    box(B,(.52,-.82,1.15),(.5,.05,.55),'bfe3ff',emit=.5)
    box(B,(0,-.82,.45),(.45,.06,.9),'5c3016')
    box(B,(0,-.86,.92),(.55,.03,.06),'f4ead8')

def arvore(pos, esc=1.0):
    B = T(pos)
    cyl(B,(0,0,.6*esc),.09*esc,1.2*esc,'6b4423',.7)
    ball(B,(0,0,1.55*esc),(.55,.55,.5),'2f9e4f')
    ball(B,(-.35,.1,1.25*esc),(.38,.38,.34),'3aa655')
    ball(B,(.35,-.08,1.3*esc),(.4,.4,.36),'278a44')

def carro(pos, yaw, cor):
    B = T(pos) @ Rz(yaw)
    box(B,(0,0,.45),(1.7,.72,.45),cor)
    box(B,(-.08,0,.82),(.9,.62,.42),cor)
    box(B,(-.08,-.32,.82),(.8,.02,.3),'bfe3ff',emit=.4)
    box(B,(-.08,.32,.82),(.8,.02,.3),'bfe3ff',emit=.4)
    for x in (-.55,.55):
        for y in (-.37,.37):
            ball(B,(x,y,.17),(.17,.07,.17),'14141c')
    ball(B,(.86,-.2,.5),(.05,.09,.07),'fff0c0',8,emit=1.2)
    ball(B,(.86,.2,.5),(.05,.09,.07),'fff0c0',8,emit=1.2)

def mercado_fachada(pos):
    B = T(pos)
    box(B,(0,0,1.1),(3.6,.7,2.2),'f4ead8')
    box(B,(0,-.38,1.95),(3.1,.08,.55),'c23b55',emit=.3)
    texto('MERCADO',(pos[0],pos[1]-.45,pos[2]+1.95),.30,'ffffff')
    for i in range(7):
        box(B,(-1.5+i*.5,-.55,1.5),(.46,.5,.05),'e03a2f' if i%2 else 'ffffff')
    box(B,(0,-.37,.55),(.9,.06,1.1),'9ad1ff',emit=.6)
    for i,x in enumerate((-1.25,0,1.25)):
        box(B,(x,-.75,.22),(.85,.5,.44),'8a5a30')
        for k in range(5):
            ball(B,(x-.25+(k%3)*.25,-.85+(k//3)*.2,.5),.085,('f08a1e','e03a2f','f4d03a')[i])

def mercado_interior():
    M = I()
    box(M,(0,0,-.06),(12,12,.1),'8a8a94')
    for i in range(-2,3):
        box(M,(i*1.3,0,-.005),(1.15,12,.012),'a8a8b2')
    box(M,(0,2.6,1.8),(9,.15,3.6),'f4ead8')
    box(M,(0,2.5,3.1),(4.4,.08,.7),'c23b55',emit=.3)
    texto('MERCADO',(0,2.44,3.1),.44,'ffffff')
    for x in (-2,0,2):
        box(M,(x,.8,3.3),(1.5,.2,.06),'ffffff',emit=2.4)
        luz('AREA',(x,.6,3.1),(x,.6,1),30,'e8f4ff',1.2)
    cores = ['e03a2f','f0a030','3aa655','3a7bd5','e8a41e','c23b55']
    for sx in (-2.3,2.3):
        B = T((sx,2.05,0))
        box(B,(0,0,1.0),(1.9,.45,2.0),'7a4320')
        for prateleira_z in (.45,.95,1.45):
            box(B,(0,-.24,prateleira_z),(1.8,.04,.04),'c98a3c')
            for i in range(6):
                cyl(B,(-.75+i*.3,-.26,prateleira_z+.16),.07,.28,cores[(i+int(prateleira_z*10))%6])
    for i,x in enumerate((-1.4,0,1.4)):
        box(M,(x,-1.0,.25),(.95,.6,.5),'8a5a30')
        for k in range(6):
            ball(M,(x-.25+(k%3)*.25,-1.1+(k//3)*.22,.55),.085,('f08a1e','e03a2f','f4d03a')[i])

# ---------- cenas ----------
def cena(sid, t, dur):
    u = t/dur if dur > 0 else 0
    if sid=='s01':
        mundo('241a3d',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),50,'b8d0ff',1.2)
        celular_ui((0,0,1.18), visualizou=(u>.68), curtidas=3)
        dedo(I(), Vector((.13,-.10,1.00+.02*math.sin(t*22))))
        camera((0,-1.85+.35*ease(u),1.38),(0,0,1.15),50,.015*ease((u-.68)*4) if u>.68 else 0,t)
    elif sid=='s02':
        mundo('3a3f5e',.7); luz('SUN',(-2,-3,4),(0,0,0),1.2,'cfd8ff')
        box(I(),(0,0,-.06),(12,12,.1),'4a4a58')
        torce = ease(min(1,u*1.6)); voo = clamp((u-.3)/.7)
        pessoa('voce',(0,0,0),0, stand=True, hr=torce*.5, hy=-torce*.4, brow=.25, wide=1.15,
               hands=[(-.3,-.15,.9+torce*.4),(.3,-.15,.9-torce*.2)])
        px = .3 + voo*1.5; pz = 1.1 + math.sin(voo*math.pi)*1.1 - voo*voo*.9
        celular_ui((px,1.2,pz), curtidas=2, ang=voo*1.1)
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
        for i,x in enumerate((-.48,0,.48)):
            ap = ease((u*1.25-i*.22)*3)
            if ap > .05:
                obj(malha(('cone',1.0),mat('f0c040')), T((x,0,1.35)) @ Rx(rad(90)) @ S(.40,.40,.07))
                texto(str(i+1),(x,-.07,1.35),.52*ap+.04,'1a1230')
        camera((0,-3.3+.4*ease(u),1.55),(0,0,1.3),35)
    elif sid=='s07':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'b8d0ff',1.2)
        celular_ui((0,0,1.18), seguindo=(u>.55), curtidas=2)
        dedo(I(), Vector((.05,-.10,1.13+.03*math.sin(t*9))))
        camera((0,-1.8+.3*ease(u),1.38),(0,0,1.15),50)
    elif sid=='s08':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        ex = .7 - 1.3*u
        pessoa('ela',(ex,1.0,0),rad(-90), stand=True, lift=abs(math.sin(t*7))*.04, hy=-.4, look=(.3,0), hands=[(-.3,-.1,.95),(.3,-.1,.95)])
        pessoa('voce',(ex+1.15,.55,0),rad(-90), stand=True, lift=abs(math.sin(t*7+1))*.05, brow=.2, wide=1.15, look=(.2,0), hy=-.3)
        camera((0,-3.6+.3*u,2.0),(0,1.3,1.15),46)
    elif sid=='s09':
        if u < .5:
            w = u*2
            mundo('f4ead8',.6); luz('AREA',(0,-1,2.8),(0,.8,1.2),55,'fff2d8',1.6)
            mercado_interior()
            pessoa('ela',(0,.1,0),0, stand=True, lift=abs(math.sin(t*6))*.03, hp=.22, look=(.4,-.3), hands=[(-.25,-.5,1.0),(.25,-.5,1.0)])
            B = T((0,-.62,0))
            box(B,(0,0,.55),(.58,.55,.55),'b8c4d4')
            box(B,(0,-.29,.72),(.5,.03,.35),'8a9ab0')
            seg(B,(-.25,-.28,.82),(-.25,-.55,1.02),.025,.025,'5a6a7a'); seg(B,(.25,-.28,.82),(.25,-.55,1.02),.025,.025,'5a6a7a')
            for wx in (-.22,.22):
                ball(B,(wx,-.18,.12),(.09,.05,.09),'2b3350')
            pessoa('voce',(-.55,-.75,0),0, stand=True, lift=abs(math.sin(t*6+1))*.04, wide=1.2, brow=.2, look=(.4,0), hy=.5)
            camera((0,-3.3+.4*w,2.0),(0,.5,1.2),46)
        else:
            w = (u-.5)*2
            mundo('3a6a8a',.7); luz('AREA',(0,-1.5,2.6),(0,.5,1.2),50,'d8ecff',1.3)
            box(I(),(0,0,-.06),(12,12,.1),'8a8a94')
            box(I(),(0,2.2,1.5),(4.2,.25,2.6),'f0c040')
            box(I(),(0,2.05,2.35),(3.6,.08,.6),'e03a2f',emit=.3)
            texto('LOTÉRICA',(0,1.98,2.35),.38,'ffffff')
            for lx in (-1.2,0,1.2):
                box(I(),(lx,2.02,1.15),(.95,.06,1.3),'bfe3ff',emit=.7)
            box(I(),(0,1.15,.5),(4.0,.5,1.0),'5a7a9a')
            box(I(),(0,1.15,1.02),(4.0,.55,.06),'d8dce8')
            for i,x in enumerate((-.85,0,.85)):
                pessoa('ela' if i==1 else 'voce',(x,.3-.15*w,0),0, stand=True, lift=abs(math.sin(t*5+i*2))*.03, wide=1.15 if i==1 else 1.05)
            camera((0,-3.1+.4*w,1.9),(0,.9,1.2),46)
    elif sid=='s10':
        mundo('7aa0c8',.7); luz('SUN',(-2,-3,4),(0,0,0),1.5,'fff0dd')
        rua()
        vira = ease((u-.35)*3)
        pessoa('ela',(.85,1.1,0),rad(-70), stand=True, hy=-1.0*vira, look=(-.5*vira,0), wide=1.0+.3*vira, brow=.25*vira)
        if vira < .9:
            pessoa('voce',(-.15,.15,0),rad(180), stand=True, lift=abs(math.sin(t*7))*.05*(1-vira), wide=1.1, brow=.2)
        else:
            palmeira((-.15,-.05,0),0, math.sin(t*3)*.5)
            pessoa('voce',(-.15,.18,0),rad(180), stand=True, wide=1.3, pup=.65, brow=.35, hands=[(-.5,-.15,2.0),(.55,-.15,2.05)])
            for sx in (-1,1):
                seg(I(),(-.15+sx*.5,.05,2.0),(-.15+sx*.85,.05,2.35),.04,.012,'2f9e4f')
        camera((0,-3.9+.4*ease(u),2.1),(0,.9,1.3),46)
    elif sid=='s11':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'ffb8d8',1.2)
        curt = int(clamp((u-.08)*1.5,0,1)*9)
        celular_ui((0,0,1.18), curtidas=curt)
        for k,(hx,hz) in enumerate(((-.42,1.45),(.42,1.3),(-.38,.85))):
            puls = .5+.5*math.sin(t*6+k*2)
            ball(I(),(hx,-.15,hz),(.035+.02*puls,.015,.035+.02*puls),'e03a2f',10,emit=.9)
        dedo(I(), Vector((.10,-.10,1.05+.05*math.sin(t*9))))
        camera((0,-1.85+.35*ease(u),1.38),(0,0,1.15),50)
    elif sid=='s12':
        mundo('2c2440',.8); luz('AREA',(1,-1.5,2.2),(0,0,1),55,'b8d0ff',1.2)
        celular_ui((0,0,1.18), grade=False, curtidas=4)
        box(I(),(0,-.034,1.38),(.34,.006,.30),'ffd9a8',emit=.25)
        ball(I(),(0,-.04,1.44),(.075,.008,.075),'e6b491',14)
        box(I(),(0,-.04,1.28),(.20,.006,.12),'c23b55')
        balao = ease((u-.2)*3)
        if balao > .05:
            box(I(),(0,-.045,.92),(.32*balao,.006,.13),'ffffff',emit=.6)
            texto('"sumida"',(0,-.055,.92),.082*balao+.01,'22202a')
            ball(I(),(-.20,-.05,.92),(.022,.008,.022),'e03a2f',8,emit=.8)
        dedo(I(), Vector((.12,-.10,.98+.02*math.sin(t*8))))
        camera((0,-1.85+.35*ease(u),1.38),(0,0,1.15),50)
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
        camera((0,-3.2+.4*ease(u),1.9),(0,.7,1.3),42)
    elif sid=='s14':
        mundo('141c3d',1.0); luz('AREA',(-1.2,1.6,2.2),(0,0,.8),26,'9ab8ff',1.0); luz('POINT',(1.8,-.8,1.9),(0,-.3,1),14,'ffd9a0')
        quarto()
        cama((-.4,.5,0),0, abre=0)
        box(I(),(.85,-.55,.02),(.95,1.3,.03),'8a2f3f')
        pessoa('voce',(1.05,-.3,0),rad(-90), stand=True, wide=1.25, pup=.7, brow=.15, look=(.3,.1), hands=[(-.25,-.2,1.05),(.25,-.2,1.05)])
        camera((2.6,-1.8,1.7),(.3,-.3,.95),44)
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
        camera((2.3,-1.1,1.5),(.2,-.3,.9),50)
    elif sid=='s17':
        mundo('0c0a20',1.0); luz('SPOT',(.8,1.2,2.4),(0,-.3,.8),120,'fff2c8',ang=36)
        box(I(),(0,0,-.06),(8,8,.1),'1a1428')
        cama((0,.5,0),0, abre=0)
        camera((.35,1.05,1.05),(0,-.32,.8),62)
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
        camera((2.6,-.9,1.6),(-.1,-.3,.95),48)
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
        camera((2.4,-1.3,1.5),(-.05,-.3,1.0),50)
    else:
        mundo('2c2440',.9); luz('AREA',(1,-1.2,2.4),(0,0,.8),40,'ffd9a8',1.2)
        box(I(),(0,0,-.06),(10,10,.1),'4a3628')
        box(I(),(0,2.3,2),(9,.1,4),'5a4a6a')
        escada_tapete((0,.1,0),0)
        deitado((0,.15,0),rad(180))
        if u > .78:
            texto('Educadamente.',(0,-1.15,1.85),.17,'ffd860')
        camera((0,-2.5+.7*ease(u),1.9),(0,.2,.7),46)
