import pgzrun
import random
import math

WIDTH = 1280
HEIGHT = 720
TITLE = "Rocket Dungeons"

# Estados globais
game_state = "menu"  
music_on = True
gems_collected = 0
enemies = []
spawn_timer = 0
spawn_interval = 3

# ======================================
# BACKGROUND
# ======================================
background = Actor("dungeon_floor")
background.pos = (WIDTH / 2, HEIGHT / 2)

# ======================================
# CLASSE BASE: PERSONAGEM
# ======================================
class Character:
    def __init__(self, pos, max_hp):
        self.pos = list(pos)
        self.max_hp = max_hp
        self.hp = max_hp
        self.frame = 0
        self.frame_time = 0
        self.state = "idle"
        self.actor = None

    def take_damage(self, amount):
        self.hp = max(self.hp - amount, 0)

# ======================================
# CLASSE HERÓI
# ======================================
class Hero(Character):
    def __init__(self, pos):
        super().__init__(pos, max_hp=100)
        self.speed = 2.5
        self.attacking = False
        self.attack_damage = 1
        self.image_sets = {
            "idle": [f"hero_idle_{i}" for i in range(4)],
            "walk": [f"hero_walk_{i}" for i in range(7)],
            "attack": [f"hero_attack_{i}" for i in range(5)],
        }
        self.actor = Actor(self.image_sets["idle"][0], pos=pos)

    def move(self, keys):
        if self.attacking or game_state != "game":
            return

        dx, dy = 0, 0
        if keys.left: dx -= self.speed
        if keys.right: dx += self.speed
        if keys.up: dy -= self.speed
        if keys.down: dy += self.speed

        self.state = "walk" if dx or dy else "idle"
        self.pos[0] += dx
        self.pos[1] += dy
        self.pos[0] = max(0, min(WIDTH, self.pos[0]))
        self.pos[1] = max(0, min(HEIGHT, self.pos[1]))
        self.actor.pos = self.pos

    def attack(self):
        if not self.attacking and game_state == "game":
            self.attacking = True
            self.state = "attack"
            self.frame = 0
            self.frame_time = 0
            sounds.attack.play()

    def animate(self, dt):
        if game_state != "game":
            return

        self.frame_time += dt
        delay = 0.12 if self.state == "walk" else 0.15
        if self.state == "attack":
            delay = 0.08

        if self.frame_time > delay:
            self.frame_time = 0
            self.frame += 1
            if self.state == "attack" and self.frame >= len(self.image_sets["attack"]):
                self.attacking = False
                self.state = "idle"
                self.frame = 0
            self.frame %= len(self.image_sets[self.state])
            self.actor.image = self.image_sets[self.state][self.frame]

    def attack_hit(self):
        if not self.attacking:
            return
        for enemy in enemies[:]:
            if self.actor.colliderect(enemy.actor):
                sounds.hit.play()
                enemy.take_damage(self.attack_damage)
                if enemy.hp <= 0:
                    enemies.remove(enemy)

    def draw_health_bar(self):
        bar_width, bar_height = 50, 6
        offset_y, offset_x = 25, -35
        x = self.actor.x - (bar_width / 2) + offset_x
        y = self.actor.y - offset_y
        screen.draw.filled_rect(Rect((x, y), (bar_width, bar_height)), (80, 0, 0))
        health_width = (self.hp / self.max_hp) * bar_width
        screen.draw.filled_rect(Rect((x, y), (health_width, bar_height)), (0, 200, 0))
        screen.draw.rect(Rect((x, y), (bar_width, bar_height)), (255, 255, 255))

    def draw(self):
        self.actor.draw()
        self.draw_health_bar()

# ======================================
# CLASSE INIMIGO BASE
# ======================================
class Enemy(Character):
    def __init__(self, pos, max_hp, speed, image_sets, damage):
        super().__init__(pos, max_hp)
        self.speed = speed
        self.damage = damage
        self.image_sets = image_sets
        self.state = "walk"
        self.actor = Actor(self.image_sets["walk"][0], pos=pos)
        self.attack_timer = 0

    def move_toward(self, target, dt):
        if self.state == "attack":
            return
        dx = target.pos[0] - self.pos[0]
        dy = target.pos[1] - self.pos[1]
        dist = math.hypot(dx, dy)

        if dist > 0:
            self.pos[0] += (dx / dist) * self.speed
            self.pos[1] += (dy / dist) * self.speed
        self.actor.pos = self.pos

        if dist < 40:
            self.state = "attack"
            self.frame = 0
            self.frame_time = 0
            self.attack_timer = 0

    def update_attack(self, target, dt):
        if self.state != "attack":
            return
        self.attack_timer += dt
        if self.attack_timer > 0.5:
            self.attack_timer = 0
            target.take_damage(self.damage)
            sounds.hit.play()
        if self.frame >= len(self.image_sets["attack"]) - 1:
            self.state = "walk"
            self.frame = 0

    def animate(self, dt):
        self.frame_time += dt
        delay = 0.15
        if self.frame_time > delay:
            self.frame_time = 0
            self.frame = (self.frame + 1) % len(self.image_sets[self.state])
            self.actor.image = self.image_sets[self.state][self.frame]

    def draw_health_bar(self):
        bar_width, bar_height = 40, 5
        offset_y = 35
        x = self.actor.x - (bar_width / 2)
        y = self.actor.y - offset_y
        screen.draw.filled_rect(Rect((x, y), (bar_width, bar_height)), (80, 0, 0))
        health_width = (self.hp / self.max_hp) * bar_width
        screen.draw.filled_rect(Rect((x, y), (health_width, bar_height)), (0, 200, 0))

    def draw(self):
        self.actor.draw()
        self.draw_health_bar()

