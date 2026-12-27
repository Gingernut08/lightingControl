import ctypes, pygame

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except:
    ctypes.windll.user32.SetProcessDPIAware()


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
    selectTree = {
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
        "Chan": selectTree,
        "Group": selectTree, 
        "Record": {
            "Cue": {
                "<num>": {} # Cue
            }
        },
        "Go": {},
        "Cue": {
            "<num>": {} # Cue
        },
        "Delete": {
            "Cue": {
                "<num>": {} # Cue
            },
            "Group":{
                "<num>": {} # Group
            }
        }
    }
    
    for index in ("Thru", "Minus", "Plus"):
        commandTree["Patch"]["<num>"][index] = commandTree["Patch"]
        
        if index == "Thru":
            commandTree["Chan"]["<num>"][index] = {
                "<num>": selectTree["<num>"]
            }

            commandTree["Group"]["<num>"][index] = {
                "<num>": selectTree["<num>"]
            }

        else:
            commandTree["Chan"]["<num>"][index] = {
                "Chan": selectTree,
                "Group": selectTree
            }

            commandTree["Group"]["<num>"][index] = {
                "Chan": selectTree,
                "Group": selectTree
            }
    
    return commandTree

command_tree = create_command_tree()

# COLORS
BACKGROUND = (10, 10, 10)
HEADER = (30, 30, 30)
TAB_BORDER = (74, 74, 74)
ACCENT_ONE = (217, 155, 0)
ACCENT_TWO = (26, 95, 180)

# WIDTH, HEIGHT = (1920, 1080)
WIDTH, HEIGHT = (2560, 1600)

scrollMult = 50


