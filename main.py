import pygame


keyAsignments = {
    pygame.K_0: "0",
    pygame.K_1: "1",
    pygame.K_2: "2",
    pygame.K_3: "3",
    pygame.K_4: "4",
    pygame.K_5: "5",
    pygame.K_6: "6",
    pygame.K_7: "7",
    pygame.K_8: "8",
    pygame.K_9: "9",
    pygame.K_KP_0: "0",
    pygame.K_KP_1: "1",
    pygame.K_KP_2: "2",
    pygame.K_KP_3: "3",
    pygame.K_KP_4: "4",
    pygame.K_KP_5: "5",
    pygame.K_KP_6: "6",
    pygame.K_KP_7: "7",
    pygame.K_KP_8: "8",
    pygame.K_KP_9: "9",
    
    pygame.K_PLUS: "Plus",
    pygame.K_MINUS: "Minus",
    pygame.K_KP_PLUS: "Plus",
    pygame.K_KP_MINUS: "Minus",
    
    pygame.K_a: "@",
    pygame.K_f: "Full",
    pygame.K_o: "Out",
    pygame.K_p: "Patch",
    pygame.K_t: "Thru",
    pygame.K_r: "Record",
    pygame.K_q: "Cue",
    pygame.K_g: "Group",
    pygame.K_c: "Chan",
    
    pygame.K_SLASH: "/",
    
    pygame.K_RETURN: "Enter",
    pygame.K_KP_ENTER: "Enter",
    pygame.K_BACKSPACE: "Clear",
    pygame.K_DELETE: "Delete",
    pygame.K_SPACE: "Go"
}

numbers = ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")

def create_command_tree():
    channelTree = {
        "<num>": {
            "@": {
                "<num>": {}, # Level
                "Full": {},
                "Out": {},
            },
            "Full": {},
            "Out": {},
            "Record": {
                "Group": {
                    "<num>": {}
                }
            }
        }
    }
    
    groupTree = {
            "<num>": {
                "@": {
                    "<num>": {}, # Level
                    "Full": {},
                    "Out": {},
                },
                "Full": {},
                "Out": {},
                "Record": {
                    "Group": {
                        "<num>": {}
                    }
                }
            }
        }
    
    patchTree = {
        "<num>": { # Universe
            "/": {
                "<num>": { # Address
                    "<num>": { # Footprint
                        "<num>": {} # Spacing
                    }
                }
            }
        }
    }
    
    commandTree = {
        "Patch": {
            "<num>": { # Channel
                "@": patchTree
            }
        },
        "Chan": channelTree,
        "Group": groupTree, 
        "Record": {
            "Cue": {
                "<num>": {} # Cue
            }
        },
        "Go": {}
    }
    
    for index in ("Thru", "Minus", "Plus"):
        commandTree["Patch"]["<num>"][index] = commandTree["Patch"]
        commandTree["Chan"]["<num>"][index] = commandTree["Chan"]
        commandTree["Group"]["<num>"][index] = commandTree["Group"]
    
    return commandTree

command_tree = create_command_tree()

# COLORS
BACKGROUND = (10, 10, 10)
HEADER = (30, 30, 30)
TAB_BORDER = (74, 74, 74)
ACCENT_ONE = (217, 155, 0)
ACCENT_TWO = (26, 95, 180)

WIDTH, HEIGHT = (1920, 1080)


class CommandLine:
    def __init__(self):
        self.pos = (0, HEIGHT - 200)
        self.size = (WIDTH, 40)
        self.borderWidth = 2
        self.state = "LIVE"
        self.input = []
        
    def update_text(self):                
        self.renderText = font.render(f"{self.state}>  {" ".join(self.input)}", True, ACCENT_ONE)
        self.textRect = self.renderText.get_rect(midleft=(self.pos[0] + 10, self.pos[1] + self.size[1] / 2 - 2))
                
    def draw(self):
        pygame.draw.rect(screen, TAB_BORDER, pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1]))
        pygame.draw.rect(screen, HEADER, pygame.Rect(self.pos[0] + self.borderWidth, self.pos[1] + self.borderWidth, self.size[0] - 2 * self.borderWidth, self.size[1] - 2 * self.borderWidth))
        screen.blit(self.renderText, self.textRect)
    
    def check_next_command(self, command):
        if command == "<num>":
            return [str(i) for i in range(10)]
        else:
            nextCmds = command_tree
            for cmd in self.input:
                if all((list(cmd)[i] in numbers for i in range(len(cmd)))):
                    nextCmds = nextCmds["<num>"]
                else:
                    nextCmds = nextCmds[cmd]
            return nextCmds[command].keys()
    
    def handle(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                if len(self.input) != 0:
                    self.input.pop(-1)
                return
            if event.key in keyAsignments:
                command = keyAsignments[event.key]
                if self.input:
                    if self.input[-1] in numbers and command in numbers:
                        self.input[-1] = self.input[-1] + command
                    nextCmds = command_tree
                    for cmd in self.input:
                        if all((list(cmd)[i] in numbers for i in range(len(cmd)))):
                            nextCmds = nextCmds["<num>"]
                        else:
                            nextCmds = nextCmds[cmd]
                    for key in nextCmds.keys():
                        if command == key or command in self.check_next_command(key):
                            if command in ("Full", "Out") and self.input[-1] != "@":
                                self.input.append("@")
                            self.input.append(command)
                            return
                elif command in command_tree.keys():
                    self.input.append(command)
                elif command in numbers:
                    self.input.append("Chan")
                    self.input.append(command)

pygame.init()
pygame.font.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
font = pygame.font.SysFont("tahoma", 24)

cmd = CommandLine()

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        cmd.handle(event)



    screen.fill(BACKGROUND)
    cmd.update_text()
    cmd.draw()

    pygame.display.flip()


    clock.tick(60)

pygame.quit()