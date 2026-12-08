# PHS Gás · Brand de feed do Instagram (v1.3, 07/12/2026)

Padrão oficial e fixo dos cartazes do Instagram da PHS Gás, revenda de gás de cozinha em Duque de Caxias (RJ), cliente da Dynamis.
Qualquer IA ou pessoa que for criar post da PHS deve seguir este arquivo. Não criar outro estilo.

- **Base de código:** `brand.css`, nesta pasta. Todo post é um `.html` que usa esse arquivo e muda só o conteúdo. Para gerar o PNG, use o Chrome sem janela em 1080×1350.
- **Exemplos prontos:** `post-01` a `post-07` (`.html` e `.png`). Grade completa: `feed-preview.png`.
- **Página online:** https://claude.ai/artifact/XKnqWxQjwqc2tjnk8ikdVg
- **Estratégia:** `Desktop\Claude\Projetos\PHS Gas\PHS-Gas-Estrategia-Instagram-v2.pdf`. O PDF diz "30–40 min", o que está errado (veja Regras de texto).

## Cores
| Nome | Hex | Uso |
|---|---|---|
| Creme | #F4EFE7 | fundo claro |
| Petróleo | #06343A | fundo escuro, texto e barra do rodapé |
| Teal | #01858D | cor da logo |
| Água | #5BC4CB | detalhes |
| Laranja | #F06F35 | segunda linha do título, botão do WhatsApp, borda do círculo de foto |

Fundo escuro: degradê suave de #0A4A51 para #06343A e depois #042629. No feed, alternar posts de fundo creme e de fundo escuro.

## Tipografia
- **Títulos:** Bricolage Grotesque 800, 104 px, entrelinha 0,95, letter-spacing −0,04em. Sempre 2 linhas, com a segunda linha (ou a palavra-chave) em laranja.
- **Texto:** DM Sans 500/700, de 36 a 42 px.
- **Número grande:** Bricolage 800, 250 px, com a unidade em laranja ao lado ("min", "depósitos").

## Estrutura de cada post (1080×1350)
1. Logo no topo à esquerda, a 60 px das bordas. No fundo escuro, a logo vai dentro de um cartão creme arredondado.
2. Título grande a partir de mais ou menos 250 px do topo.
3. Miolo a partir de mais ou menos 600 px, com um destes três tipos de conteúdo:
   - lista "1. 2. 3."
   - número grande com uma frase de apoio
   - frase de apoio com uma imagem (ver Imagens)
4. Barra petróleo fixa embaixo, com 150 px de altura. Leva uma chamada só, à esquerda, e o botão laranja com o ícone do WhatsApp e (21) 97539-0806, à direita.

## Imagens
Só fotos enviadas pelo Pedro. **Nunca gerar imagem por IA nem usar banco de imagem.**
1. **Foto no círculo:** círculo de 720 px saindo pela direita, com borda laranja de 14 px e contorno teal fino. O texto fica à esquerda e não encosta no círculo. Serve para equipe, entregador, depósito e cliente.
2. **Produto em close:** botijão recortado, sem fundo, na largura toda do post. Ele sobe de baixo e fica cortado pela barra do rodapé, sempre sobre o fundo escuro.

Arquivos em `img/`: `logo-phs.png` (logo sem fundo), `avatar-entregador.jpg` (entregador 3D aprovado) e `botijao-topo.png` (botijão recortado).

## Regras de texto
- O título nomeia uma situação real ou um fato. Exemplos: "Cheiro de gás?", "O gás acabou no meio do almoço?", "Aqui você nem dá o endereço."
- O texto de apoio é uma frase prática, com até 15 palavras.
- Uma chamada por post. Alternar entre: "Peça pelo WhatsApp", "Salve este post" e "Comenta o seu bairro".
- **Prazo de entrega:** "25 a 30 minutos, podendo chegar antes", sempre como média. O prazo só aparece no post de prova, não em todos os posts.
- **Palavras proibidas:** distribuidora, delivery, GLP, P13, rapidinho, na hora, aproveite, corra, descubra, incrível, soluções.
- Nada de frase poética, abstrata ou de slogan, que é a "cara de IA". Exemplo do que não fazer: "O botijão chega com nome e rua".

## Não usar (o Pedro rejeitou)
- Numeração de série ou de pilar ("01 Somos daqui", "04 Como pedir").
- Etiquetas em caixa alta espaçada, selo no canto, anéis decorativos, filetes entre itens e numeração "01/02/03".
- Degradê ou brilho laranja atrás de números.
- O visual antigo do DS v0.1: foto de fundo com véu teal, cartões brancos, pílula de contato, faixas diagonais e Poppins.

## Pendências com a PHS
- "Distribuidora" na logo e o slogan antigo "Ligou, pediu chegou!".
- Se a PHS pode usar a marca e as fotos da Supergasbras (posts 01, 06 e 07).
- Confirmar o WhatsApp, o pagamento na entrega e onde ficam os 17 depósitos.
- Validar as dicas de segurança e de economia em fonte oficial.

## Padrão aprovado em 07/12/2026 (vale para todos os próximos posts)
- **Fundo claro:** sempre com o símbolo da PHS em marca d'água grande e bem apagado (`img/logo-phs-simbolo.png`, opacidade ~7%, centralizado). O fundo verde não leva marca d'água.
- **Logo do topo:** sempre o PNG original (`img/logo-phs.png`), centralizado, com cerca de 180 px de altura. No fundo verde fica sem nenhum quadrado branco ou creme atrás.
- **Selo "PHS Distribuidora de Gás":** vai em todo post (`img/selo-phs-distribuidora.png`), logo abaixo do texto de apoio, à esquerda, com cerca de 400 px de largura.
- **Avatares 3D:** grandes e só o personagem, com sombra no chão. Não inventar cenário. A única exceção aprovada é o caminhão na rua. Modelos: posts 08 a 11.
