import pygame, random, sys, math

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.mouse.set_visible(False)

# FONT

FONT_PATH = "PressStart2P-Regular.ttf"

try:
    FONT_L = pygame.font.Font(FONT_PATH, 26)
    FONT_M = pygame.font.Font(FONT_PATH, 18)
    FONT_S = pygame.font.Font(FONT_PATH, 14)
except:
    FONT_L = pygame.font.SysFont("consolas", 40, True)
    FONT_M = pygame.font.SysFont("consolas", 24, True)
    FONT_S = pygame.font.SysFont("consolas", 18)

WHITE=(240,240,240)
BLUE=(90,130,220)

# SETTINGS

settings = {
    "question_count": 5,
    "time_limit": 10,
    "difficulty": "Easy"
}

#QUESTIONS

questions = [
# EASY (30)
("Red planet?",["Mars","Earth","Venus","Saturn"],0,"Easy"),
("H2O?",["Water","Salt","Oxygen","Hydrogen"],0,"Easy"),
("Gravity is?",["Force","Light","Energy","Sound"],0,"Easy"),
("Sun is a?",["Star","Planet","Galaxy","Asteroid"],0,"Easy"),
("Humans breathe?",["Oxygen","Carbon","Hydrogen","Nitrogen"],0,"Easy"),
("Earth satellite?",["Moon","Mars","Venus","Jupiter"],0,"Easy"),
("Boiling water temp C?",["100","0","50","212"],0,"Easy"),
("Solid to liquid?",["Melting","Freezing","Condensing","Evaporating"],0,"Easy"),
("Plant food process?",["Photosynthesis","Respiration","Digestion","Evaporation"],0,"Easy"),
("Center of atom?",["Nucleus","Electron","Proton","Shell"],0,"Easy"),
("Fastest land animal?",["Cheetah","Lion","Tiger","Wolf"],0,"Easy"),
("Largest organ?",["Skin","Heart","Brain","Liver"],0,"Easy"),
("Gas plants release?",["Oxygen","CO2","Nitrogen","Helium"],0,"Easy"),
("Water freezes at?",["0","32","-10","10"],0,"Easy"),
("Planet we live on?",["Earth","Mars","Venus","Mercury"],0,"Easy"),
("Hot star color?",["Blue","Red","Yellow","Green"],0,"Easy"),
("Energy from sun?",["Solar","Wind","Thermal","Nuclear"],0,"Easy"),
("Animal with gills?",["Fish","Dog","Cat","Bird"],0,"Easy"),
("Shape of Earth?",["Sphere","Flat","Cube","Triangle"],0,"Easy"),
("Force pulling down?",["Gravity","Magnetism","Friction","Energy"],0,"Easy"),
("Light speed unit?",["m/s","km","kg","Hz"],0,"Easy"),
("Sound travels in?",["Waves","Particles","Light","Heat"],0,"Easy"),
("Basic unit of life?",["Cell","Atom","Molecule","Organ"],0,"Easy"),
("Gas we exhale?",["CO2","O2","N2","H2"],0,"Easy"),
("Closest star?",["Sun","Sirius","Alpha","Polaris"],0,"Easy"),
("Ice is?",["Solid","Liquid","Gas","Plasma"],0,"Easy"),
("Rain is?",["Liquid","Gas","Solid","Energy"],0,"Easy"),
("Electric flow?",["Current","Voltage","Power","Energy"],0,"Easy"),
("Birds have?",["Feathers","Fur","Scales","Skin"],0,"Easy"),
("Plants need?",["Sunlight","Plastic","Metal","Glass"],0,"Easy"),

# MEDIUM (30)
("Speed of light?",["3x10^8","1x10^6","5x10^7","9x10^9"],0,"Medium"),
("Carbon atomic number?",["6","8","12","4"],0,"Medium"),
("Water formula?",["H2O","CO2","O2","NaCl"],0,"Medium"),
("DNA shape?",["Double helix","Circle","Square","Line"],0,"Medium"),
("Largest planet?",["Jupiter","Earth","Mars","Saturn"],0,"Medium"),
("Human heart chambers?",["4","2","3","5"],0,"Medium"),
("Voltage unit?",["Volt","Amp","Ohm","Watt"],0,"Medium"),
("Cell powerhouse?",["Mitochondria","Nucleus","Ribosome","Chloroplast"],0,"Medium"),
("pH of neutral?",["7","0","14","5"],0,"Medium"),
("Electron charge?",["Negative","Positive","Neutral","None"],0,"Medium"),
("Earth layer outer?",["Crust","Core","Mantle","Shell"],0,"Medium"),
("Energy unit?",["Joule","Newton","Watt","Volt"],0,"Medium"),
("Sound speed medium?",["Air","Vacuum","Space","None"],0,"Medium"),
("Gas law PV=?",["nRT","mc2","F=ma","E=hf"],0,"Medium"),
("Magnetic poles?",["2","1","3","4"],0,"Medium"),
("Largest ocean?",["Pacific","Atlantic","Indian","Arctic"],0,"Medium"),
("Brain part thinking?",["Cerebrum","Cerebellum","Medulla","Stem"],0,"Medium"),
("Wave unit?",["Hz","kg","m","s"],0,"Medium"),
("Force unit?",["Newton","Joule","Watt","Volt"],0,"Medium"),
("Blood carries?",["Oxygen","Water","Sugar","Salt"],0,"Medium"),
("Light type?",["EM wave","Sound","Matter","Force"],0,"Medium"),
("Atom neutral?",["Equal charges","More protons","More electrons","None"],0,"Medium"),
("Heat transfer no medium?",["Radiation","Conduction","Convection","Friction"],0,"Medium"),
("Earth rotates?",["24h","12h","48h","6h"],0,"Medium"),
("Energy stored?",["Potential","Kinetic","Thermal","Sound"],0,"Medium"),
("Lens bends?",["Light","Sound","Heat","Force"],0,"Medium"),
("Planet ringed?",["Saturn","Mars","Venus","Mercury"],0,"Medium"),
("Photosynthesis needs?",["CO2","O2","N2","H2"],0,"Medium"),
("Nerve signal?",["Electrical","Chemical","Thermal","Light"],0,"Medium"),
("Density = ?",["m/v","v/m","m*v","v+m"],0,"Medium"),

# HARD (30)
("E=mc^2 relates to?",["Energy-Mass","Force","Light","Time"],0,"Hard"),
("Heisenberg principle?",["Uncertainty","Gravity","Motion","Energy"],0,"Hard"),
("Planck constant relates?",["Energy-Frequency","Mass","Force","Speed"],0,"Hard"),
("Relativity by?",["Einstein","Newton","Tesla","Bohr"],0,"Hard"),
("Quantum unit?",["Quanta","Atom","Cell","Wave"],0,"Hard"),
("Black hole escape?",["Impossible","Easy","Slow","Light"],0,"Hard"),
("Entropy means?",["Disorder","Order","Energy","Mass"],0,"Hard"),
("Schrodinger cat?",["Superposition","Gravity","Motion","Force"],0,"Hard"),
("Electron orbital?",["Probability","Path","Line","Circle"],0,"Hard"),
("Fusion occurs in?",["Stars","Earth","Ocean","Air"],0,"Hard"),
("Strongest force?",["Strong nuclear","Gravity","EM","Weak"],0,"Hard"),
("Wave-particle?",["Duality","Only wave","Only particle","None"],0,"Hard"),
("Dark matter?",["Unknown mass","Light","Energy","Gas"],0,"Hard"),
("Higgs boson?",["Mass giver","Energy","Light","Force"],0,"Hard"),
("Time dilation?",["Relativity","Gravity","Light","Speed"],0,"Hard"),
("Antimatter?",["Opposite charge","Same","Neutral","None"],0,"Hard"),
("Quantum tunneling?",["Barrier pass","Bounce","Stop","Reflect"],0,"Hard"),
("Neutron star?",["Dense star","Gas","Planet","Dust"],0,"Hard"),
("Event horizon?",["Black hole edge","Planet ring","Star core","Galaxy"],0,"Hard"),
("Multiverse?",["Many universes","One","None","Theory false"],0,"Hard"),
("String theory?",["Vibration","Particle","Wave","Mass"],0,"Hard"),
("Dark energy?",["Expansion","Gravity","Light","Mass"],0,"Hard"),
("Graviton?",["Gravity particle","Light","Mass","Energy"],0,"Hard"),
("Cosmic background?",["Radiation","Light","Sound","Gas"],0,"Hard"),
("Wave collapse?",["Measurement","Speed","Mass","Force"],0,"Hard"),
("Quantum spin?",["Intrinsic","Rotation","Speed","Mass"],0,"Hard"),
("Superconductors?",["Zero resistance","High heat","Massive","Slow"],0,"Hard"),
("Fission?",["Split atom","Join atom","Heat","Light"],0,"Hard"),
("Boson type?",["Force carrier","Matter","Energy","Wave"],0,"Hard"),
("Fermion?",["Matter particle","Force","Energy","Light"],0,"Hard"),
]

