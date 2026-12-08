WA=open('post-06-quem-entrega.html',encoding='utf8').read().split('<div class="rodape">')[1].split('</div>\n</div>')[0]
CSS='''<style>
.cena{position:absolute;inset:0;z-index:1}
.chao{position:absolute;left:0;right:0;bottom:150px}
.fig{position:absolute;z-index:3;filter:drop-shadow(0 30px 30px rgba(0,0,0,.28)) drop-shadow(0 6px 8px rgba(0,0,0,.22))}
.contato{position:absolute;z-index:2;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.55),rgba(0,0,0,.25) 55%,transparent);filter:blur(6px)}
.projetada{position:absolute;z-index:2;opacity:.22;filter:brightness(0) blur(14px);transform-origin:bottom center}
.luz{position:absolute;border-radius:50%;pointer-events:none}
.titulo{font-size:92px;max-width:560px;top:275px}
.topo{justify-content:center;top:50px}
.topo .logo,.escuro .topo .logo{height:auto}
.topo .logo,.escuro .topo .logo{flex-direction:column;gap:10px}
.topo .logo img,.escuro .topo .logo img{height:180px}
.escuro .topo .logo{background:none;padding:0;border-radius:0}
.nome{font-family:var(--t-titulo);font-weight:800;font-size:28px;letter-spacing:-.01em;color:var(--petroleo);white-space:nowrap}
.nome2{display:block;font-family:var(--t-texto);font-weight:700;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:var(--laranja);margin-bottom:4px}

.selo-phs{display:block;width:400px;height:auto;margin-top:34px;opacity:1}
.marca{position:absolute;z-index:1;left:50%;top:52%;width:900px;transform:translate(-50%,-50%);opacity:.07;filter:grayscale(.2)}
.apoio{max-width:390px;margin-top:0}
.escuro .apoio span{max-width:640px}
</style>'''
def post(nome,classe,cena,img,fx,fw,fb,sx,sw,titulo,apoio,cham,skew):
    SELO='<img class="selo-phs" src="img/selo-phs-distribuidora.png" alt="PHS Distribuidora de Gás">'
    apoio=apoio.replace('</span>',SELO+'</span>') if '</span>' in apoio else apoio+SELO
    fig=f'<img class="projetada" src="img/{img}" style="left:{fx}px;width:{fw}px;bottom:{fb}px;transform:skewX({skew}deg) scaleY(.32)">'
    fig+=f'<div class="contato" style="left:{sx}px;width:{sw}px;height:70px;bottom:{fb-34}px"></div>'
    fig+=f'<img class="fig" src="img/{img}" style="left:{fx}px;width:{fw}px;bottom:{fb}px">'
    h=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="brand.css">{CSS}</head><body>
