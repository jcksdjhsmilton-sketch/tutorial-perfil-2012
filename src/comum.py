import json, glob, os, subprocess
FPS = 30
VOZ_DUR = 48.51
CORTES = [0.0, 4.22, 6.6, 7.6, 9.46, 12.9, 14.18, 16.76, 20.2, 22.5, 25.66, 28.38, 30.94, 33.48, 35.92, 36.96, 39.04, 40.22, 41.36, 44.36, 47.62]
PALAVRAS = [('Se', 0.0, 0.16), ('você', 0.16, 0.36), ('visualizou', 0.36, 0.92), ('sem', 0.92, 1.14), ('querer', 1.14, 1.44), ('o', 1.44, 1.6), ('perfil', 1.6, 1.88), ('de', 1.88, 2.0), ('alguém', 2.0, 2.18), ('que', 2.18, 2.34), ('você', 2.34, 2.52), ('conhecia', 2.52, 3.04), ('em', 3.04, 3.2), ('2012,', 3.2, 3.76), ('a', 4.22, 4.3), ('maioria', 4.3, 4.52), ('das', 4.52, 4.78), ('pessoas', 4.78, 5.1), ('joga', 5.1, 5.42), ('o', 5.42, 5.48), ('celular', 5.48, 5.78), ('longe.', 5.78, 6.2), ('Isso', 6.6, 6.78), ('é', 6.78, 6.88), ('um', 6.88, 7.0), ('erro.', 7.0, 7.24), ('Repara,', 7.6, 8.02), ('ela', 8.4, 8.54), ('já', 8.54, 8.76), ('viu.', 8.76, 9.08), ('Tá', 9.46, 9.54), ('com', 9.54, 9.68), ('um', 9.68, 9.8), ('pão', 9.8, 9.88), ('de', 9.88, 10.0), ('queijo', 10.0, 10.24), ('parado', 10.24, 10.72), ('no', 10.72, 10.86), ('ar', 10.86, 11.1), ('tentando', 11.1, 11.54), ('lembrar', 11.54, 11.92), ('quem', 11.92, 12.1), ('é', 12.1, 12.22), ('você.', 12.22, 12.5), ('São', 12.9, 13.08), ('3', 13.08, 13.34), ('passos.', 13.34, 13.92), ('Primeiro,', 14.18, 14.62), ('segue', 14.98, 15.12), ('ela', 15.12, 15.48), ('no', 15.48, 15.84), ('aplicativo.', 15.84, 16.48), ('Depois', 16.76, 17.06), ('na', 17.06, 17.28), ('rua,', 17.28, 17.6), ('no', 17.84, 17.98), ('mercado,', 17.98, 18.34), ('na', 18.74, 18.82), ('fila', 18.82, 19.18), ('da', 19.18, 19.28), ('lotérica.', 19.28, 19.74), ('Se', 20.2, 20.32), ('ela', 20.32, 20.4), ('olhar', 20.4, 20.6), ('pra', 20.6, 20.76), ('trás,', 20.76, 21.16), ('você', 21.38, 21.56), ('é', 21.56, 21.66), ('um', 21.66, 21.72), ('coqueiro.', 21.72, 22.16), ('Segundo,', 22.5, 22.98), ('curte', 23.3, 23.58), ('todas', 23.58, 23.92), ('as', 23.92, 24.22), ('fotos.', 24.22, 24.54), ('Todas.', 24.92, 25.36), ('A', 25.66, 25.74), ('da', 25.74, 25.82), ('faculdade,', 25.82, 26.32), ('a', 26.7, 26.72), ('do', 26.72, 26.82), ('crachá,', 26.82, 27.32), ('a', 27.52, 27.56), ('do', 27.56, 27.68), ('pé', 27.68, 27.8), ('na', 27.8, 27.92), ('praia.', 27.92, 28.38), ('Comenta', 28.38, 28.9), ('sumida', 28.9, 29.52), ('naquela', 29.52, 29.8), ('posto', 29.8, 30.22), ('hoje.', 30.22, 30.56), ('Terceiro,', 30.94, 31.44), ('pula', 31.66, 31.92), ('o', 31.92, 32.0), ('muro.', 32.0, 32.34), ('Três', 32.6, 32.8), ('da', 32.8, 32.92), ('manhã.', 32.92, 33.26), ('Fica', 33.48, 33.66), ('em', 33.66, 33.74), ('pé', 33.74, 33.92), ('do', 33.92, 34.02), ('lado', 34.02, 34.28), ('da', 34.28, 34.46), ('cama', 34.46, 34.8), ('vendo', 34.8, 35.04), ('ela', 35.04, 35.22), ('dormir.', 35.22, 35.54), ('Ela', 35.92, 36.0), ('dorme', 36.0, 36.3), ('de', 36.3, 36.38), ('lado.', 36.38, 36.66), ('Agora', 36.96, 37.38), ('sim', 37.38, 37.72), ('você', 37.72, 37.92), ('tá', 37.92, 38.1), ('vendo', 38.1, 38.28), ('o', 38.28, 38.38), ('perfil.', 38.38, 38.8), ('Aí', 39.04, 39.2), ('ela', 39.2, 39.36), ('abre', 39.36, 39.58), ('o', 39.58, 39.72), ('olho.', 39.72, 39.94), ('Você', 40.22, 40.44), ('não', 40.44, 40.66), ('pisca.', 40.66, 41.18), ('Chega', 41.36, 41.68), ('bem', 41.68, 41.92), ('pertinho', 41.92, 42.48), ('e', 42.48, 42.58), ('sussurra.', 42.58, 43.06), ('Foi', 43.32, 43.52), ('sem', 43.52, 43.68), ('querer.', 43.68, 43.96), ('Depois', 44.36, 44.64), ('deita', 44.64, 45.04), ('no', 45.04, 45.14), ('tapete', 45.14, 45.64), ('e', 45.64, 45.86), ('espera', 45.86, 46.16), ('ela', 46.16, 46.34), ('te', 46.34, 46.48), ('seguir', 46.48, 46.7), ('de', 46.7, 46.86), ('volta.', 46.86, 47.14), ('Educadamente.', 47.62, 48.12)]
PAUSAS = []
CENAS = [('s01', 'Se você visualizou sem querer o perfil de alguém que você conhecia em dois mil e doze,', 6, [('ding', 0.68), ('clique', 0.05)]), ('s02', 'a maioria das pessoas joga o celular longe.', 0, [('whoosh2', 0.1)]), ('s03', 'Isso é um erro.', 4, [('boom', 0)]), ('s04', 'Repara: ela já viu.', 0, [('ding', 0.05)]), ('s05', 'Tá com o pão de queijo parado no ar, tentando lembrar quem é você.', 0, [('coracao', 0.15)]), ('s06', 'São três passos.', 4, [('boom', 0)]), ('s07', 'Primeiro, segue ela. No aplicativo.', 0, [('clique', 0.55)]), ('s08', 'Depois na rua. No mercado. Na fila da lotérica.', 2, [('passos', 0.05)]), ('s09', 'Se ela olhar pra trás, você é um coqueiro.', 0, [('ding', 0.35)]), ('s10', 'Segundo, curte todas as fotos. Todas.', 0, [('clique', 0.3), ('clique', 0.6)]), ('s11', 'A da faculdade, a do crachá, a do pé na praia.', 0, [('ding', 0.15)]), ('s12', 'Comenta "sumida" na que ela postou hoje.', 0, [('clique', 0.4)]), ('s13', 'Terceiro, pula o muro. Três da manhã.', 4, [('boom', 0)]), ('s14', 'Fica em pé do lado da cama, vendo ela dormir.', 0, [('passos', 0.1)]), ('s15', 'Ela dorme de lado.', 0, [('suspense', 0.1)]), ('s16', 'Agora sim você tá vendo o perfil.', 0, [('ding', 0.2)]), ('s17', 'Aí ela abre o olho.', 6, [('suspense', 0)]), ('s18', 'Você não pisca.', 4, [('ding', 0.1)]), ('s19', 'Chega bem pertinho e sussurra: "foi sem querer".', 0, [('whoosh2', 0.05)]), ('s20', 'Depois deita no tapete e espera ela te seguir de volta.', 2, [('passos', 0.1)]), ('s21', 'Educadamente.', 10, [('ding', 0.3)])]
def voz():
    a = [f for e in ('mp3','wav','m4a','ogg') for f in glob.glob('audio/*.'+e)]
    return a[0] if a else None