#Note: I used AI for the questions. Ran out of time to create new ones

# QUESTION SYSTEM

def get_questions():
    pool = [q for q in questions if q[3] == settings["difficulty"]]

    if len(pool) < settings["question_count"]:
        pool = questions[:]

    selected = random.sample(pool, settings["question_count"])

    final_questions = []
    for q, answers, correct, diff in selected:
        combined = list(zip(answers, range(len(answers))))
        random.shuffle(combined)

        new_answers = [a for a, _ in combined]
        new_correct = [i for i, (_, idx) in enumerate(combined) if idx == correct][0]

        final_questions.append((q, new_answers, new_correct, diff))

    return final_questions

# UTENSILS AND IMPORTANT STUFF

def draw_text(text,font,color,x,y,alpha=255):
    img = font.render(text, True, color)
    img.set_alpha(alpha)
    screen.blit(img, img.get_rect(center=(x,y)))

def bg():
    screen.fill((10,10,20))
    for x in range(0, WIDTH, 40):
        pygame.draw.line(screen,(25,25,40),(x,0),(x,HEIGHT))
    for y in range(0, HEIGHT, 40):
        pygame.draw.line(screen,(25,25,40),(0,y),(WIDTH,y))

def scanlines():
    s = pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
    for y in range(0,HEIGHT,4):
        pygame.draw.line(s,(0,0,0,35),(0,y),(WIDTH,y))
    screen.blit(s,(0,0))