class FixtureTable:
    def __init__(self):
        self.pos = (100, 100)
        self.size = (WIDTH - 200, HEIGHT - 400)
        self.scrollPos = [0, 0]
        self.borderWidth = 2
        self.channelHeight = 100
        self.spacing = 20
        self.cols = ["Chan", "Intens", "N/A", "N/A"]
        self.colSize = [self.channelHeight, self.channelHeight, self.channelHeight, self.size[0] - 3 * self.channelHeight - self.spacing * 2]
        self.headSpace = 100
    
    def handle(self, event):
        if event.type == pygame.MOUSEWHEEL:
            if (len(usedChannels)) * (self.spacing + self.channelHeight) > self.size[1] - self.spacing - self.headSpace:
                self.scrollPos[1] = max(min(self.scrollPos[1] + scrollMult * event.y, 0), -(len(usedChannels)) * (self.spacing + self.channelHeight) + self.size[1] - self.spacing - self.headSpace)

    def draw(self):
        pygame.draw.rect(screen, TAB_BORDER, pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1]))
        pygame.draw.rect(screen, HEADER, pygame.Rect(self.pos[0] + self.borderWidth, self.pos[1] + self.borderWidth, self.size[0] - 2 * self.borderWidth, self.size[1] - 2 * self.borderWidth))
        screen.set_clip(pygame.Rect(self.pos[0] + self.spacing, self.pos[1] + self.spacing + self.headSpace, self.size[0] - self.spacing * 2, self.size[1] - self.spacing * 2 - self.headSpace))
        for i in range(len(usedChannels)):
            chanNum = font.render(f"CH: {usedChannels[i]}", True, ACCENT_ONE)
            intensNum = font.render(str(fixtures[usedChannels[i]].intensity), True, ACCENT_ONE)
            chanRect = chanNum.get_rect(center=(self.scrollPos[0] + self.pos[0] + self.spacing + self.colSize[0] // 2, self.headSpace + self.scrollPos[1] + i * (self.channelHeight + self.spacing) + self.pos[1] + self.spacing + self.channelHeight // 2))
            intensRect = intensNum.get_rect(center=(self.scrollPos[0] + self.pos[0] + self.spacing + self.colSize[0] + self.colSize[1] // 2, self.headSpace + self.scrollPos[1] + i * (self.channelHeight + self.spacing) + self.pos[1] + self.spacing + self.channelHeight // 2))
                        
            for j in range(len(self.cols)):
                pygame.draw.rect(screen, TAB_BORDER, pygame.Rect(self.scrollPos[0] + self.pos[0] + self.spacing + sum(self.colSize[:j]), self.headSpace + self.scrollPos[1] + i * (self.channelHeight + self.spacing) + self.pos[1] + self.spacing, self.colSize[j], self.channelHeight))
                pygame.draw.rect(screen, HEADER, pygame.Rect(self.scrollPos[0] + self.pos[0] + self.borderWidth + self.spacing + sum(self.colSize[:j]), self.headSpace + self.scrollPos[1] + i * (self.channelHeight + self.spacing) + self.pos[1] + self.borderWidth + self.spacing, self.colSize[j] - 2 * self.borderWidth, self.channelHeight - 2 * self.borderWidth))
            screen.blit(chanNum, chanRect)
            screen.blit(intensNum, intensRect)
        screen.set_clip(None)

class Group:
    def __init__(self):
        self.fixtures = []
        

class Fixture:
    def __init__(self):
        self.channel = None
        self.address = None
        self.universe = None
        self.footprint = None
        self.intensity = None
        self.atributes = {}

class CommandLine:
    def __init__(self):
        self.pos = (0, HEIGHT - 200)
        self.size = (WIDTH, 40)
        self.borderWidth = 2
        self.state = "LIVE"
        self.input = []

    def select_group(self, group, state):
        selected = {}

        for fixture in group.fixtures:
            selected[str(fixture.channel)] = state

        return selected
    
    def select_range(self, a, b, type, state):
        selected = {}
        for i in range(a, b + 1):
            if type == "Group":
                selected.update(self.select_group(groups[str(i)], state))
            if type == "Chan":
                selected[str(i)] = state
        return selected

    def run(self):
        if not self.input:
            return

        if self.input[0] == "Patch":
            return

        if "@" in self.input:
            selection = self.input[:self.input.index("@")]
            level = self.input[self.input.index("@") + 1:]
        else:
            selection = self.input
            level = None

        selectedChannels = {}

        i = 0
        currentType = None
        operation = True

        while i < len(selection):
            item = selection[i]

            if item in ("Chan", "Group"):
                currentType = item
                i += 1
                continue

            if item in ("Plus", "Minus"):
                operation = item == "Plus"
                i += 1
                continue

            if item in numbers:
                start = int(item)
                end = start

                if i + 2 < len(selection) and selection[i + 1] == "Thru":
                    end = int(selection[i + 2])
                    i += 2

                newSelection = self.select_range(
                    start, end, currentType, operation
                )

                for channel, state in newSelection.items():
                    if state:
                        selectedChannels[channel] = True
                    else:
                        selectedChannels.pop(channel, None)

            i += 1

        if level is not None:
            if not level:
                return

            if level[0] == "Full":
                intensity = 100
            elif level[0] == "Out":
                intensity = 0
            else:
                intensity = int(level[0])

            if not 0 <= intensity <= 100:
                return

            for channel in selectedChannels:
                fixtures[channel].intensity = intensity
    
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


    def handle_number(self, command):
        prevCmd = self.input[-1] if self.input else None
        inputCopy = self.input.copy()

        # Get next valid inputs
        validCommand = command_tree
        for input in inputCopy:
            if input[0] in numbers:
                input = "<num>"
            validCommand = validCommand[input]

        # Add Chan to start a fresh command
        if not self.input:
            self.input.append("Chan")
            self.input.append(command)
            return True

        # Add number if prev command segment is number
        if prevCmd[0] in numbers:
            newNum = prevCmd + command
            if int(newNum) <= 100:
                self.input[-1] = newNum
            return True

        # Add number if in valid tree
        if "<num>" in validCommand:
            self.input.append(command)
            return True

        # Replace Full or Out command
        if len(self.input) > 1:
            if self.input[-1] in ("Full", "Out"):
                if self.input[-2] == "@":
                    self.input[-1] = command
                    return True

        # Add Group or Chan definition automatically
        if self.input[-1] in ("Plus", "Minus"):
            if all(i in validCommand for i in ("Chan", "Group")):
                definition = "Chan"
                for input in reversed(inputCopy):
                    if input in ("Chan", "Group"):
                        definition = input
                        break
                if "<num>" in validCommand[definition]:
                    self.input.append(definition)
                    self.input.append(command)
                    return True

        return False


    def handle(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                if len(self.input) != 0:
                    self.input.pop(-1)
                return
            if event.key in keyAsignments:
                command = keyAsignments[event.key]
                if command in numbers:
                    self.handle_number(command)
                if self.input:
                    if command == "Full":
                        if self.input[-1] == "Full":
                            self.run()
                            return
                    # if (command in numbers or command in ("Full", "Out")) and len(self.input) > 2:
                    #     if self.input[-2] == "@":
                    #         if self.input[-1][0] in numbers or self.input[-1] in ("Full", "Out"):
                    #             if self.input[-1] in numbers:
                    #                 self.input[-1] = self.input[-1] + command
                    #             else:
                    #                 self.input[-1] = command
                    # if command in numbers:
                    #     if self.input[-1] in numbers:
                    #         self.input[-1] = self.input[-1] + command
                    #     if self.input[-1] in ("Plus", "Minus"):
                    #         item = None
                    #         items = self.input.copy()
                    #         while items and item not in ("Chan", "Group"):
                    #             item = items.pop()
                    #         if item not in ("Chan", "Group"):
                    #             self.input.append("Chan")
                    #         else:
                    #             self.input.append(item)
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
                            if self.input[-1] == "Out":
                                self.run()
                            return
                elif command in command_tree.keys():
                    self.input.append(command)
                elif command in numbers:
                    self.input.append("Chan")
                    self.input.append(command)
                if command == "Enter":
                    self.run()
                    return
                if self.input[-1] == "Out":
                    self.run()
                    return

pygame.init()
pygame.font.init()


screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
font = pygame.font.SysFont("tahoma", 24)


clock = pygame.time.Clock()
running = True


usedChannels = [str(i + 1) for i in range(50)]
fixtures = {
    fix: Fixture() for fix in usedChannels
}


groups = {}


cmd = CommandLine()
spreadSheet = FixtureTable()


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        cmd.handle(event)
        spreadSheet.handle(event)



    screen.fill(BACKGROUND)
    cmd.update_text()
    cmd.draw()
    spreadSheet.draw()

    pygame.display.flip()


    clock.tick(60)

pygame.quit()