def gerar():
    total = VOZ_DUR
    v = voz()
    if v:
        total = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
    esc = total / VOZ_DUR
    if v and len(CORTES) == len(CENAS):
        cortes = [round(c*esc, 3) for c in CORTES]
        cortes[0] = 0.0
        palavras = [dict(word=w, start=round(s*esc,3), end=round(e*esc,3)) for w, s, e in PALAVRAS]
    else:
        pesos = [len(c[1]) + c[2] for c in CENAS]
        cortes, ac = [0.0], 0
        for i, p in enumerate(pesos[:-1]):
            ac += p
            alvo = ac / sum(pesos) * total
            perto = min(PAUSAS, key=lambda s: abs(s*esc - alvo))*esc
            if abs(perto - alvo) < .8 and perto > cortes[-1] + .8:
                alvo = perto
            cortes.append(max(alvo, cortes[-1] + .6))
        palavras = []
    cortes.append(total + .65)
    q = [round(c*FPS) for c in cortes]
    cenas = [dict(id=c[0], fala=c[1], ini=q[i]/FPS, dur=(q[i+1]-q[i])/FPS, q0=q[i], q1=q[i+1], sons=c[3]) for i, c in enumerate(CENAS)]
    os.makedirs('build', exist_ok=True)
    json.dump(dict(fps=FPS, quadros=q[-1], cenas=cenas), open('build/timeline.json','w'), ensure_ascii=False, indent=1)
    json.dump(palavras, open('build/words.json','w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    gerar()