def vignette():
    s = pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
    for i in range(200):
        pygame.draw.rect(s,(0,0,0,2),(i,i,WIDTH-i*2,HEIGHT-i*2),1)
    screen.blit(s,(0,0))

# EFFECTS

class Ripple:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.radius=0
        self.life=30

    def update(self):
        self.radius += 12
        self.life -= 1

    def draw(self):
        if self.life > 0:
            alpha = int(255 * (self.life / 30))
            s = pygame.Surface((200,200), pygame.SRCALPHA)
            pygame.draw.circle(s,(255,255,255,alpha),(100,100),int(self.radius),2)
            screen.blit(s,(self.x-100,self.y-100))

class Particle:
    def __init__(self, x, y, color):
        angle = random.uniform(0, math.pi*2)
        speed = random.uniform(2,8)
        self.x, self.y = x, y
        self.vx = math.cos(angle)*speed
        self.vy = math.sin(angle)*speed
        self.life = random.randint(30,60)
        self.size = random.randint(3,6)
        self.color = color

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.vx *= 0.98
        self.life -= 1
        self.size *= 0.96

    def draw(self):
        if self.life > 0:
            s = pygame.Surface((20,20), pygame.SRCALPHA)
            alpha = int(255*(self.life/60))
            pygame.draw.circle(s, (*self.color,alpha), (10,10), int(self.size))
            screen.blit(s,(self.x-10,self.y-10))

class GlitchTransition:
    def __init__(self):
        self.timer = 0
        self.duration = 30
        self.active = False

    def start(self):
        self.timer = self.duration
        self.active = True

    def update(self):
        if self.active:
            self.timer -= 1
            if self.timer <= 0:
                self.active = False

    def draw(self):
        if not self.active:
            return

        intensity = self.timer / self.duration
        base = screen.copy()

        for _ in range(int(10 * intensity) + 1):
            h = random.randint(5, 25)
            y = random.randint(0, HEIGHT - h)

            slice_rect = pygame.Rect(0, y, WIDTH, h)
            slice_surf = base.subsurface(slice_rect).copy()

            shift = random.randint(-50, 50)
            screen.blit(slice_surf, (shift, y))

# CURSOR