<div class="post {classe}"><div class="cena">{cena}</div>{"" if classe else '<img class="marca" src="img/logo-phs-simbolo.png">'}{fig}
<div class="topo"><div class="logo"><img src="img/logo-phs.png" alt="PHS"></div></div>
<div class="titulo">{titulo}</div>
<div class="miolo"><p class="apoio">{apoio}</p></div>
<div class="rodape"><div class="chamada">{cham}</div><div class="rodape-w"></div>{WA}</div>
</div></body></html>'''.replace('<div class="rodape-w"></div><div class="chamada">Peça pelo WhatsApp</div>','')
    open(nome+'.html','w',encoding='utf8').write(h)

# 1 porta de casa (creme): parede, porta teal, soleira, tapete
c1='''<div style="position:absolute;left:0;right:0;top:0;bottom:330px;background:linear-gradient(180deg,#F4EFE7,#E9E1D4)"></div>
<div style="position:absolute;left:640px;width:330px;top:330px;bottom:330px;background:#E2D8C8;border-radius:6px 6px 0 0"></div>
<div style="position:absolute;left:665px;width:280px;top:355px;bottom:330px;background:linear-gradient(90deg,#0B5E66,#01858D 70%,#0A6D74);box-shadow:inset -18px 0 30px rgba(0,0,0,.18)"><i style="position:absolute;left:28px;top:330px;width:14px;height:44px;border-radius:7px;background:#F4EFE7"></i></div>
<div style="position:absolute;left:0;right:0;bottom:150px;height:180px;background:linear-gradient(180deg,#D9CDB9,#CBBDA6)"></div>
<div style="position:absolute;left:0;right:0;bottom:328px;height:6px;background:rgba(0,0,0,.08)"></div>
<div style="position:absolute;left:600px;width:420px;bottom:190px;height:70px;border-radius:10px;background:#8A6A4E;transform:perspective(400px) rotateX(55deg)"></div>'''
post('post-08-na-porta','','','av-entrega-cliente.png',470,560,200,520,480,
 'Pediu,<br><em>tá na porta.</em>','Em 25 a 30 minutos. Às vezes antes.','Peça pelo WhatsApp',-8)

# 2 rua (escuro): calçada, meio-fio, asfalto com faixa
c2='''<div style="position:absolute;left:0;right:0;bottom:150px;height:330px;background:linear-gradient(180deg,#0B2C30,#082326)"></div>
<div style="position:absolute;left:0;right:0;bottom:466px;height:14px;background:#2E5257"></div>
<div style="position:absolute;left:0;right:0;bottom:480px;height:60px;background:#17454A"></div>
<div style="position:absolute;bottom:250px;left:0;right:0;height:10px;background:repeating-linear-gradient(90deg,rgba(244,239,231,.35) 0 90px,transparent 90px 170px)"></div>
<div class="luz" style="left:380px;top:420px;width:900px;height:600px;background:radial-gradient(closest-side,rgba(91,196,203,.16),transparent)"></div>'''
post('post-09-saiu-pra-rua','escuro',c2,'av-caminhao.png',300,780,180,340,700,
 'Saiu agora<br><em>pra sua rua.</em>','<span style="position:relative;top:-125px;display:block">São 17 depósitos em Caxias. Sempre tem um perto.</span>','Peça pelo WhatsApp',-10)

# 3 portão (creme): muro e portão de grade, calçada
grade=''.join(f'<i style="position:absolute;top:0;bottom:0;left:{x}px;width:10px;background:#3B4A4C"></i>' for x in range(0,380,38))
c3=f'''<div style="position:absolute;left:0;right:0;top:0;bottom:300px;background:linear-gradient(180deg,#F4EFE7,#EAE2D5)"></div>
<div style="position:absolute;left:560px;right:0;top:470px;bottom:300px;background:#E0D5C3"></div>
<div style="position:absolute;left:640px;width:380px;top:500px;bottom:300px;border-top:12px solid #3B4A4C">{grade}</div>
<div style="position:absolute;left:0;right:0;bottom:150px;height:150px;background:repeating-linear-gradient(90deg,#D4C8B4 0 118px,#C9BCA5 118px 120px)"></div>'''
post('post-10-dois-botijoes','','','av-carrinho.png',420,600,175,430,560,
 'Precisa<br>de dois?<br><em>Vai junto.</em>','Faz o pedido de uma vez pelo WhatsApp.','Peça pelo WhatsApp',-8)

# 4 cozinha (escuro): azulejo, bancada
c4='''<div style="position:absolute;left:0;right:0;top:0;bottom:320px;background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,transparent 2px 90px),repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,transparent 2px 90px)"></div>
<div style="position:absolute;left:0;right:0;bottom:150px;height:170px;background:linear-gradient(180deg,#0E3B40,#082A2E)"></div>
<div style="position:absolute;left:0;right:0;bottom:318px;height:6px;background:rgba(91,196,203,.25)"></div>
<div class="luz" style="left:420px;top:200px;width:800px;height:900px;background:radial-gradient(closest-side,rgba(240,111,53,.13),transparent)"></div>'''
post('post-11-ate-o-fogao','escuro','','av-segurando.png',560,450,185,560,420,
 'Até a porta<br>da sua<br><em>cozinha.</em>','Paga na entrega, em dinheiro ou cartão.','Peça pelo WhatsApp',-6)
