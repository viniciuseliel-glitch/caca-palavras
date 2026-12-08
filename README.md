> **Este jogo mudou:** agora faz parte do [Jogos ao Vivo](https://github.com/viniciuseliel-glitch/jogos) (site e servidor únicos). O site antigo só redireciona para https://viniciuseliel-glitch.github.io/jogos/caca-palavras/

# Caça-Palavras ao Vivo

Caça-palavras multiplayer em tempo real, feito para celular. Todo mundo joga na **mesma grade**:
quem marcar a palavra primeiro leva os pontos.

- **Página** (`docs/`): GitHub Pages, instalável como app (PWA).
- **Servidor** (`server/`): Node no mini PC, recebe os jogadores via PeerJS (WebRTC) — não precisa abrir porta.

## Regras
- Cada rodada tem um tema (Animais, Frutas, Profissões…) e 10 palavras numa grade 12×12.
- Arraste o dedo sobre a palavra, ou toque na primeira e na última letra.
- Pontos: 10 por letra, +15 se for diagonal ou de trás pra frente, +15 por combo (outra palavra em até 10 s),
  +25 por fechar a grade, −15 se a palavra já tinha recebido dica.
- Rodada 1 só → e ↓; rodada 2 inclui diagonais; da 3 em diante vale tudo.
- A cada 40 s (depois a cada 25 s) uma dica pisca a 1ª letra de uma palavra.
- 5 rodadas por partida: pódio e pontos zerados.
- Quem fica 3 min sem mexer na grade é desconectado; ao voltar para a página reconecta sozinho.

## Rodar o servidor
```
cd server
npm install
npm start            # PEER_ID padrão: caca-palavras-srv-m4r8tz
npm test             # gera 840 grades e confere posições
```
Teste local: `DEBUG=1 PEER_ID=algum-id-teste RODADAS=2 RODADA_S=70 node server.js` e abra a página com `?srv=algum-id-teste`
(`&perfil=2` simula outro jogador no mesmo navegador).

## Publicar mudanças na página
O Pages guarda cache por 10 min: ao mudar CSS/JS, aumente o `?v=N` no `docs/index.html`.
Ícones: `python tools/icones.py`.