class Cursor:
    def __init__(self):
        self.x,self.y = pygame.mouse.get_pos()
        self.angle = 0
        self.trail=[]

    def update(self):
        mx,my = pygame.mouse.get_pos()
        dx,dy = mx-self.x,my-self.y
        self.angle = math.degrees(math.atan2(dy,dx))
        self.x += dx*0.25
        self.y += dy*0.25

        self.trail.append((self.x,self.y))
        if len(self.trail)>15:
            self.trail.pop(0)

    def draw(self):
        for i,(tx,ty) in enumerate(self.trail):
            alpha = int(255*(i/len(self.trail)))
            s = pygame.Surface((6,6),pygame.SRCALPHA)
            pygame.draw.circle(s,(255,255,255,alpha),(3,3),3)
            screen.blit(s,(tx-3,ty-3))

        size = 9
        pts = [(0,-size),(4,size),(-4,size)]
        rot=[]
        for px,py in pts:
            rx = px*math.cos(math.radians(self.angle)) - py*math.sin(math.radians(self.angle))
            ry = px*math.sin(math.radians(self.angle)) + py*math.cos(math.radians(self.angle))
            rot.append((self.x+rx,self.y+ry))
        pygame.draw.polygon(screen,WHITE,rot)

cursor = Cursor()

# BUTTON

class Button:
    def __init__(self,text,x,y,w,h):
        self.text=text
        self.rect=pygame.Rect(x,y,w,h)
        self.hover=0

    def update(self):
        dx=self.rect.centerx-cursor.x
        dy=self.rect.centery-cursor.y
        dist=math.hypot(dx,dy)

        if dist<120:
            cursor.x+=dx*0.04
            cursor.y+=dy*0.04

        if self.rect.collidepoint(cursor.x,cursor.y):
            self.hover=min(self.hover+0.1,1)
        else:
            self.hover=max(self.hover-0.1,0)

    def draw(self):
        scale=1+self.hover*0.05
        w=int(self.rect.w*scale)
        h=int(self.rect.h*scale)

        rect=pygame.Rect(0,0,w,h)
        rect.center=self.rect.center

        glow=int(80*self.hover)
        pygame.draw.rect(screen,(40+glow,40+glow,60+glow),rect)
        pygame.draw.rect(screen,WHITE,rect,2)

        draw_text(self.text,FONT_M,WHITE,rect.centerx,rect.centery)

# THE SCENE

class Scene:
    def __init__(self):
        self.next=None