# ======================================
# FABRICA DE INIMIGOS
# ======================================
def create_enemy(enemy_type):
    x = random.randint(50, WIDTH - 50)
    y = random.randint(50, HEIGHT - 50)
    if enemy_type == "slime":
        return Enemy((x, y), 100, 0.8, {
            "idle": [f"slime_idle_{i}" for i in range(8)],
            "walk": [f"slime_walk_{i}" for i in range(6)],
            "attack": [f"slime_attack_{i}" for i in range(4)],
        }, damage=0.5)
    elif enemy_type == "skeleton":
        return Enemy((x, y), 150, 1.2, {
            "idle": [f"skeleton_idle_{i}" for i in range(7)],
            "walk": [f"skeleton_walk_{i}" for i in range(7)],
            "attack": [f"skeleton_attack_{i}" for i in range(7)],
        }, damage=1)
    elif enemy_type == "orc":
        return Enemy((x, y), 200, 1.0, {
            "idle": [f"orc_idle_{i}" for i in range(5)],
            "walk": [f"orc_walk_{i}" for i in range(6)],
            "attack": [f"orc_attack_{i}" for i in range(4)],
        }, damage=2)
    elif enemy_type == "plant":
        return Enemy((x, y), 250, 0.9, {
            "idle": [f"plant_idle_{i}" for i in range(5)],
            "walk": [f"plant_walk_{i}" for i in range(9)],
            "attack": [f"plant_attack_{i}" for i in range(6)],
        }, damage=1.5)

# ======================================
# GEMAS
# ======================================
class Gem:
    def __init__(self):
        self.pos = (random.randint(50, WIDTH - 50), random.randint(50, HEIGHT - 50))
        self.actor = Actor("gem", pos=self.pos)
    def draw(self):
        self.actor.draw()

# ======================================
# INICIALIZAÇÃO
# ======================================
hero = Hero((WIDTH / 2, HEIGHT / 2))
current_gem = Gem()

def start_music():
    if music_on:
        music.play("background")
        music.set_volume(0.5)

def start_game():
    global game_state, hero, enemies, gems_collected, current_gem
    game_state = "game"
    gems_collected = 0
    enemies.clear()
    hero = Hero((WIDTH/2, HEIGHT/2))
    current_gem = Gem()
    start_music()

def reset_game():
    music.stop()
    start_game()

# ======================================
# GAME LOOP
# ======================================
def spawn_enemies(dt):
    global spawn_timer
    spawn_timer += dt
    if spawn_timer < spawn_interval:
        return
    spawn_timer = 0
    if gems_collected == 0:
        enemies.append(create_enemy("slime"))
    elif gems_collected == 1:
        enemies.append(create_enemy(random.choice(["slime", "skeleton"])))
    elif gems_collected == 2:
        enemies.append(create_enemy(random.choice(["slime", "skeleton", "orc", "plant"])))

def check_collisions():
    global current_gem, gems_collected, game_state
    if hero.actor.colliderect(current_gem.actor):
        sounds.collect.play()
        gems_collected += 1
        if gems_collected >= 3:
            music.stop()
            game_state = "you_win"
            return
        current_gem = Gem()
        enemies.clear()
    if hero.hp <= 0:
        music.stop()
        game_state = "game_over"

def update(dt):
    if game_state != "game":
        return
    hero.move(keyboard)
    hero.animate(dt)
    for enemy in enemies:
        enemy.move_toward(hero, dt)
        enemy.update_attack(hero, dt)
        enemy.animate(dt)
    if hero.attacking:
        hero.attack_hit()
    spawn_enemies(dt)
    check_collisions()

# ======================================
# DESENHO
# ======================================
def draw():
    screen.clear()
    background.draw()  # <- aqui o fundo é desenhado antes de tudo

    if game_state == "menu":
        draw_menu()
        return
    elif game_state == "game_over":
        screen.draw.text("GAME OVER", center=(WIDTH/2, HEIGHT/2), fontsize=60, color="red")
        screen.draw.text("Pressione ENTER para voltar ao menu", center=(WIDTH/2, HEIGHT/2+50), fontsize=30, color="white")
        return
    elif game_state == "you_win":
        screen.draw.text("VOCÊ GANHOU!", center=(WIDTH/2, HEIGHT/2), fontsize=60, color="yellow")
        screen.draw.text("Pressione ENTER para voltar ao menu", center=(WIDTH/2, HEIGHT/2+50), fontsize=30, color="white")
        return

    hero.draw()
    current_gem.draw()
    for enemy in enemies:
        enemy.draw()

    screen.draw.text(f"Gemas: {gems_collected}/3", (10, 10), fontsize=32, color="white")
    screen.draw.text(f"Vida: {int(hero.hp)}", (10, 45), fontsize=24, color="lightgreen")

def draw_menu():
    screen.draw.text("ROCKET DUNGEONS", center=(WIDTH/2, 100), fontsize=50, color="orange")
    screen.draw.text("[ENTER] Começar", center=(WIDTH/2, 220), fontsize=36, color="white")
    screen.draw.text("[M] Música ON/OFF", center=(WIDTH/2, 280), fontsize=30, color="lightblue")
    screen.draw.text("[ESC] Sair", center=(WIDTH/2, 340), fontsize=30, color="red")

# ======================================
# ENTRADAS
# ======================================
def on_mouse_down(button):
    if button == mouse.LEFT and game_state == "game":
        hero.attack()

def on_key_down(key):
    global game_state, music_on
    if game_state == "menu":
        if key == keys.RETURN:
            start_game()
        elif key == keys.M:
            music_on = not music_on
            if music_on:
                start_music()
            else:
                music.stop()
        elif key == keys.ESCAPE:
            exit()
    elif game_state in ["game_over", "you_win"]:
        if key == keys.RETURN:
            reset_game()

pgzrun.go()
