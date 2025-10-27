# 🧱 Rocket Dungeons

**Rocket Dungeons** é um jogo *roguelike* 2D desenvolvido em **Python** utilizando o **PgZero**, inspirado em clássicos como *Vampire Survivors*.  
O jogador explora uma masmorra medieval, enfrentando ondas de inimigos enquanto coleta **três gemas mágicas** para vencer o jogo.

---

## 🎮 Gameplay

O objetivo do jogo é **coletar 3 gemas** espalhadas pela masmorra.  
A cada gema coletada, **novos inimigos** aparecem e se tornam mais fortes:

| Gemas coletadas | Inimigos gerados                   | Dificuldade |
| ---------------- | ---------------------------------- | ------------ |
| 0 gemas          | Slimes                             | Baixa        |
| 1 gema           | Slimes + Skeletons                 | Média        |
| 2 gemas          | Slimes + Skeletons + Orcs + Plants | Alta         |

O herói pode andar, atacar e eliminar inimigos usando ataques corpo a corpo.  
Ao coletar todas as gemas, o jogador vence.  
Se a barra de vida chegar a zero, o jogo termina com *Game Over*.

---

## ⚙️ Funcionalidades principais

✅ **Animações completas** para herói e inimigos (`idle`, `walk`, `attack`)  
✅ **Sistema de combate** com detecção de colisão e dano progressivo  
✅ **Barras de vida** visuais para herói e inimigos  
✅ **Progressão dinâmica** de dificuldade  
✅ **Música e efeitos sonoros** (`attack.wav`, `hit.wav`, `collect.wav`)  
✅ **Menu inicial interativo** com:
   - Iniciar jogo  
   - Ativar/desativar música  
   - Sair  
✅ **Background fixo** com cenário de masmorra medieval (`dungeon_floor.png`)  
✅ **Código limpo e comentado seguindo PEP8**

---

## 🧩 Estrutura do projeto

```
rocket_dungeons/
├── main.py
├── images/
│   ├── hero_idle_0.png ...
│   ├── hero_walk_0.png ...
│   ├── hero_attack_0.png ...
│   ├── slime_idle_0.png ...
│   ├── skeleton_idle_0.png ...
│   ├── orc_idle_0.png ...
│   ├── plant_idle_0.png ...
│   ├── gem.png
│   ├── dungeon_floor.png
├── sounds/
│   ├── attack.wav
│   ├── hit.wav
│   ├── collect.wav
└── music/
    └── background.mp3
```

---

## 🧠 Tecnologias utilizadas

- 🐍 **Python 3.10+**
- 🎮 **PgZero** (engine leve baseada no Pygame)
- 🔢 **Math** e **Random**
- 🎧 **Arquivos WAV/MP3** para sons e trilha sonora
- 🎨 Sprites e background em estilo *pixel art medieval*

---

## 🕹️ Controles

| Ação                 | Tecla / Botão             |
| --------------------- | ------------------------- |
| Mover para cima       | ↑ ou W                    |
| Mover para baixo      | ↓ ou S                    |
| Mover para esquerda   | ← ou A                    |
| Mover para direita    | → ou D                    |
| Atacar                | Clique esquerdo do mouse  |
| Alternar música       | M                         |
| Confirmar / Reiniciar | ENTER                     |
| Sair                  | ESC                       |

---

## 📜 Regras de desenvolvimento

Este projeto foi desenvolvido conforme o enunciado acadêmico:

> O jogo deve ser um *roguelike* com visão de cima, utilizando apenas as bibliotecas:
> **PgZero**, **math**, **random** e **Rect** do Pygame.
> Nenhuma outra biblioteca externa deve ser usada.  
> O movimento deve ser suave e animado, com sprites cíclicos e código autoral.

---

## 💡 Como executar

1. Instale o **PgZero**:
   ```bash
   pip install pgzero
   ```

2. Navegue até a pasta do jogo:
   ```bash
   cd rocket_dungeons
   ```

3. Execute:
   ```bash
   pgzrun main.py
   ```

---

## 🔊 Créditos de mídia

- **Sprites:** Criados com base em *assets* livres de uso (OpenGameArt e gerados via IA)  
- **Sons:** Gerados proceduralmente  
- **Música de fundo:** Livre de direitos autorais  
- **Arte do chão:** Gerada por IA (ChatGPT + DALL·E), 1280x720p, estilo *pixel art dungeon*

---

## 🧩 Licença

Este projeto é de uso **educacional e demonstrativo**.  
Pode ser utilizado livremente para fins acadêmicos, de ensino ou portfólio pessoal, com os devidos créditos ao autor original.

---

## 👤 Autor

**Pedro Lucas Praxedes Bonifácio Fernandes**  
Estudante de Ciência da Computação – UEL  
Desenvolvedor de jogos e professor de programação

---

✨ *“Aventure-se pela masmorra, colete as gemas e conquiste a vitória!”*