class Menu(Scene):
    def __init__(self):
        super().__init__()
        self.buttons=[
            Button("START",460,260,360,70),
            Button("SETTINGS",460,360,360,70),
            Button("QUIT",460,460,360,70)
        ]

    def events(self,clicked):
        if clicked:
            mx,my = pygame.mouse.get_pos()
            for i,b in enumerate(self.buttons):
                if b.rect.collidepoint(mx,my):
                    if i==0: self.next=Quiz()
                    if i==1: self.next=Settings()
                    if i==2: pygame.quit();sys.exit()

    def draw(self):
        bg()
        draw_text("SCIENCE QUIZ",FONT_L,BLUE,WIDTH//2,140)
        for b in self.buttons:
            b.update()
            b.draw()

class Settings(Scene):
    def __init__(self):
        super().__init__()
        self.buttons = [Button("",360,220+i*90,560,70) for i in range(4)]

    def events(self,clicked):
        if clicked:
            mx,my = pygame.mouse.get_pos()
            for i,b in enumerate(self.buttons):
                if b.rect.collidepoint(mx,my):
                    if i==0:
                        settings["question_count"]=(settings["question_count"]%10)+1
                    elif i==1:
                        settings["time_limit"]=(settings["time_limit"]%30)+5
                    elif i==2:
                        order=["Easy","Medium","Hard"]
                        settings["difficulty"]=order[(order.index(settings["difficulty"])+1)%3]
                    elif i==3:
                        self.next=Menu()

    def draw(self):
        bg()
        draw_text("SETTINGS",FONT_L,BLUE,WIDTH//2,120)
        texts=[
            f"Questions: {settings['question_count']}",
            f"Time: {settings['time_limit']}",
            f"Difficulty: {settings['difficulty']}",
            "BACK"
        ]
        for b,t in zip(self.buttons,texts):
            b.text=t
            b.update()
            b.draw()

# THE QUIZ

class Quiz(Scene):
    def __init__(self):
        super().__init__()
        self.qs=get_questions()
        self.i=0
        self.load()

        self.answered=False
        self.delay=0
        self.score = 0
        self.particles=[]
        self.glitch=GlitchTransition()

        self.transitioning = False  # ✅ FIX

    def load(self):
        self.q,self.a,self.c,_ = self.qs[self.i]
        self.timer=settings["time_limit"]*60
        self.max_time=self.timer
        self.transitioning = False

        self.answer_buttons=[
            Button(a,300,320+i*80,680,60)
            for i,a in enumerate(self.a)
        ]

    def draw_timer(self):
        ratio = self.timer / self.max_time if self.max_time > 0 else 0

        seconds = self.timer // 60
        millis = int((self.timer % 60) * (1000 / 60))
        text = f"{seconds:02}.{int(millis/10):02}"

        size = int(120 + (1 - ratio) * 300)
        font = pygame.font.SysFont("consolas", size, True)

        r = 255
        g = int(255 * ratio)
        b = int(255 * ratio)

        surf = font.render(text, True, (r, g, b))
        surf.set_alpha(int(80 + (1 - ratio) * 175))
        screen.blit(surf, surf.get_rect(center=(WIDTH//2, HEIGHT//2)))

    def spawn_particles(self,color):
        for _ in range(60):
            self.particles.append(Particle(WIDTH//2, HEIGHT//2, color))

    def events(self,clicked):
        if clicked and not self.answered:
            mx,my = pygame.mouse.get_pos()
            for i,b in enumerate(self.answer_buttons):
                if b.rect.collidepoint(mx,my):
                    self.answered=True
                    self.delay=60

                    if i == self.c:
                        self.score += 1  # +1 correct answer
                        self.spawn_particles((120, 255, 120))
                    else:
                        self.spawn_particles((255, 80, 80))

    def draw(self):
        bg()

        if not self.answered:
            self.timer=max(0,self.timer-1)
            if self.timer==0:
                self.answered=True
                self.delay=60
                self.combo=0
                self.spawn_particles((255,80,80))

        draw_text(self.q,FONT_M,WHITE,WIDTH//2,120)
        draw_text(f"Score: {self.score}",FONT_S,WHITE,100,40)

        self.draw_timer()

        for b in self.answer_buttons:
            b.update()
            b.draw()

        #DO NOT TOUCH THIS NO MATTER WHAT OR IT WILL BREAK!!!!
        if self.answered:
            self.delay -= 1

            if self.delay <= 0 and not self.transitioning:
                self.glitch.start()
                self.transitioning = True

            if self.transitioning and not self.glitch.active:
                self.i += 1

                if self.i >= len(self.qs):
                    self.next = Result(self.score,len(self.qs))
                else:
                    self.load()
                    self.answered = False

        for p in self.particles:
            p.update()
        self.particles=[p for p in self.particles if p.life>0]
        for p in self.particles:
            p.draw()

        self.glitch.update()
        self.glitch.draw()

class Result(Scene):
    def __init__(self, score, total):
        super().__init__()
        self.score = score
        self.total = total
        self.btn = Button("BACK TO MENU", 440, 420, 400, 70)

    def events(self, clicked):
        if clicked:
            mx,my = pygame.mouse.get_pos()
            if self.btn.rect.collidepoint(mx,my):
                self.next = Menu()

    def draw(self):
        bg()
        draw_text("RESULT", FONT_L, BLUE, WIDTH//2, 180)
        draw_text(f"{self.score} / {self.total}", FONT_L, WHITE, WIDTH//2, 300)
        self.btn.update()
        self.btn.draw()

# MAIN

scene = Menu()
ripples=[]

while True:
    clicked = False

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            clicked = True
            ripples.append(Ripple(*pygame.mouse.get_pos()))

    scene.events(clicked)
    scene.draw()

    for r in ripples:
        r.update()
    ripples=[r for r in ripples if r.life>0]
    for r in ripples:
        r.draw()

    cursor.update()
    cursor.draw()

    if scene.next:
        scene = scene.next

    scanlines()
    vignette()

    pygame.display.flip()
    clock.tick(120)