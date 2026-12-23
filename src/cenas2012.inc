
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
