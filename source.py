import pygame
import pickle

def avg(a):
    total = 0
    for i in a:
        total+=i
    return total/len(a)

def quit_game():
    pygame.quit()
    exit()

#Color List starts
red = (255,0,0)
green = (0,255,0)
white = (255,255,255)
black = (0,0,0)
blue = (0,0,255)
cyan = (0,255,255)
yellow = (255,255,0)
orange = (255,128,0)
pink = (255,0,255)
grey = (128,128,128)
#End of Color list

try:
    file = open("options.bin",'rb')
except FileNotFoundError:
    file = open("options.bin","wb")
    data = [(1280,720),True,False,30]
    pickle.dump(data,file)
    file.close()
    
#inportant Settings
file = open("options.bin","rb")
data = pickle.load(file)
global default_res,always_fullscreen,show_fps,fps
default_res = data[0]
always_fullscreen = data[1]
show_fps = data[2]
fps = data[3]
file.close()
global mousecounterforsomething
mousecounterforsomething = 0

pygame.init()
pygame.mouse.set_visible(False)
display_res = pygame.display.Info()
screen = pygame.display.set_mode((display_res.current_w,display_res.current_h))
Program_clock = pygame.time.Clock()
if always_fullscreen:
    pygame.display.toggle_fullscreen()
else:
    pygame.display.set_mode(default_res)
global Scale_x,Scale_y
Scale_x = 1.0
Scale_y = 1.0
pygame.display.set_caption("Maze Trace")
def render_fps(fps):
    if show_fps == False:
        return
    fps = int(fps)
    textfont = pygame.font.SysFont("Times New Roman",20)
    textfield = textfont.render("FPS: "+str(fps),True,white)
    textrect = textfield.get_rect()
    screen.blit(textfield,textrect)
    return
def update_options():
    file = open("options.bin","wb")
    data = [default_res,always_fullscreen,show_fps,fps]
    pickle.dump(data,file)
    file.close()
    return None

def draw_pointer(mouse_pos):
    global mousecounterforsomething,Scale_x,Scale_y
    color = red
    if fps//8 < mousecounterforsomething <= (fps//8)*2:
        color = green
    elif (fps//8)*2 < mousecounterforsomething <=(fps//8)*3:
        color = white 
    elif (fps//8)*3 < mousecounterforsomething <=(fps//8)*4:
        color = black
    elif (fps//8)*4 < mousecounterforsomething <=(fps//8)*5:
        color = blue
    elif (fps//8)*5 < mousecounterforsomething <=(fps//8)*6:
        color = cyan
    elif (fps//8)*6 < mousecounterforsomething <=(fps//8)*7:
        color = yellow
    elif (fps//8)*7 < mousecounterforsomething <=(fps//8)*8:
        color = pink
    elif fps <= mousecounterforsomething:
        mousecounterforsomething = 0
    mousecounterforsomething += 1
    pygame.draw.circle(screen,color,mouse_pos,7*avg([Scale_x,Scale_y]))
    return

def fullscreen_function():
    if not pygame.display.is_fullscreen():
        pygame.display.set_mode((display_res.current_w,display_res.current_h))
        pygame.display.toggle_fullscreen()
    else:
        pygame.display.set_mode(default_res)
    return

def Loading_Screen(Text):
    global Scale_x,Scale_y
    pygame.display.update()
    counter = 0
    while True:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        screen.fill(black)
        Program_clock.tick(fps)
        textfield = Global_font.render(Text,True,white)
        textrec = textfield.get_rect()
        if counter == fps*3:
            break
        textrec.center = (currentres.current_w//2,currentres.current_h//2)
        screen.blit(textfield,textrec)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.QUIT:
                quit_game()
        mousepos = pygame.mouse.get_pos()
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
        counter+=1
    return None

def LevelSelctor():
    global Scale_x,Scale_y
    running = True
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        screen.fill(black)
        Program_clock.tick(fps)
        textfield = Global_font.render("Select the level you want",True,white)
        textrec = textfield.get_rect()
        textrec.center = (currentres.current_w//2,currentres.current_h//6)
        screen.blit(textfield,textrec)
        Level_Font = pygame.font.SysFont("Times New Roman",int(25*avg([Scale_x,Scale_y])))
        col1,col2,col3 = [],[],[]
        center1 = [(currentres.current_w//8)*2,(currentres.current_h//15)*4]
        center2 = [(currentres.current_w//8)*4,(currentres.current_h//15)*4]
        center3 = [(currentres.current_w//8)*6,(currentres.current_h//15)*4]
        for i in range(1,11):
            temptext = Level_Font.render("Level-"+str(i),True,white)
            temprect = temptext.get_rect()
            temprect.center = tuple(center1)
            screen.blit(temptext,temprect)
            center1[1] = center1[1] + (currentres.current_h//15)
            col1.append([temptext,temprect])
        for i in range(11,21):
            temptext = Level_Font.render("Level-"+str(i),True,white)
            temprect = temptext.get_rect()
            temprect.center = tuple(center2)
            screen.blit(temptext,temprect)
            center2[1] = center2[1] + (currentres.current_h//15)
            col2.append([temptext,temprect])
        for i in range(21,31):
            temptext = Level_Font.render("Level-"+str(i),True,white)
            temprect = temptext.get_rect()
            temprect.center = tuple(center3)
            screen.blit(temptext,temprect)
            center3[1] = center3[1] + (currentres.current_h//15)
            col3.append([temptext,temprect])
        del center1,center2,center3
        back_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        back_text = back_font.render("Back",True,white)
        back_rect = back_text.get_rect()
        back_rect.center = ((currentres.current_w//30)*3,(currentres.current_h//30)*28)
        screen.blit(back_text,back_rect)
        mousepos = pygame.mouse.get_pos()
        button_length = (currentres.current_w//13)
        button_height = (currentres.current_h//30)*2
        level_length = currentres.current_w//11
        level_height = currentres.current_h//17
        def is_level_button(level):
            required_button = None
            center = None
            if 1 <= level <=10:
                required_button = col1[level-1][1]
                center = required_button.center
            elif 11 <= level <= 20:
                required_button = col2[level-11][1]
                center = required_button.center
            elif 21 <= level <=30:
                required_button = col3[level-21][1]
                center = required_button.center
            if ((center[0]-(level_length//2)) <= mousepos[0] <= (center[0]+(level_length//2))) and ((center[1]-(level_height//2)) <= mousepos[1] <= (center[1]+(level_height//2))):
                return True
            return False
        
        def render_level_button(level):
            required_button = None
            center = None
            color = None
            if 1 <= level <=10:
                required_button = col1[level-1]
                center = required_button[1].center
                color = blue
            elif 11 <= level <= 20:
                required_button = col2[level-11]
                center = required_button[1].center
                color = cyan
            elif 21 <= level <=30:
                required_button = col3[level-21]
                center = required_button[1].center
                color = pink
            temp = pygame.Rect(0,0,level_length,level_height)
            temp.center = center
            pygame.draw.rect(screen,color,temp,0)
            screen.blit(required_button[0],required_button[1])
            return None
        
        def is_back_button():
            if (((currentres.current_w//30)*3)-(button_length//2) <= mousepos[0] <= ((currentres.current_w//30)*3)+(button_length//2)) and (((currentres.current_h//30)*28)-(button_height//2) <= mousepos[1] <= ((currentres.current_h//30)*28)+(button_height//2)):
                return True
            return False
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    running = False
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.QUIT:
                quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if events.button == 1:
                    if is_back_button():
                        running=False
                    for i in range(1,31):
                        if is_level_button(i):
                            load_level(i)
        if is_back_button():
            button_rect = pygame.Rect(0,0,button_length,button_height)
            button_rect.center = back_rect.center
            pygame.draw.rect(screen,green,button_rect,0)
            screen.blit(back_text,back_rect)
        else:
            for i in range(1,31):
                if is_level_button(i):
                    render_level_button(i)
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None

def Options_Menu():
    global Scale_x,Scale_y,default_res,always_fullscreen,fps,show_fps
    running = True
    current_screen = default_res
    full_set = always_fullscreen
    current_fps = fps
    dis_fps = show_fps
    changes = False
    while running:
        mousepos = pygame.mouse.get_pos()
        def render_toggle_button(state,posy):
            toggle_box = pygame.Rect((currentres.current_w//10)*6,posy,(currentres.current_w//30),currentres.current_h//30)
            slider_length = currentres.current_w//60
            slider_height = currentres.current_h//30
            x = (currentres.current_w//10)*6
            color = red
            if state == True:
                x = x + slider_length
                color = green
            pygame.draw.rect(screen,color,(x,posy,slider_length,slider_height),0)
            pygame.draw.rect(screen,white,toggle_box,3)
            return None
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        screen.fill(black)
        Program_clock.tick(fps)
        textfield = Global_font.render("Options",True,white)
        textrec = textfield.get_rect()
        textrec.center = (currentres.current_w//2,currentres.current_h//6)
        screen.blit(textfield,textrec)
        back_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        back_text = back_font.render("Back",True,white)
        back_rect = back_text.get_rect()
        back_rect.center = ((currentres.current_w//30)*3,(currentres.current_h//30)*28)
        button_length = (currentres.current_w//13)
        button_height = (currentres.current_h//30)*2
        screen.blit(back_text,back_rect)
        option_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        resolution_text = option_font.render("Default Resolution: ",True,white)
        fps_text = option_font.render("Frame Per Second: ",True,white)
        full_text = option_font.render("Always Open with FullScreen: ",True,white)
        show_fps_text = option_font.render("Always show Current FPS: ",True,white)
        resolution_rect = resolution_text.get_rect()
        fps_rect = fps_text.get_rect()
        full_rect = full_text.get_rect()
        show_fps_rect = show_fps_text.get_rect()
        resolution_rect.x = (currentres.current_w//10)*2
        resolution_rect.y = (currentres.current_h//10)*4
        screen.blit(resolution_text,resolution_rect)
        fps_rect.x = (currentres.current_w//10)*2
        fps_rect.y = (currentres.current_h//10)*5
        screen.blit(fps_text,fps_rect)
        full_rect.x = (currentres.current_w//10)*2
        full_rect.y = (currentres.current_h//10)*6
        screen.blit(full_text,full_rect)
        show_fps_rect.x = (currentres.current_w//10)*2
        show_fps_rect.y = (currentres.current_h//10)*7
        screen.blit(show_fps_text,show_fps_rect)
        resolution_text = option_font.render(str(current_screen[0])+" x "+str(current_screen[1]),True,white)
        fps_text = option_font.render(str(current_fps),True,white)
        resolution_rect = resolution_text.get_rect()
        fps_rect = fps_text.get_rect()
        resolution_rect.x = (currentres.current_w//10)*6
        resolution_rect.y = (currentres.current_h//10)*4
        screen.blit(resolution_text,resolution_rect)
        fps_rect.x = (currentres.current_w//10)*6
        fps_rect.y = (currentres.current_h//10)*5
        screen.blit(fps_text,fps_rect)
        render_toggle_button(dis_fps,(currentres.current_h//10)*7)
        render_toggle_button(full_set,(currentres.current_h//10)*6)
        apply_text = back_font.render("Apply Changes",True,white)
        apply_rect = apply_text.get_rect()
        apply_rect.center = ((currentres.current_w//30)*26,(currentres.current_h//30)*28)
        if changes == True:
            screen.blit(apply_text,apply_rect)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    running = False
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if events.button == 1:
                    if is_back_button():
                        running=False
                    elif is_apply_button() and changes == True:
                        running=False
                        default_res = current_screen
                        always_fullscreen = full_set
                        fps = current_fps
                        show_fps = dis_fps
                        update_options()
                    elif is_resolution_button():
                        if current_screen == (480,320):
                            current_screen = (480,640)
                        elif current_screen == (480,640):
                            current_screen = (1280,720)
                        elif current_screen == (1280,720):
                            current_screen = (1920,1080)
                        elif current_screen == (1920,1080):
                            current_screen = (480,320)
                        if not changes:
                            changes = not changes
                    elif is_fps_button():
                        if current_fps == 10:
                            current_fps = 30
                        elif current_fps == 30:
                            current_fps = 60
                        elif current_fps == 60:
                            current_fps = 90
                        elif current_fps == 90:
                            current_fps = 120
                        elif current_fps == 120:
                            current_fps = 144
                        elif current_fps == 144:
                            current_fps = 165
                        elif current_fps == 165:
                            current_fps = 240
                        elif current_fps == 240:
                            current_fps = 360
                        elif current_fps == 360:
                            current_fps = 480
                        elif current_fps == 480:
                            current_fps = 10
                        if not changes:
                            changes = not changes
                    elif is_full_button():
                        if full_set:
                            full_set = False
                        elif not full_set:
                            full_set = True
                        if not changes:
                            changes = not changes
                    elif is_show_fps_button():
                        if dis_fps:
                            dis_fps = False
                        elif not dis_fps:
                            dis_fps = True
                        if not changes:
                            changes = not changes
            elif events.type == pygame.QUIT:
                quit_game()
        mousepos = pygame.mouse.get_pos()
        def is_back_button():
            if (((currentres.current_w//30)*3)-(button_length//2) <= mousepos[0] <= ((currentres.current_w//30)*3)+(button_length//2)) and (((currentres.current_h//30)*28)-(button_height//2) <= mousepos[1] <= ((currentres.current_h//30)*28)+(button_height//2)):
                return True
            return False
        def is_apply_button():
            if (((currentres.current_w//30)*26)-(button_length) <= mousepos[0] <= ((currentres.current_w//30)*26  )+(button_length)) and (((currentres.current_h//30)*28)-(button_height//2) <= mousepos[1] <= ((currentres.current_h//30)*28)+(button_height//2)):
                return True
            return False
        def is_resolution_button():
            x = resolution_rect.x - 30
            ceny = resolution_rect.centery
            res_length = (currentres.current_w//10)*2
            res_height = (currentres.current_h//20)
            if (x <= mousepos[0] <= x+res_length) and (ceny-(res_height//2) <= mousepos[1] <= ceny + (res_height//2)):
                return True
            return False
        def is_fps_button():
            x = fps_rect.x - 30
            ceny = fps_rect.centery
            fps_length = (currentres.current_w//20)*2
            fps_height = (currentres.current_h//20)
            if (x <= mousepos[0] <= x+fps_length) and (ceny-(fps_height//2) <= mousepos[1] <= ceny + (fps_height//2)):
                return True
            return False
        def is_full_button():
            x = (currentres.current_w//10)*6
            y = (currentres.current_h//10)*6
            length = currentres.current_w//30
            height = currentres.current_h//30
            if (x <= mousepos[0] <= x+length) and (y <= mousepos[1] <= y+height):
                return True
            return False
        def is_show_fps_button():
            x = (currentres.current_w//10)*6
            y = (currentres.current_h//10)*7
            length = currentres.current_w//30
            height = currentres.current_h//30
            if (x <= mousepos[0] <= x+length) and (y <= mousepos[1] <= y+height):
                return True
            return False
        if is_back_button():
            button_rect = pygame.Rect(0,0,button_length,button_height)
            button_rect.center = back_rect.center
            pygame.draw.rect(screen,green,button_rect,0)
            screen.blit(back_text,back_rect)

        if is_apply_button() and changes==True:
            button_rect = pygame.Rect(0,0,button_length*2,button_height)
            button_rect.center = apply_rect.center
            pygame.draw.rect(screen,pink,button_rect,0)
            screen.blit(apply_text,apply_rect)
            
        if is_resolution_button():
            res_length = (currentres.current_w//10)*2
            res_height = (currentres.current_h//20)
            temp = pygame.Rect(resolution_rect.x-30,resolution_rect.y,res_length,res_height)
            temp.centery = resolution_rect.centery
            pygame.draw.rect(screen,white,temp,1)
        
        if is_fps_button():
            fps_length = (currentres.current_w//20)*2
            fps_height = (currentres.current_h//20)
            temp = pygame.Rect(fps_rect.x-30,0,fps_length,fps_height)
            temp.centery = fps_rect.centery
            pygame.draw.rect(screen,white,temp,1)
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None
def level_end(status):
    global Scale_x,Scale_y
    running = True
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(40*avg([Scale_x,Scale_y])))
        screen.fill(black)
        Program_clock.tick(fps)
        textfield = Global_font.render(status,True,white)
        textrec = textfield.get_rect()
        textrec.center = (currentres.current_w//2,currentres.current_h//6)
        screen.blit(textfield,textrec)
        Global_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        Next_text = Global_font.render("Next Level",True,white)
        Next_rect = Next_text.get_rect()
        Next_rect.center = (currentres.current_w//2,(currentres.current_h//10)*4)
        restart_text = Global_font.render("Restart Game",True,white)
        option_text = Global_font.render("Options",True,white)
        change_text = Global_font.render("Change Level",True,white)
        option_rect = option_text.get_rect()
        restart_rect = restart_text.get_rect()
        change_rect = change_text.get_rect()
        option_rect.center = (currentres.current_w//2,(currentres.current_h//10)*5)
        restart_rect.center = (currentres.current_w//2,(currentres.current_h//10)*6)
        change_rect.center = (currentres.current_w//2,(currentres.current_h//10)*7)
        button_rect = pygame.Rect(0,0,currentres.current_w//6,currentres.current_h//20)
        screen.blit(restart_text,restart_rect)
        screen.blit(option_text,option_rect)
        screen.blit(change_text,change_rect)
        if status == "Level Completed":
            screen.blit(Next_text,Next_rect)
        mousepos = pygame.mouse.get_pos()
        def is_restart_button():
            if (restart_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= restart_rect.centerx+(currentres.current_w//12)) and (restart_rect.centery-(currentres.current_w//40) <= mousepos[1] <= restart_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_change_button():
            if (change_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= change_rect.centerx+(currentres.current_w//12)) and (change_rect.centery-(currentres.current_w//40) <= mousepos[1] <= change_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_option_button():
            if (option_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= option_rect.centerx+(currentres.current_w//12)) and (option_rect.centery-(currentres.current_w//40) <= mousepos[1] <= option_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_next_button():
            if (Next_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= Next_rect.centerx+(currentres.current_w//12)) and (Next_rect.centery-(currentres.current_w//40) <= mousepos[1] <= Next_rect.centery+(currentres.current_w//40)):
                return True
            return False
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_q:
                    quit_game()
            if events.type == pygame.MOUSEBUTTONDOWN:
                if events.button == 1:
                    if is_restart_button():
                        return "restart"
                    elif is_change_button():
                        return None
                    elif is_option_button():
                        Options_Menu()
                    elif is_next_button() and status == "Level Completed":
                        return "next"
        if is_next_button() and status == "Level Completed":
            button_rect.center = Next_rect.center
            pygame.draw.rect(screen,green,button_rect,0)
            screen.blit(Next_text,Next_rect)
        
        elif is_restart_button():
            button_rect.center = restart_rect.center
            pygame.draw.rect(screen,pink,button_rect,0)
            screen.blit(restart_text,restart_rect)
        elif is_change_button():
            button_rect.center = change_rect.center
            pygame.draw.rect(screen,green,button_rect,0)
            screen.blit(change_text,change_rect)
        elif is_option_button():
            button_rect.center = option_rect.center
            pygame.draw.rect(screen,cyan,button_rect,0)
            screen.blit(option_text,option_rect)
        render_fps(Program_clock.get_fps())
        draw_pointer(mousepos)
        pygame.display.update()
    return None

def teleport():
    global Scale_x,Scale_y
    running = True
    color = 0
    factor = 255/(fps)
    condition = True
    counter = 0
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(70*avg([Scale_x,Scale_y])),italic=True,bold=True)
        Program_clock.tick(fps)
        screen.fill((color,color,color))
        text = Global_font.render("Casting Spells and Rituals...",True,white)
        text_rect = text.get_rect()
        text_rect.centerx = currentres.current_w//2
        text_rect.centery = currentres.current_h//2
        screen.blit(text,text_rect)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_q:
                    quit_game()
        if condition:
            if color + factor >255:
                color = 255
            else:
                color += factor
        else:
            if color - factor < 0:
                color = 0
            else:
                color -= factor
        if counter>=fps:
            if condition:
                counter=0
                condition = False
            else:
                return
        counter+=1
        mousepos = pygame.mouse.get_pos()
        render_fps(Program_clock.get_fps())
        draw_pointer(mousepos)
        pygame.display.update()
        
def pause_game():
    global Scale_x,Scale_y
    running = True
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(40*avg([Scale_x,Scale_y])))
        screen.fill(black)
        Program_clock.tick(fps)
        textfield = Global_font.render("Game Paused",True,white)
        textrec = textfield.get_rect()
        textrec.center = (currentres.current_w//2,currentres.current_h//6)
        screen.blit(textfield,textrec)
        Global_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        resume_text = Global_font.render("Resume Game",True,white)
        restart_text = Global_font.render("Restart Game",True,white)
        option_text = Global_font.render("Options",True,white)
        abort_text = Global_font.render("Abort Game",True,white)
        resume_rect = resume_text.get_rect()
        option_rect = option_text.get_rect()
        restart_rect = restart_text.get_rect()
        abort_rect = abort_text.get_rect()
        resume_rect.center = (currentres.current_w//2,(currentres.current_h//10)*4)
        option_rect.center = (currentres.current_w//2,(currentres.current_h//10)*5)
        restart_rect.center = (currentres.current_w//2,(currentres.current_h//10)*6)
        abort_rect.center = (currentres.current_w//2,(currentres.current_h//10)*7)
        button_rect = pygame.Rect(0,0,currentres.current_w//6,currentres.current_h//20)
        screen.blit(resume_text,resume_rect)
        screen.blit(restart_text,restart_rect)
        screen.blit(option_text,option_rect)
        screen.blit(abort_text,abort_rect)
        mousepos = pygame.mouse.get_pos()
        def is_resume_button():
            if (resume_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= resume_rect.centerx+(currentres.current_w//12)) and (resume_rect.centery-(currentres.current_w//40) <= mousepos[1] <= resume_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_restart_button():
            if (restart_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= restart_rect.centerx+(currentres.current_w//12)) and (restart_rect.centery-(currentres.current_w//40) <= mousepos[1] <= restart_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_abort_button():
            if (abort_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= abort_rect.centerx+(currentres.current_w//12)) and (abort_rect.centery-(currentres.current_w//40) <= mousepos[1] <= abort_rect.centery+(currentres.current_w//40)):
                return True
            return False
        def is_option_button():
            if (option_rect.centerx-(currentres.current_w//12) <= mousepos[0] <= option_rect.centerx+(currentres.current_w//12)) and (option_rect.centery-(currentres.current_w//40) <= mousepos[1] <= option_rect.centery+(currentres.current_w//40)):
                return True
            return False
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    running = False
                elif events.key == pygame.K_q:
                    quit_game()
            if events.type == pygame.MOUSEBUTTONDOWN:
                if events.button == 1:
                    if is_resume_button():
                        return None
                    elif is_restart_button():
                        return "restart"
                    elif is_abort_button():
                        return "abort"
                    elif is_option_button():
                        Options_Menu()
        if is_resume_button():
            button_rect.center = resume_rect.center
            pygame.draw.rect(screen,green,button_rect,0)
            screen.blit(resume_text,resume_rect)
        elif is_restart_button():
            button_rect.center = restart_rect.center
            pygame.draw.rect(screen,pink,button_rect,0)
            screen.blit(restart_text,restart_rect)
        elif is_abort_button():
            button_rect.center = abort_rect.center
            pygame.draw.rect(screen,red,button_rect,0)
            screen.blit(abort_text,abort_rect)
        elif is_option_button():
            button_rect.center = option_rect.center
            pygame.draw.rect(screen,cyan,button_rect,0)
            screen.blit(option_text,option_rect)
        render_fps(Program_clock.get_fps())
        draw_pointer(mousepos)
        pygame.display.update()
    return None

def level1():
    global Scale_x,Scale_y
    def finishframe(currentres):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            charpos = [0,0]
            Scale_x = currentres.current_h/default_res[1]
            Scale_y = currentres.current_w/default_res[0]
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("S",True,white)
            Finish_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            finish_rect = Finish_text.get_rect()
            start_rect.centerx = (currentres.current_w//15)*2
            start_rect.centery = (currentres.current_h//20)*16
            start_rect.centerx += (sep_length*9) + (sep_height*9) + (sep_length//2)
            start_rect.centery -= sep_height + (sep_length//2)
            finish_rect.centerx = (currentres.current_w//15)*2
            finish_rect.centery = (currentres.current_h//20)*16
            finish_rect.centerx += sep_length//2
            finish_rect.centery -= (sep_height*5)+(sep_length*4)+(sep_length//2)
            screen.blit(Start_text,start_rect)
            screen.blit(Finish_text,finish_rect)
            Long1 = pygame.Rect(0,0,(sep_height*10)+(sep_length*10),sep_height)
            Long1.left = (currentres.current_w//15)*2
            Long1.bottom = (currentres.current_h//20)*16
            Long2 = pygame.Rect(0,0,(sep_height*10)+(sep_length*9),sep_height)
            Long2.left = (currentres.current_w//15)*2 + sep_length
            Long2.bottom = (currentres.current_h//20)*16 - (sep_length + sep_height)
            pygame.draw.rect(screen,white,Long1,0)
            pygame.draw.rect(screen,white,Long2,0)
            sep1 = pygame.Rect(0,0,sep_height,sep_length)
            starting = [Long1.x+sep_length,Long1.y]
            for i in range(0,11):
                sep1.left = starting[0]
                sep1.bottom = starting[1]
                pygame.draw.rect(screen,white,sep1,0)
                starting[0] += sep_length+sep_height
            Long3 = pygame.Rect(0,0,sep_height,(sep_length*5)+(sep_height*6))
            Long3.left = (currentres.current_w//15)*2
            Long3.bottom = (currentres.current_h//20)*16
            Long3.left -= (sep_height)
            pygame.draw.rect(screen,white,Long3,0)
            Long4 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
            Long4.left = (currentres.current_w//15)*2
            Long4.bottom = (currentres.current_h//20)*16
            Long4.left += sep_length
            Long4.bottom -= (sep_height*2)+sep_length
            pygame.draw.rect(screen,white,Long4,0)
            sep2 = pygame.Rect(0,0,sep_length,sep_height)
            starting = [Long3.left+sep_height,Long3.bottom-(sep_length+sep_height)]
            for i in range(0,5):
                sep2.left = starting[0]
                sep2.bottom = starting[1]
                pygame.draw.rect(screen,white,sep2,0)
                starting[1] -= sep_length+sep_height
            charpos[0] = (currentres.current_w//15)*2
            charpos[1] = (currentres.current_h//20)*16
            charpos[1] -= sep_height + (sep_length//2) + (sep_height*4) + (sep_length*4)
            charpos[0] += sep_length//2
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            pygame.draw.circle(screen,cyan,charpos,radius)
            render_fps(Program_clock.get_fps())
            draw_pointer(mousepos)
            counter+=1
            pygame.display.update()

    def frame1(currentres,block):
        global Scale_x,Scale_y
        charpos = [0,0]
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        Finish_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        finish_rect = Finish_text.get_rect()
        start_rect.centerx = (currentres.current_w//15)*2
        start_rect.centery = (currentres.current_h//20)*16
        start_rect.centerx += (sep_length*9) + (sep_height*9) + (sep_length//2)
        start_rect.centery -= sep_height + (sep_length//2)
        finish_rect.centerx = (currentres.current_w//15)*2
        finish_rect.centery = (currentres.current_h//20)*16
        finish_rect.centerx += sep_length//2
        finish_rect.centery -= (sep_height*5)+(sep_length*4)+(sep_length//2)
        screen.blit(Start_text,start_rect)
        screen.blit(Finish_text,finish_rect)
        Long1 = pygame.Rect(0,0,(sep_height*10)+(sep_length*10),sep_height)
        Long1.left = (currentres.current_w//15)*2
        Long1.bottom = (currentres.current_h//20)*16
        Long2 = pygame.Rect(0,0,(sep_height*10)+(sep_length*9),sep_height)
        Long2.left = (currentres.current_w//15)*2 + sep_length
        Long2.bottom = (currentres.current_h//20)*16 - (sep_length + sep_height)
        pygame.draw.rect(screen,white,Long1,0)
        pygame.draw.rect(screen,white,Long2,0)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        starting = [Long1.x+sep_length,Long1.y]
        for i in range(0,11):
            sep1.left = starting[0]
            sep1.bottom = starting[1]
            pygame.draw.rect(screen,white,sep1,0)
            starting[0] += sep_length+sep_height
        Long3 = pygame.Rect(0,0,sep_height,(sep_length*5)+(sep_height*6))
        Long3.left = (currentres.current_w//15)*2
        Long3.bottom = (currentres.current_h//20)*16
        Long3.left -= (sep_height)
        pygame.draw.rect(screen,white,Long3,0)
        Long4 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
        Long4.left = (currentres.current_w//15)*2
        Long4.bottom = (currentres.current_h//20)*16
        Long4.left += sep_length
        Long4.bottom -= (sep_height*2)+sep_length
        pygame.draw.rect(screen,white,Long4,0)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        starting = [Long3.left+sep_height,Long3.bottom-(sep_length+sep_height)]
        for i in range(0,5):
            sep2.left = starting[0]
            sep2.bottom = starting[1]
            pygame.draw.rect(screen,white,sep2,0)
            starting[1] -= sep_length+sep_height
        message_font = pygame.font.SysFont("Times New Roman",int(40*avg([Scale_x,Scale_y])),italic=True)
        context1 = message_font.render("Use 'WASD' keys to move",True,white)
        context2 = message_font.render("You can also use arrow key",True,white)
        context3 = message_font.render("Use 'F' key to finish game",True,white)
        context1_rect = context1.get_rect()
        context1_rect.centerx = (currentres.current_w//10)*6
        context1_rect.centery = (currentres.current_h//10)*4
        screen.blit(context1,context1_rect)
        context2_rect = context2.get_rect()
        context2_rect.centerx = (currentres.current_w//10)*6
        context2_rect.centery = ((currentres.current_h//10)*4) + int(40*avg([Scale_x,Scale_y]))+5
        screen.blit(context2,context2_rect)
        context3_rect = context3.get_rect()
        context3_rect.centerx = (currentres.current_w//10)*6
        context3_rect.centery = ((currentres.current_h//10)*4) + int(40*avg([Scale_x,Scale_y])*2)+10
        screen.blit(context3,context3_rect)
        charpos[0] = (currentres.current_w//15)*2
        charpos[1] = (currentres.current_h//20)*16
        if block == 0:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*9) + (sep_height*9) + (sep_length//2)
        elif block == 1:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*8) + (sep_height*8) + (sep_length//2)
        elif block == 2:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*7) + (sep_height*7) + (sep_length//2)
        elif block == 3:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*6) + (sep_height*6) + (sep_length//2)
        elif block == 4:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*5) + (sep_height*5) + (sep_length//2)
        elif block == 5:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*4) + (sep_height*4) + (sep_length//2)
        elif block == 6:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*3) + (sep_height*3) + (sep_length//2)
        elif block == 7:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += (sep_length*2) + (sep_height*2) + (sep_length//2)
        elif block == 8:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += sep_length + sep_height + (sep_length//2)
        elif block == 9:
            charpos[1] -= sep_height + (sep_length//2)
            charpos[0] += sep_length//2
        elif block == 10:
            charpos[1] -= sep_height + (sep_length//2) + (sep_height) + (sep_length)
            charpos[0] += sep_length//2
        elif block == 11:
            charpos[1] -= sep_height + (sep_length//2) + (sep_height*2) + (sep_length*2)
            charpos[0] += sep_length//2
        elif block == 12:
            charpos[1] -= sep_height + (sep_length//2) + (sep_height*3) + (sep_length*3)
            charpos[0] += sep_length//2
        elif block == 13:
            charpos[1] -= sep_height + (sep_length//2) + (sep_height*4) + (sep_length*4)
            charpos[0] += sep_length//2
        pygame.draw.circle(screen,cyan,charpos,(sep_length//3))
        return None
    
    running = True
    block = 0
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        frame1(currentres,block)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 0<=block<=8:
                        block+=1
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 1<=block<=9:
                        block-=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 9<=block<=12:
                        block+=1
                elif events.key == pygame.K_s or events.key == pygame.K_DOWN:
                    if 10<=block<=13:
                        block-=1
                elif events.key == pygame.K_f and block == 13:
                    finishframe(currentres)
                    return "finish"
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None

def level2():
    global Scale_x,Scale_y
    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30
        charpos[1] = currentres.current_h//10
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,(sep_height*9)+(sep_length*9),sep_height)
        long2 = pygame.Rect(0,0,(sep_height*8)+(sep_length*8),sep_height)
        long1.left = currentres.current_w//30
        long1.bottom = currentres.current_h//10
        long2.left = currentres.current_w//30
        long2.bottom = (currentres.current_h//10) + sep_height + sep_length
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0] + sep_height + (sep_length//2)
        start_rect.centery = charpos[1] + (sep_length//2)
        screen.blit(Start_text,start_rect)
        pygame.draw.rect(screen,white,long1,0)
        pygame.draw.rect(screen,white,long2,0)
        sep1 = pygame.Rect(charpos[0],charpos[1],sep_height,sep_length)
        for i in range(0,9):
            pygame.draw.rect(screen,white,sep1)
            sep1.x += sep_height + sep_length
        long3 = pygame.Rect(0,0,sep_height,(sep_height*6)+(sep_length*6))
        long3.left = charpos[0]
        long3.bottom = charpos[1]
        long3.left += (sep_height*8)+(sep_length*8)
        long3.bottom += (sep_length*7) + (sep_height*6)
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(charpos[0],charpos[1],sep_height,(sep_length*7)+(sep_height*7))
        long4.bottom -= sep_height
        long4.left += (sep_length*9)+(sep_height*9)
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(charpos[0],charpos[1],sep_length,sep_height)
        sep2.bottom += sep_length
        sep2.left += (sep_height*9) + (sep_length*8)
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep2)
            sep2.bottom += sep_length+sep_height
        if block == 0:
            charpos[0] += (sep_length//2) + sep_height
            charpos[1] += (sep_length//2)
        elif block == 1:
            charpos[0] += (sep_length//2) + (sep_height*2) + (sep_length)
            charpos[1] += (sep_length//2)
        elif block == 2:
            charpos[0] += (sep_length//2) + (sep_height*3) + (sep_length*2)
            charpos[1] += (sep_length//2)
        elif block == 3:
            charpos[0] += (sep_length//2) + (sep_height*4) + (sep_length*3)
            charpos[1] += (sep_length//2)
        elif block == 4:
            charpos[0] += (sep_length//2) + (sep_height*5) + (sep_length*4)
            charpos[1] += (sep_length//2)
        elif block == 5:
            charpos[0] += (sep_length//2) + (sep_height*6) + (sep_length*5)
            charpos[1] += (sep_length//2)
        elif block == 6:
            charpos[0] += (sep_length//2) + (sep_height*7) + (sep_length*6)
            charpos[1] += (sep_length//2)
        elif block == 7:
            charpos[0] += (sep_length//2) + (sep_height*8) + (sep_length*7)
            charpos[1] += (sep_length//2)
        elif block == 8:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2)
        elif block == 9:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2) + (sep_length) + (sep_height)
        elif block == 10:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2) + (sep_length*2) + (sep_height*2)
        elif block == 11:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2) + (sep_length*3) + (sep_height*3)
        elif block == 12:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2) + (sep_length*4) + (sep_height*4)
        elif block == 13:
            charpos[0] += (sep_length//2) + (sep_height*9) + (sep_length*8)
            charpos[1] += (sep_length//2) + (sep_length*5) + (sep_height*5)
        pygame.draw.circle(screen,cyan,charpos,(sep_length//3))
        return None
    
    def frame2(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30
        charpos[1] = currentres.current_h//10
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height))
        long1.left = charpos[0]
        long1.left += (sep_height*8)+(sep_length*8)
        long1.top = 0
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
        long2.left = long1.right
        long2.left += sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.left = long1.left + sep_height
        sep1.top = sep_length
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1,0)
            sep1.top += sep_length + sep_height
        long3 = pygame.Rect(0,0,(sep_length*7)+(sep_height*7),sep_height)
        long3.right = long1.right
        long3.top = long1.bottom
        pygame.draw.rect(screen,white,long3)
        long3.top = long2.bottom
        long3.right = long2.right
        pygame.draw.rect(screen,white,long3)
        sep2.bottom = long3.top
        sep2.right = long1.right
        for i in range(0,7):
            pygame.draw.rect(screen,white,sep2)
            sep2.left -= sep_height + sep_length
        long5 = pygame.Rect(0,0,sep_height,(sep_height*5)+(sep_length*4))
        long5.right = long3.left
        long5.top = long3.top
        pygame.draw.rect(screen,white,long5)
        long6 = pygame.Rect(0,0,sep_height,(sep_height*6)+(sep_length*5))
        long6.right = long5.left - sep_length
        long6.top = long5.top - (sep_height + sep_length)
        pygame.draw.rect(screen,white,long6)
        sep1.top = long5.top
        sep1.right = long5.left
        for i in range(0,4):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length+sep_height
        charpos[0] = long1.right
        charpos[1] = long1.top
        charpos[0] += sep_length//2
        charpos[1] += sep_length//2
        if block == 15:
            charpos[1] += sep_length+sep_height
        elif block == 16:
            charpos[1] += (sep_length*2)+(sep_height*2)
        elif block == 17:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height) + (sep_length)
        elif block == 18:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*2) + (sep_length*2)
        elif block == 19:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*3) + (sep_length*3)
        elif block == 20:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*4) + (sep_length*4)
        elif block == 21:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*5) + (sep_length*5)
        elif block == 22:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*6) + (sep_length*6)
        elif block == 23:
            charpos[1] += (sep_length*2)+(sep_height*2)
            charpos[0] -= (sep_height*7) + (sep_length*7)
        elif block == 24:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_height*7) + (sep_length*7)
        elif block == 25:
            charpos[1] += (sep_length*4)+(sep_height*4)
            charpos[0] -= (sep_height*7) + (sep_length*7)
        elif block == 26:
            charpos[1] += (sep_length*5)+(sep_height*5)
            charpos[0] -= (sep_height*7) + (sep_length*7)
        elif block == 27:
            charpos[1] += (sep_length*6)+(sep_height*6)
            charpos[0] -= (sep_height*7) + (sep_length*7)
        pygame.draw.circle(screen,cyan,charpos,(sep_length//3))
        return None
    
    def frame3(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30 + (sep_length) + (sep_height*2)
        charpos[1] = currentres.current_h//10 
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
        long1.right = charpos[0]
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height))
        long2.left = long1.right + sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.left = long1.right
        sep1.top += sep_length
        charpos[1] = sep1.top - (sep_length//2)
        charpos[0] = sep1.left + (sep_length//2)
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        long3 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),sep_height)
        long3.top = long2.bottom
        long3.left = long2.left
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
        long4.left = long1.right
        long4.bottom = long1.bottom
        pygame.draw.rect(screen,white,long4)
        sep2.top = long3.bottom
        sep2.left = long3.left
        for i in range(0,8):
            pygame.draw.rect(screen,white,sep2)
            sep2.left += sep_length + sep_height
        finish_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        finish_text = finish_font.render("F",True,white)
        finish_rect = finish_text.get_rect()
        finish_rect.centerx = charpos[0] + (sep_length*7) + (sep_height*7)
        finish_rect.centery = charpos[1] + (sep_length*2) + (sep_height*2)
        screen.blit(finish_text,finish_rect)
        if block == 29:
            charpos[1] += (sep_length) + (sep_height)
        elif block == 30:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 31:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length) + (sep_height)
        elif block == 32:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 33:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 34:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 35:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 36:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 37:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*7) + (sep_height*7)
        pygame.draw.circle(screen,cyan,charpos,(sep_length//3))
        return None
    
    def finish_frame(currentres):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            charpos = [0,0]
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos[0] = currentres.current_w//30 + (sep_length) + (sep_height*2)
            charpos[1] = currentres.current_h//10 
            Scale_x = currentres.current_h/default_res[1]
            Scale_y = currentres.current_w/default_res[0]
            long1 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
            long1.right = charpos[0]
            pygame.draw.rect(screen,white,long1)
            long2 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height))
            long2.left = long1.right + sep_length
            pygame.draw.rect(screen,white,long2)
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep1.left = long1.right
            sep1.top += sep_length
            charpos[1] = sep1.top - (sep_length//2)
            charpos[0] = sep1.left + (sep_length//2)
            charpos[0] += (sep_length*7) + (sep_height*7)
            charpos[1] += (sep_length*2) + (sep_height*2)
            for i in range(0,2):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_length + sep_height
            long3 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),sep_height)
            long3.top = long2.bottom
            long3.left = long2.left
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
            long4.left = long1.right
            long4.bottom = long1.bottom
            pygame.draw.rect(screen,white,long4)
            sep2.top = long3.bottom
            sep2.left = long3.left
            for i in range(0,8):
                pygame.draw.rect(screen,white,sep2)
                sep2.left += sep_length + sep_height
            finish_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            finish_text = finish_font.render("F",True,white)
            finish_rect = finish_text.get_rect()
            finish_rect.centerx = charpos[0]
            finish_rect.centery = charpos[1]
            screen.blit(finish_text,finish_rect)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            pygame.draw.circle(screen,cyan,charpos,radius)
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.display.update()

    running = True
    block = 0
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        if 0<=block<=13:
            frame1(currentres,block)
        elif 14<=block<=27:
            frame2(currentres,block)
        elif 28<=block<=37:
            frame3(currentres,block)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 0<=block<=7 or 30<=block<=36:
                        block+=1
                    elif 17<=block<=23:
                        block-=1 
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 1<=block<=8 or 31<=block<=37:
                        block-=1
                    elif 16<=block<=22:
                        block+=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 9<=block<=16 or 24<=block<=30:
                        block-=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 8<=block<=15 or 23<=block<=29:
                        block+=1
                elif events.key == pygame.K_f and block == 37:
                    finish_frame(currentres)
                    return "finish"
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None

def level3():
    global Scale_x,Scale_y
    def finish_frame(currentres,enemy):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [0,0]
            charpos[0] = currentres.current_w//30
            charpos[1] = currentres.current_h//10
            Scale_x = currentres.current_h/default_res[1]
            Scale_y = currentres.current_w/default_res[0]
            long1 = pygame.Rect(0,0,sep_height,(sep_length*7)+(sep_height*7))
            long1.left = charpos[0] + (sep_length*6) + (sep_height*6)
            pygame.draw.rect(screen,white,long1)
            charpos[0] = long1.left - (sep_length//2)
            charpos[1] = sep_length//2
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.right = long1.left
            sep1.top = sep_length
            long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
            long2.right = long1.left-sep_length
            pygame.draw.rect(screen,white,long2)
            long3 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
            long3.left = long2.left
            long3.top = long2.bottom + (sep_height*2) + (sep_length)
            pygame.draw.rect(screen,white,long3)
            for i in range(0,6):
                pygame.draw.rect(screen,white,sep1)
                if i == 2 and not enemy[0]:
                    pygame.draw.rect(screen,red,sep1)
                sep1.top += sep_length + sep_height
            long4 = pygame.Rect(0,0,(sep_length*4)+(sep_height*5),sep_height)
            long4.right = long2.right
            long4.top = long2.bottom
            pygame.draw.rect(screen,white,long4)
            long4.top += sep_length + sep_height
            pygame.draw.rect(screen,white,long4)
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep2.bottom = long4.top
            sep2.right = long4.right
            for i in range(0,5):
                pygame.draw.rect(screen,white,sep2)
                if i==0 and enemy[0]:
                    pygame.draw.rect(screen,red,sep2)
                sep2.right -= sep_length + sep_height
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = long4.left + ((sep_length//2)+sep_height)
            start_rect.centery = long4.top - (sep_length//2)
            screen.blit(Start_text,start_rect)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] -= (sep_length*4) + (sep_height*4)
            pygame.draw.circle(screen,cyan,charpos,radius)
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.display.update()
        
    def death_ani(currentres):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [0,0]
            charpos[0] = currentres.current_w//30
            charpos[1] = currentres.current_h//10
            Scale_x = currentres.current_h/default_res[1]
            Scale_y = currentres.current_w/default_res[0]
            long1 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
            long1.left = charpos[0] + (sep_length*6) + (sep_height*6)
            pygame.draw.rect(screen,white,long1)
            charpos[0] = long1.left - (sep_length//2)
            charpos[1] = sep_length//2
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.right = long1.left
            sep1.top = sep_length
            long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
            long2.right = long1.left-sep_length
            pygame.draw.rect(screen,white,long2)
            long3 = pygame.Rect(0,0,(sep_length*5)+(sep_height*6),sep_height)
            long3.right = long2.right
            long3.top = long2.bottom
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,(sep_length*6)+(sep_height*6),sep_height)
            long4.bottom = long1.bottom
            long4.right = long1.left
            pygame.draw.rect(screen,white,long4)
            for i in range(0,3):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_length + sep_height
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep2.top = long3.bottom
            sep2.right = long3.right
            for i in range(0,6):
                pygame.draw.rect(screen,white,sep2)
                sep2.left -= sep_height + sep_length
            enemypos = [0,0]
            enemypos[0] = long3.left + sep_height + (sep_length//2)
            enemypos[1] = long3.bottom + (sep_length//2)
            pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length*5)+(sep_height*5) - (sep_length//2)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,grey,(charpos[0],charpos[1]),radius)
            pygame.display.update()
            
    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30
        charpos[1] = currentres.current_h//10
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,(sep_length*6)+(sep_height*7),sep_height)
        long1.bottom = charpos[1] + (sep_length*2) + (sep_height*2)
        long1.left = charpos[0]
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,(sep_length*5)+(sep_height*5),sep_height)
        long2.bottom = long1.bottom + sep_height + sep_length
        long2.left = long1.left
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.top = long1.bottom
        sep1.left = long1.left
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_height + sep_length
        long3 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*3)) 
        long3.left = long2.right
        long3.top = long2.top
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,sep_height,(sep_length*5)+(sep_height*3))
        long4.right = long1.right
        long4.top = long1.bottom
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.left = long3.right
        sep2.top = long3.top
        for i in range(0,4):
            pygame.draw.rect(screen,white,sep2)
            sep2.bottom += sep_length + sep_height
        charpos[0] = long1.left
        charpos[1] = long1.bottom
        charpos[0] += sep_height + (sep_length//2)
        charpos[1] += sep_length//2
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0]
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        if block == 1:
            charpos[0] += sep_height + sep_length
        elif block == 2:
            charpos[0] += (sep_height*2) + (sep_length*2)
        elif block == 3:
            charpos[0] += (sep_height*3) + (sep_length*3)
        elif block == 4:
            charpos[0] += (sep_height*4) + (sep_length*4)
        elif block == 5:
            charpos[0] += (sep_height*5) + (sep_length*5)
        elif block == 6:
            charpos[0] += (sep_height*5) + (sep_length*5)
            charpos[1] += (sep_height) + (sep_length)
        elif block == 7:
            charpos[0] += (sep_height*5) + (sep_length*5)
            charpos[1] += (sep_height*2) + (sep_length*2)
        elif block == 8:
            charpos[0] += (sep_height*5) + (sep_length*5)
            charpos[1] += (sep_height*3) + (sep_length*3)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame2(currentres,block,enemy):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30
        charpos[1] = currentres.current_h//10
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*7)+(sep_height*7))
        long1.left = charpos[0] + (sep_length*6) + (sep_height*6)
        pygame.draw.rect(screen,white,long1)
        charpos[0] = long1.left - (sep_length//2)
        charpos[1] = sep_length//2
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.right = long1.left
        sep1.top = sep_length
        long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
        long2.right = long1.left-sep_length
        pygame.draw.rect(screen,white,long2)
        long3 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
        long3.left = long2.left
        long3.top = long2.bottom + (sep_height*2) + (sep_length)
        pygame.draw.rect(screen,white,long3)
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep1)
            if i == 2 and not enemy[0]:
                pygame.draw.rect(screen,red,sep1)
            sep1.top += sep_length + sep_height
        long4 = pygame.Rect(0,0,(sep_length*4)+(sep_height*5),sep_height)
        long4.right = long2.right
        long4.top = long2.bottom
        pygame.draw.rect(screen,white,long4)
        long4.top += sep_length + sep_height
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.bottom = long4.top
        sep2.right = long4.right
        for i in range(0,5):
            pygame.draw.rect(screen,white,sep2)
            if i==0 and enemy[0]:
                pygame.draw.rect(screen,red,sep2)
            sep2.right -= sep_length + sep_height
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Sometimes, the path will be blocked"
        context2 = "This means you have to destroy"
        context3 = "an enemy to open the gate"
        context4 = "Gate is open now"
        context5 = "When you destroy and enemy"
        context6 = "The gate switchs to another"
        context7 = "position and block that path"
        if enemy[0]:
            context_text = message_font.render(context,True,white)
            context1_text = message_font.render(context2,True,white)
            context2_text = message_font.render(context3,True,white)
            context_rect = context_text.get_rect()
            context1_rect = context1_text.get_rect()
            context2_rect = context2_text.get_rect()
            context_rect.x = (currentres.current_w//10)*6
            context_rect.y = (currentres.current_h//10)*4
            context1_rect.y = context_rect.bottom 
            context2_rect.y = context1_rect.bottom
            context1_rect.x = (currentres.current_w//10)*6
            context2_rect.x = (currentres.current_w//10)*6
            screen.blit(context_text,context_rect)
            screen.blit(context1_text,context1_rect)
            screen.blit(context2_text,context2_rect)
        else:
            context_text = message_font.render(context4,True,white)
            context1_text = message_font.render(context5,True,white)
            context2_text = message_font.render(context6,True,white)
            context3_text = message_font.render(context7,True,white)
            context_rect = context_text.get_rect()
            context1_rect = context1_text.get_rect()
            context2_rect = context2_text.get_rect()
            context3_rect = context2_text.get_rect()
            context_rect.x = (currentres.current_w//10)*6
            context_rect.y = (currentres.current_h//10)*4
            context1_rect.y = context_rect.bottom 
            context2_rect.y = context1_rect.bottom
            context3_rect.y = context2_rect.bottom
            context1_rect.x = (currentres.current_w//10)*6
            context2_rect.x = (currentres.current_w//10)*6
            context3_rect.x = (currentres.current_w//10)*6
            screen.blit(context_text,context_rect)
            screen.blit(context1_text,context1_rect)
            screen.blit(context2_text,context2_rect)
            screen.blit(context3_text,context3_rect)
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = long4.left + ((sep_length//2)+sep_height)
        start_rect.centery = long4.top - (sep_length//2)
        screen.blit(Start_text,start_rect)
        if block == 10:
            charpos[1] += sep_length + sep_height
        elif block == 11:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 12:
            charpos[1] += (sep_length*3) + (sep_height*3)
        elif block == 13:
            charpos[1] += (sep_length*4) + (sep_height*4)
        elif block == 14:
            charpos[1] += (sep_length*5) + (sep_height*5)
        elif block == 15:
            charpos[1] += (sep_length*6) + (sep_height*6)
        elif block == 16:
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] -= (sep_length) + (sep_height)
        elif block == 17:
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] -= (sep_length*2) + (sep_height*2)
        elif block == 18:
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] -= (sep_length*3) + (sep_height*3)
        elif block == 19:
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] -= (sep_length*4) + (sep_height*4)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame3(currentres,block,enemy):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        charpos[0] = currentres.current_w//30
        charpos[1] = currentres.current_h//10
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
        long1.left = charpos[0] + (sep_length*6) + (sep_height*6)
        pygame.draw.rect(screen,white,long1)
        charpos[0] = long1.left - (sep_length//2)
        charpos[1] = sep_length//2
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.right = long1.left
        sep1.top = sep_length
        long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
        long2.right = long1.left-sep_length
        pygame.draw.rect(screen,white,long2)
        long3 = pygame.Rect(0,0,(sep_length*5)+(sep_height*6),sep_height)
        long3.right = long2.right
        long3.top = long2.bottom
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*6)+(sep_height*6),sep_height)
        long4.bottom = long1.bottom
        long4.right = long1.left
        pygame.draw.rect(screen,white,long4)
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.top = long3.bottom
        sep2.right = long3.right
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep2)
            sep2.left -= sep_height + sep_length
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Go near the Enemy"
        context2 = "Press 'E' to Attack"
        context3 = "Don't get too close!!"
        if enemy[0]:
            context_text = message_font.render(context,True,white)
            context1_text = message_font.render(context2,True,white)
            context2_text = message_font.render(context3,True,white)
            context_rect = context_text.get_rect()
            context1_rect = context1_text.get_rect()
            context2_rect = context2_text.get_rect()
            context_rect.x = (currentres.current_w//10)*6
            context_rect.y = (currentres.current_h//10)*4
            context1_rect.y = context_rect.bottom 
            context2_rect.y = context1_rect.bottom
            context1_rect.x = (currentres.current_w//10)*6
            context2_rect.x = (currentres.current_w//10)*6
            screen.blit(context_text,context_rect)
            screen.blit(context1_text,context1_rect)
            screen.blit(context2_text,context2_rect)
            enemypos = [0,0]
            enemypos[0] = long3.left + sep_height + (sep_length//2)
            enemypos[1] = long3.bottom + (sep_length//2)
            pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
        if block == 21:
            charpos[1] += sep_length+sep_height
        elif block == 22:
            charpos[1] += (sep_length*2)+(sep_height*2)
        elif block == 23:
            charpos[1] += (sep_length*3)+(sep_height*3)
        elif block == 24:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length)+(sep_height)
        elif block == 25:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length*2)+(sep_height*2)
        elif block == 26:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length*3)+(sep_height*3)
        elif block == 27:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length*4)+(sep_height*4)
        elif block == 28:
            charpos[1] += (sep_length*3)+(sep_height*3)
            charpos[0] -= (sep_length*5)+(sep_height*5)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    global Scale_x,Scale_y
    running = True
    block = 0
    enemy = [1]
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        if 0<=block<=8:
            frame1(currentres,block)
        elif 9<=block<=19:
            frame2(currentres,block,enemy)
        elif 20<=block:
            frame3(currentres,block,enemy)
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 0<=block<=4:
                        block+=1
                    elif block == 16:
                        block = 12
                    elif 17<=block<=19:
                        block-=1
                    elif 24<=block<=28:
                        block-=1
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 1<=block<=5:
                        block-=1
                    elif block == 12 and enemy[0] == 0:
                        block = 16
                    elif 16<=block<=18:
                        block+=1
                    elif 23<=block<=27:
                        if block == 27 and enemy[0]:
                            death_ani(currentres)
                            return "abort"
                        block+=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 6<=block<=15:
                        if block == 12 and enemy[0] == 0:
                            None
                        else:
                            block-=1
                    elif block == 20:
                        block = 15
                    elif 21<=block<=23:
                        block-=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 5<=block<=14:
                        block+=1
                    elif block == 15:
                        block = 20
                    elif 20<=block<=22:
                        block+=1
                elif events.key == pygame.K_f and block == 19:
                    finish_frame(currentres,enemy)
                    return "finish"
                elif events.key == pygame.K_e and block == 27:
                    enemy[0] = 0
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None

def level4():
    def animate(currentres,block,enemy):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [0,0]
            long1 = pygame.Rect(0,0,(sep_length*3)+(sep_height*2),(sep_height))
            long1.top = (sep_length*4) + (sep_height*3)
            pygame.draw.rect(screen,white,long1)
            long1.top += sep_length + sep_height
            pygame.draw.rect(screen,white,long1)
            sep1 = pygame.Rect(0,0,sep_height,sep_length)
            sep1.left += sep_length
            sep1.bottom = long1.top
            for i in range(0,9):
                pygame.draw.rect(screen,white,sep1)
                if i == 3 and (enemy[0] and enemy[1]):
                    pygame.draw.rect(screen,red,sep1)
                sep1.left += sep_length + sep_height
            charpos[0] = long1.left + (sep_length//2)
            charpos[1] = long1.top - (sep_length//2)
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = charpos[0] + (sep_length*8) + (sep_height*8)
            start_rect.centery = charpos[1]
            screen.blit(Start_text,start_rect)
            long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*4))
            long2.left = long1.right
            long2.bottom = long1.top - (sep_length)
            sep2 = pygame.Rect(0,0,sep_length,sep_height)
            sep2.top = long2.top
            sep2.left = long2.right
            for i in range(0,8):
                pygame.draw.rect(screen,white,sep2)
                if i == 4 and (not enemy[0] or not enemy[1]):
                    pygame.draw.rect(screen,red,sep2)
                sep2.top += sep_length + sep_height
            pygame.draw.rect(screen,white,long2)
            long2.left += sep_height+sep_length
            pygame.draw.rect(screen,white,long2)
            long2.top = long1.top
            long2.left = long1.right
            pygame.draw.rect(screen,white,long2)
            long2.left += sep_length + sep_height
            pygame.draw.rect(screen,white,long2)
            long3 = pygame.Rect(0,0,(sep_length*5)+(sep_height*5),sep_height)
            long3.left = long1.right + (sep_height*2) + sep_length
            long3.top = long1.top
            pygame.draw.rect(screen,white,long3)
            long3.top -= sep_length + sep_height
            pygame.draw.rect(screen,white,long3)
            if enemy[0]:
                enemypos = [charpos[0],charpos[1]]
                enemypos[0] += (sep_length*3) + (sep_height*3)
                enemypos[1] += (sep_length*2) + (sep_height*2)
                pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
            if enemy[1]:
                enemypos = [charpos[0],charpos[1]]
                enemypos[0] += (sep_length*3) + (sep_height*3)
                enemypos[1] -= (sep_length*3) + (sep_height*3)
                pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
            color = cyan
            if block == 21:
                charpos[0] += (sep_length*8) + (sep_height*8)
            elif block == 22:
                color = grey
                charpos[0] += (sep_length*3) + (sep_height*3)
                charpos[1] += (sep_length*2) + (sep_height*2) - (sep_length//2)
            elif block == 25:
                color = grey
                charpos[0] += (sep_length*3) + (sep_height*3)
                charpos[1] -= (sep_length*3) + (sep_height*3) - (sep_length//2)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,color,(charpos[0],charpos[1]),radius)
            pygame.display.update()
        
    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//4)*3,currentres.current_h//10]
        long1 = pygame.Rect(charpos[0],charpos[1],sep_height,(sep_length*7)+(sep_height*7))
        long1.left -= (sep_length//2) + (sep_height)
        long1.top -= (sep_length//2) + (sep_height)
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,sep_height,(sep_length*7)+(sep_height*7))
        long2.top = long1.top
        long2.left = long1.right + sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.left = long1.right
        sep1.top = long1.top
        for i in range(0,8):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0]
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        if block == 1:
            charpos[1] += sep_length + sep_height
        if block == 2:
            charpos[1] += (sep_length*2) + (sep_height*2)
        if block == 3:
            charpos[1] += (sep_length*3) + (sep_height*3)
        if block == 4:
            charpos[1] += (sep_length*4) + (sep_height*4)
        if block == 5:
            charpos[1] += (sep_length*5) + (sep_height*5)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame2(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//4)*3,currentres.current_h//10]
        long1 = pygame.Rect(charpos[0],0,sep_height,(sep_length*5)+(sep_height*5))
        long1.left -= (sep_length//2) + (sep_height)
        pygame.draw.rect(screen,white,long1)
        charpos[0] = long1.right + (sep_length//2)
        charpos[1] = sep_length//2
        long2 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*3))
        long2.left = long1.right + sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.left = long1.right
        sep1.top = sep_length
        for i in range(0,4):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        long3 = pygame.Rect(0,0,(sep_length*3)+(sep_height*2),sep_height)
        long3.top = long2.bottom
        long3.left = long2.left
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*4)+(sep_height*3),sep_height)
        long4.bottom = long1.bottom
        long4.left = long1.right
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.top = long3.bottom
        sep2.left = long3.left
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep2)
            sep2.right += sep_height + sep_length
        if block == 7:
            charpos[1] += sep_length + sep_height
        elif block == 8:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 9:
            charpos[1] += (sep_length*3) + (sep_height*3)
        elif block == 10:
            charpos[1] += (sep_length*4) + (sep_height*4)
        elif block == 11:
            charpos[1] += (sep_length*4) + (sep_height*4)
            charpos[0] += (sep_height) + (sep_length)
        elif block == 12:
            charpos[1] += (sep_length*4) + (sep_height*4)
            charpos[0] += (sep_height*2) + (sep_length*2)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame3(currentres,block,enemy):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [0,0]
        long1 = pygame.Rect(0,0,(sep_length*3)+(sep_height*2),(sep_height))
        long1.top = (sep_length*4) + (sep_height*3)
        pygame.draw.rect(screen,white,long1)
        long1.top += sep_length + sep_height
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.left += sep_length
        sep1.bottom = long1.top
        for i in range(0,9):
            pygame.draw.rect(screen,white,sep1)
            if i == 3 and (enemy[0] and enemy[1]):
                pygame.draw.rect(screen,red,sep1)
            sep1.left += sep_length + sep_height
        charpos[0] = long1.left + (sep_length//2)
        charpos[1] = long1.top - (sep_length//2)
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0] + (sep_length*8) + (sep_height*8)
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*4))
        long2.left = long1.right
        long2.bottom = long1.top - (sep_length)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.top = long2.top
        sep2.left = long2.right
        for i in range(0,8):
            pygame.draw.rect(screen,white,sep2)
            if i == 4 and (not enemy[0] or not enemy[1]):
                pygame.draw.rect(screen,red,sep2)
            sep2.top += sep_length + sep_height
        pygame.draw.rect(screen,white,long2)
        long2.left += sep_height+sep_length
        pygame.draw.rect(screen,white,long2)
        long2.top = long1.top
        long2.left = long1.right
        pygame.draw.rect(screen,white,long2)
        long2.left += sep_length + sep_height
        pygame.draw.rect(screen,white,long2)
        long3 = pygame.Rect(0,0,(sep_length*5)+(sep_height*5),sep_height)
        long3.left = long1.right + (sep_height*2) + sep_length
        long3.top = long1.top
        pygame.draw.rect(screen,white,long3)
        long3.top -= sep_length + sep_height
        pygame.draw.rect(screen,white,long3)
        if enemy[0]:
            enemypos = [charpos[0],charpos[1]]
            enemypos[0] += (sep_length*3) + (sep_height*3)
            enemypos[1] += (sep_length*2) + (sep_height*2)
            pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
        if enemy[1]:
            enemypos = [charpos[0],charpos[1]]
            enemypos[0] += (sep_length*3) + (sep_height*3)
            enemypos[1] -= (sep_length*3) + (sep_height*3)
            pygame.draw.circle(screen,red,(enemypos[0],enemypos[1]),sep_length//3)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Sometimes, your actions"
        context2 = "reflect upon your self."
        context3 = "Make deciions wisely"
        if not enemy[0]:
            context_text = message_font.render(context,True,white)
            context1_text = message_font.render(context2,True,white)
            context2_text = message_font.render(context3,True,white)
            context_rect = context_text.get_rect()
            context1_rect = context1_text.get_rect()
            context2_rect = context2_text.get_rect()
            context_rect.x = (currentres.current_w//10)*6
            context_rect.y = (currentres.current_h//10)*8
            context1_rect.y = context_rect.bottom 
            context2_rect.y = context1_rect.bottom
            context1_rect.x = (currentres.current_w//10)*6
            context2_rect.x = (currentres.current_w//10)*6
            screen.blit(context_text,context_rect)
            screen.blit(context1_text,context1_rect)
            screen.blit(context2_text,context2_rect)
        
        if block == 14:
            charpos[0] += sep_length + sep_height
        elif block == 15:
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 16:
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 17:
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 18:
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 19:
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 20:
            charpos[0] += (sep_length*7) + (sep_height*7)
        elif block == 21:
            charpos[0] += (sep_length*8) + (sep_height*8)
        elif block == 22:
            charpos[0] += (sep_length*3) + (sep_height*3)
            charpos[1] += (sep_length) + (sep_height)
        elif block == 23:
            charpos[0] += (sep_length*3) + (sep_height*3)
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 24:
            charpos[0] += (sep_length*3) + (sep_height*3)
            charpos[1] -= (sep_length) + (sep_height)
        elif block == 25:
            charpos[0] += (sep_length*3) + (sep_height*3)
            charpos[1] -= (sep_length*2) + (sep_height*2)
        elif block == 26:
            charpos[0] += (sep_length*3) + (sep_height*3)
            charpos[1] -= (sep_length*3) + (sep_height*3)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    global Scale_x,Scale_y
    running = True
    block = 0
    enemy = [1,1]
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        if 0<=block<=5:
            frame1(currentres,block)
        elif 6<=block<=12:
            frame2(currentres,block)
        elif 13<=block<=26:
            frame3(currentres,block,enemy)
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 10<=block<=20:
                        if block == 16 and (enemy[0] and enemy[1]):
                            None
                        else:
                            block+=1
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 11<=block<=21:
                        block-=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 1<=block<=10:
                        block-=1
                    elif block == 22 and (enemy[0] and enemy[1]):
                        block = 16
                    elif block == 23:
                        block = 22
                    elif block == 16:
                        block = 24
                    elif 24<=block<=25:
                        if block == 25 and enemy[1]:
                            animate(currentres,block,enemy)
                            return "abort"
                        block+=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 0<=block<=9:
                        block+=1
                    elif block == 16 and (enemy[0] and enemy[1]):
                        block = 22
                    elif block == 22:
                        if enemy[0]:
                            animate(currentres,block,enemy)
                            return "abort"
                        block = 23
                    elif block == 24:
                        block = 16
                    elif 25<=block<=26:
                        block-=1
                    None
                elif events.key == pygame.K_f and block == 21:
                    animate(currentres,block,enemy)
                    return "finish"
                elif events.key == pygame.K_e:
                    if block == 25:
                        enemy[1] = 0
                    elif block == 22:
                        enemy[0] = 0
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return None

def level5():
    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//20)*18,(currentres.current_h//8)]
        long1 = pygame.Rect(0,0,(sep_length*9)+(sep_height*10),sep_height)
        long1.top = charpos[1] - (sep_length//2) - (sep_height)
        long1.right = charpos[0] + (sep_length//2) + (sep_height)
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
        long2.right = long1.right
        long2.top = long1.bottom + sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.right = long1.right
        sep1.top = long1.bottom
        for i in range(0,9):
            pygame.draw.rect(screen,white,sep1)
            sep1.right -= sep_length + sep_height
        long3 = pygame.Rect(0,0,sep_height,(sep_length*7)+(sep_height*6))
        long3.top = long1.bottom
        long3.left = long1.left
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,sep_height,(sep_length*6)+(sep_height*6))
        long4.top = long2.top
        long4.right = long2.left
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.top = long2.top
        sep2.right = long4.left
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0]
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep2)
            sep2.top += sep_length + sep_height
        if block == 1:
            charpos[0] -= sep_length + sep_height
        elif block == 2:
            charpos[0] -= (sep_length*2) + (sep_height*2)
        elif block == 3:
            charpos[0] -= (sep_length*3) + (sep_height*3)
        elif block == 4:
            charpos[0] -= (sep_length*4) + (sep_height*4)
        elif block == 5:
            charpos[0] -= (sep_length*5) + (sep_height*5)
        elif block == 6:
            charpos[0] -= (sep_length*6) + (sep_height*6)
        elif block == 7:
            charpos[0] -= (sep_length*7) + (sep_height*7)
        elif block == 8:
            charpos[0] -= (sep_length*8) + (sep_height*8)
        elif block == 9:
            charpos[0] -= (sep_length*8) + (sep_height*8)
            charpos[1] += (sep_length) + (sep_height)
        elif block == 10:
            charpos[0] -= (sep_length*8) + (sep_height*8)
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 11:
            charpos[0] -= (sep_length*8) + (sep_height*8)
            charpos[1] += (sep_length*3) + (sep_height*3)
        elif block == 12:
            charpos[0] -= (sep_length*8) + (sep_height*8)
            charpos[1] += (sep_length*4) + (sep_height*4)
        elif block == 13:
            charpos[0] -= (sep_length*8) + (sep_height*8)
            charpos[1] += (sep_length*5) + (sep_height*5)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame2(currentres,block,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [(currentres.current_w//20)*18,(currentres.current_h//8)]
        long1 = pygame.Rect(0,0,sep_height,(sep_height*3)+(sep_length*3))
        long1.left = charpos[0] - ((sep_length*8) + (sep_height*9) + (sep_length//2))
        pygame.draw.rect(screen,white,long1)
        charpos[0] = long1.right + (sep_length//2)
        charpos[1] = sep_length//2
        long1.left += sep_height + sep_length
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.right = long1.left
        sep1.top += sep_length
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Sometimes, you need rituals"
        context2 = "to continue forward."
        context3 = "Press 'T' to teleport"
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context_rect.x = (currentres.current_w//10)*6
        context_rect.y = (currentres.current_h//10)*3
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context1_rect.x = (currentres.current_w//10)*6
        context2_rect.x = (currentres.current_w//10)*6
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        long3 = pygame.Rect(0,0,(sep_length*6)+(sep_height*7),sep_height)
        long4 = pygame.Rect(0,0,(sep_length*5)+(sep_height*5),sep_height)
        long3.left = long1.left
        long4.left = long1.left
        long3.top = long1.bottom + sep_length + sep_height
        long4.top = long3.bottom + sep_length
        pygame.draw.rect(screen,white,long3)
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.left = long3.left
        sep2.top = long3.bottom
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep2)
            sep2.left += sep_length + sep_height
        teleportor = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleportor.centerx = long1.left - (sep_length//2)
        teleportor.centery = long1.bottom - (sep_height+(sep_length//2))
        pygame.draw.rect(screen,yellow,teleportor,status)
        teleportor.centerx = long4.left + sep_height + (sep_length//2)
        teleportor.centery = long4.top - (sep_length//2)
        pygame.draw.rect(screen,yellow,teleportor,status)
        long5 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3)) 
        long5.right = long3.right
        long5.top = long3.bottom
        pygame.draw.rect(screen,white,long5)
        long6 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height*3))
        long6.left = long4.right
        long6.top = long4.top
        pygame.draw.rect(screen,white,long6)
        sep1.left = long6.right
        sep1.top = long6.top
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_height + sep_length
        if block == 15:
            charpos[1] += sep_length + sep_height
        elif block == 16:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 17:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += sep_length + sep_height
        elif block == 18:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 19:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 20:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 21:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 22:
            charpos[1] += (sep_length*4) + (sep_height*5)
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 23:
            charpos[1] += (sep_length*5) + (sep_height*6)
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 24:
            charpos[1] += (sep_length*6) + (sep_height*7)
            charpos[0] += (sep_length*6) + (sep_height*6)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame3(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//20)*18,(currentres.current_h//8)]
        charpos[0] -= (sep_height*2) + (sep_length*2)
        charpos[1] = sep_length//2
        long1 = pygame.Rect(0,0,sep_height,(sep_height)+(sep_length*2))
        long2 = pygame.Rect(0,0,sep_height,(sep_height*3)+(sep_length*3))
        long1.right = charpos[0] - (sep_length//2)
        long2.left = long1.right + sep_length
        pygame.draw.rect(screen,white,long1)
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.left = long1.right
        sep1.top = sep_length
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        long3 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),(sep_height))
        long3.top = long1.bottom
        long3.right = long1.right
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),(sep_height))
        long4.right = long2.left
        long4.bottom = long2.bottom
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.right = long3.right
        sep2.bottom = long4.top
        for i in range(0,8):
            pygame.draw.rect(screen,white,sep2)
            sep2.right -= sep_length + sep_height
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = long3.left
        start_rect.centery = long3.bottom
        start_rect.centerx += sep_height + (sep_length//2)
        start_rect.centery += (sep_length//2)
        screen.blit(Start_text,start_rect)
        if block == 26:
            charpos[1] += sep_length + sep_height
        elif block == 27:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 28:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= sep_length + sep_height
        elif block == 29:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*2) + (sep_height*2)
        elif block == 30:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*3) + (sep_height*3)
        elif block == 31:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*4) + (sep_height*4)
        elif block == 32:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*5) + (sep_height*5)
        elif block == 33:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*6) + (sep_height*6)
        elif block == 34:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*7) + (sep_height*7)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def finish_ani(currentres):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [(currentres.current_w//20)*18,(currentres.current_h//8)]
            charpos[0] -= (sep_height*2) + (sep_length*2)
            charpos[1] = sep_length//2
            long1 = pygame.Rect(0,0,sep_height,(sep_height)+(sep_length*2))
            long2 = pygame.Rect(0,0,sep_height,(sep_height*3)+(sep_length*3))
            long1.right = charpos[0] - (sep_length//2)
            long2.left = long1.right + sep_length
            pygame.draw.rect(screen,white,long1)
            pygame.draw.rect(screen,white,long2)
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.left = long1.right
            sep1.top = sep_length
            for i in range(0,3):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_length + sep_height
            long3 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),(sep_height))
            long3.top = long1.bottom
            long3.right = long1.right
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),(sep_height))
            long4.right = long2.left
            long4.bottom = long2.bottom
            pygame.draw.rect(screen,white,long4)
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep2.right = long3.right
            sep2.bottom = long4.top
            for i in range(0,8):
                pygame.draw.rect(screen,white,sep2)
                sep2.right -= sep_length + sep_height
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = long3.left
            start_rect.centery = long3.bottom
            start_rect.centerx += sep_height + (sep_length//2)
            start_rect.centery += (sep_length//2)
            screen.blit(Start_text,start_rect)
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] -= (sep_length*7) + (sep_height*7)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),radius)
            pygame.display.update()

    global Scale_x,Scale_y
    running = True
    block = 0
    counter = 0
    status = 0
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        if 0<=block<=13:
            frame1(currentres,block)
        elif 14<=block<=24:
            frame2(currentres,block,status)
        elif 25<=block:
            frame3(currentres,block)
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 1<=block<=8:
                        block-=1
                    elif 17<=block<=21:
                        block+=1
                    elif 28<=block<=34:
                        block-=1
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 0<=block<=7:
                        block+=1
                    elif 18<=block<=22:
                        block-=1
                    elif 27<=block<=33:
                        block+=1 
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 9<=block<=16:
                        block-=1
                    elif 23<=block<=27:
                        block-=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 8<=block<=15:
                        block+=1
                    elif 22<=block<=26:
                        block+=1
                elif events.key == pygame.K_f and block == 34:
                    finish_ani(currentres)
                    return "finish"
                elif events.key == pygame.K_e:
                    None
                elif events.key == pygame.K_t:
                    if block == 16:
                        block = 17
                        teleport()
                    elif block == 17:
                        block = 16
                        teleport()
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        counter+=1
        if counter >= fps*0.25:
            counter = 0
            status = not status
        pygame.display.update()
    return None

def level6():
    def finish_ani(currentres):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [(currentres.current_w//4),(currentres.current_h//2)]
            long1 = pygame.Rect(0,0,sep_height,currentres.current_h)
            long1.right = charpos[0]-(sep_length//2)
            pygame.draw.rect(screen,white,long1)
            charpos[0] = long1.right + (sep_length//2)
            charpos[1] = long1.bottom - (sep_length*3) - (sep_height*4) - (sep_length//2)
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("S",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = charpos[0]
            start_rect.centery = charpos[1]
            screen.blit(Start_text,start_rect)
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = charpos[0] + sep_height + sep_length
            start_rect.centery = charpos[1]
            screen.blit(Start_text,start_rect)
            long2 = pygame.Rect(0,0,sep_height,(sep_height*2)+(sep_length*3))
            long2.left = long1.right + sep_length
            pygame.draw.rect(screen,white,long2)
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.left = long1.right
            sep1.top = sep_length
            for i in range(0,6):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_height + sep_length
            long3 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
            long3.top = long2.bottom
            long3.left = long2.left
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,sep_height,(sep_height*3)+(sep_length*3))
            long4.left = long2.left
            long4.top = long2.bottom + (sep_height*2) + sep_length
            pygame.draw.rect(screen,white,long4)
            long5 = pygame.Rect(0,0,(sep_length*7)+(sep_height*7),sep_height)
            long5.left = long3.left
            long5.top = long3.bottom + sep_length
            pygame.draw.rect(screen,white,long5)
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep2.top = long3.bottom
            sep2.left = long3.left
            for i in range(0,9):
                pygame.draw.rect(screen,white,sep2)
                if i == 0:
                    pygame.draw.rect(screen,grey,sep2)
                sep2.left += sep_length + sep_height
            long6 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*5))
            long6.top = long3.top
            long6.left = long3.right
            pygame.draw.rect(screen,white,long6)
            long7 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
            long7.top = long5.top
            long7.left = long5.right
            pygame.draw.rect(screen,white,long7)
            sep1.left = long7.right
            sep1.top = long7.top
            for i in range(0,3):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_length + sep_height
            charpos[0] += (sep_length) + (sep_height)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),radius)
            pygame.display.update()

    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//4),(currentres.current_h//2)]
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "To make Life more easier,"
        context2 = "We made you the shortest"
        context3 = "Route to finish : )"
        context4 = "Grey means 'No Entry'"
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context3_text = message_font.render(context4,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context3_rect = context3_text.get_rect()
        context_rect.x = (currentres.current_w//10)*6
        context_rect.y = (currentres.current_h//10)*2
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context3_rect.y = context2_rect.bottom
        context1_rect.x = (currentres.current_w//10)*6
        context2_rect.x = (currentres.current_w//10)*6
        context3_rect.x = (currentres.current_w//10)*6
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        screen.blit(context3_text,context3_rect)
        long1 = pygame.Rect(0,0,sep_height,currentres.current_h)
        long1.right = charpos[0]-(sep_length//2)
        pygame.draw.rect(screen,white,long1)
        charpos[0] = long1.right + (sep_length//2)
        charpos[1] = long1.bottom - (sep_length*3) - (sep_height*4) - (sep_length//2)
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0]
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0] + sep_height + sep_length
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        long2 = pygame.Rect(0,0,sep_height,(sep_height*2)+(sep_length*3))
        long2.left = long1.right + sep_length
        pygame.draw.rect(screen,white,long2)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.left = long1.right
        sep1.top = sep_length
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_height + sep_length
        long3 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
        long3.top = long2.bottom
        long3.left = long2.left
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,sep_height,(sep_height*3)+(sep_length*3))
        long4.left = long2.left
        long4.top = long2.bottom + (sep_height*2) + sep_length
        pygame.draw.rect(screen,white,long4)
        long5 = pygame.Rect(0,0,(sep_length*7)+(sep_height*7),sep_height)
        long5.left = long3.left
        long5.top = long3.bottom + sep_length
        pygame.draw.rect(screen,white,long5)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.top = long3.bottom
        sep2.left = long3.left
        for i in range(0,9):
            pygame.draw.rect(screen,white,sep2)
            if i == 0:
                pygame.draw.rect(screen,grey,sep2)
            sep2.left += sep_length + sep_height
        long6 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*5))
        long6.top = long3.top
        long6.left = long3.right
        pygame.draw.rect(screen,white,long6)
        long7 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
        long7.top = long5.top
        long7.left = long5.right
        pygame.draw.rect(screen,white,long7)
        sep1.left = long7.right
        sep1.top = long7.top
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        if block == 1:
            charpos[1] += sep_length + sep_height
        elif block == 2:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 3:
            charpos[1] += (sep_length*3) + (sep_height*3)
        elif block == 4:
            charpos[1] -= (sep_length) + (sep_height)
        elif block == 5:
            charpos[1] -= (sep_length*2) + (sep_height*2)
        elif block == 6:
            charpos[1] -= (sep_length*3) + (sep_height*3)
        elif block == 7:
            charpos[1] += (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*8) + (sep_height*8)
        elif block == 8:
            charpos[1] += (sep_length*2) + (sep_height*2)
            charpos[0] += (sep_length*8) + (sep_height*8)
        elif block == 9:
            charpos[1] += (sep_length) + (sep_height)
            charpos[0] += (sep_length*8) + (sep_height*8)
        elif block == 10:
            charpos[0] += (sep_length*8) + (sep_height*8)
        elif block == 11:
            charpos[0] += (sep_length*7) + (sep_height*7)
        elif block == 12:
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 13:
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 14:
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 15:
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 16:
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 17:
            charpos[0] += (sep_length) + (sep_height)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def death1(currentres,status):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [(currentres.current_w//4),(sep_length//2)]
            long1 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height*2))
            long1.right = charpos[0] - (sep_length//2)
            pygame.draw.rect(screen,white,long1)
            sep1 = pygame.Rect(0,0,sep_height,sep_length)
            sep1.left = long1.right + sep_length
            pygame.draw.rect(screen,white,sep1)
            long2 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),sep_height)
            long2.top = sep1.bottom
            long2.left = sep1.left
            pygame.draw.rect(screen,white,long2)
            sep2 = pygame.Rect(0,0,sep_length,sep_height)
            sep2.left = long1.right
            sep2.top = sep_length
            pygame.draw.rect(screen,white,sep2)
            long3 = pygame.Rect(0,0,(sep_length*9)+(sep_height*9),sep_height)
            long3.left = long1.right
            long3.bottom = long1.bottom
            pygame.draw.rect(screen,white,long3)
            sep1.top = long2.bottom
            sep1.left = long2.left
            for i in range(0,8):
                if enemy[0] and i == 2:
                    pygame.draw.rect(screen,red,sep1)
                elif i == 5:
                    pygame.draw.rect(screen,grey,sep1)
                else:
                    pygame.draw.rect(screen,white,sep1)
                sep1.left += sep_length + sep_height
            sep1.bottom = long2.top
            sep1.right = long2.right
            pygame.draw.rect(screen,white,sep1)
            long4 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height))
            long4.right = long3.right
            long4.bottom = long3.top
            pygame.draw.rect(screen,white,long4)
            sep2.left = long2.right
            sep2.top = long2.top
            pygame.draw.rect(screen,white,sep2)
            teleportor = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
            teleportor.centerx = charpos[0] + ((sep_height*6) + (sep_length*6))
            teleportor.centery = charpos[1] + (sep_height + sep_length)
            pygame.draw.rect(screen,yellow,teleportor,status)
            enemypos = [charpos[0]+ (sep_height*3) + (sep_length*3),charpos[1] + sep_length + sep_height]
            pygame.draw.circle(screen,red,enemypos,sep_length//3)
            charpos[0] += (sep_height*3) + (sep_length*3) - (sep_length//2)
            charpos[1] += sep_height + sep_length
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,grey,(charpos[0],charpos[1]),radius)
            pygame.display.update()

    def death2(currentres,status):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            charpos = [(currentres.current_w//4),currentres.current_h - 1 - (sep_length//2)]
            long1 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
            long1.right = charpos[0] - (sep_length//2)
            long1.bottom = currentres.current_h-1
            pygame.draw.rect(screen,white,long1)
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.left = long1.right
            sep1.top = charpos[1] - ((sep_length//2) + sep_height)
            for i in range(0,3):
                pygame.draw.rect(screen,white,sep1)
                sep1.top -= sep_length + sep_height
            long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
            long2.left = long1.right + sep_length
            long2.bottom = currentres.current_h -1
            pygame.draw.rect(screen,white,long2)
            long3 = pygame.Rect(0,0,(sep_length*9)+(sep_height*9),sep_height)
            long3.left = long1.right
            long3.top = long1.top
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
            long4.left = long2.right
            long4.top = long2.top
            pygame.draw.rect(screen,white,long4)
            sep2= pygame.Rect(0,0,sep_height,sep_length)
            sep2.bottom = long2.top
            sep2.left = long2.left
            teleportor = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
            teleportor.centerx = charpos[0] + (sep_length*8) + (sep_height*8)
            teleportor.centery = charpos[1] - (sep_length*3) - (sep_height*3)
            pygame.draw.rect(screen,yellow,teleportor,status)    
            for i in range(0,9):
                if enemy[1] and i==5:
                    pygame.draw.rect(screen,red,sep2)
                else:    
                    pygame.draw.rect(screen,white,sep2)
                sep2.left += sep_length + sep_height
            enemypos = (charpos[0] + (sep_length*3) + (sep_height*3),charpos[1] - (sep_length*3) - (sep_height*3))
            pygame.draw.circle(screen,red,enemypos,(sep_length//3))
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*3) + (sep_height*3) - (sep_length//2)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,grey,(charpos[0],charpos[1]),radius)
            pygame.display.update()

    def frame2(currentres,block,status,enemy):
        global Scale_x,Scale_y
        status = int(status)
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//4),(sep_length//2)]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height*2))
        long1.right = charpos[0] - (sep_length//2)
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.left = long1.right + sep_length
        pygame.draw.rect(screen,white,sep1)
        long2 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),sep_height)
        long2.top = sep1.bottom
        long2.left = sep1.left
        pygame.draw.rect(screen,white,long2)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.left = long1.right
        sep2.top = sep_length
        pygame.draw.rect(screen,white,sep2)
        long3 = pygame.Rect(0,0,(sep_length*9)+(sep_height*9),sep_height)
        long3.left = long1.right
        long3.bottom = long1.bottom
        pygame.draw.rect(screen,white,long3)
        sep1.top = long2.bottom
        sep1.left = long2.left
        for i in range(0,8):
            if enemy[0] and i == 2:
                pygame.draw.rect(screen,red,sep1)
            elif i == 5:
                pygame.draw.rect(screen,grey,sep1)
            else:
                pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        sep1.bottom = long2.top
        sep1.right = long2.right
        pygame.draw.rect(screen,white,sep1)
        long4 = pygame.Rect(0,0,sep_height,(sep_length*2)+(sep_height))
        long4.right = long3.right
        long4.bottom = long3.top
        pygame.draw.rect(screen,white,long4)
        sep2.left = long2.right
        sep2.top = long2.top
        pygame.draw.rect(screen,white,sep2)
        teleportor = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleportor.centerx = charpos[0] + ((sep_height*6) + (sep_length*6))
        teleportor.centery = charpos[1] + (sep_height + sep_length)
        pygame.draw.rect(screen,yellow,teleportor,status)
        if enemy[1]:
            enemypos = [charpos[0]+ (sep_height*3) + (sep_length*3),charpos[1] + sep_length + sep_height]
            pygame.draw.circle(screen,red,enemypos,sep_length//3)
        if block == 19:
            charpos[1] += sep_height + sep_length
        elif block == 20:
            charpos[1] += sep_height + sep_length
            charpos[0] += sep_height + sep_length
        elif block == 21:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*2) + (sep_length*2)
        elif block == 22:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*3) + (sep_length*3)
        elif block == 23:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*4) + (sep_length*4)
        elif block == 24:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*5) + (sep_length*5)
        elif block == 25:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*6) + (sep_length*6)
        elif block == 26:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*7) + (sep_length*7)
        elif block == 27:
            charpos[1] += sep_height + sep_length
            charpos[0] += (sep_height*8) + (sep_length*8)
        elif block == 28:
            charpos[0] += (sep_height*8) + (sep_length*8)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),sep_length//3)
        return None
    
    def frame3(currentres,block,status,enemy):
        global Scale_x,Scale_y
        status = int(status)
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [(currentres.current_w//4),currentres.current_h - 1 - (sep_length//2)]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
        long1.right = charpos[0] - (sep_length//2)
        long1.bottom = currentres.current_h-1
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.left = long1.right
        sep1.top = charpos[1] - ((sep_length//2) + sep_height)
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.top -= sep_length + sep_height
        long2 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*3))
        long2.left = long1.right + sep_length
        long2.bottom = currentres.current_h -1
        pygame.draw.rect(screen,white,long2)
        long3 = pygame.Rect(0,0,(sep_length*9)+(sep_height*9),sep_height)
        long3.left = long1.right
        long3.top = long1.top
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*8)+(sep_height*8),sep_height)
        long4.left = long2.right
        long4.top = long2.top
        pygame.draw.rect(screen,white,long4)
        sep2= pygame.Rect(0,0,sep_height,sep_length)
        sep2.bottom = long2.top
        sep2.left = long2.left
        teleportor = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleportor.centerx = charpos[0] + (sep_length*8) + (sep_height*8)
        teleportor.centery = charpos[1] - (sep_length*3) - (sep_height*3)
        pygame.draw.rect(screen,yellow,teleportor,status)    
        for i in range(0,9):
            if enemy[1] and i==5:
                pygame.draw.rect(screen,red,sep2)
            else:    
                pygame.draw.rect(screen,white,sep2)
            sep2.left += sep_length + sep_height
        if enemy[0]:
            enemypos = (charpos[0] + (sep_length*3) + (sep_height*3),charpos[1] - (sep_length*3) - (sep_height*3))
            pygame.draw.circle(screen,red,enemypos,(sep_length//3))
        if block == 30:
            charpos[1] -= sep_length + sep_height
        elif block == 31:
            charpos[1] -= (sep_length*2) + (sep_height*2)
        elif block == 32:
            charpos[1] -= (sep_length*3) + (sep_height*3)
        elif block == 33:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += sep_length + sep_height
        elif block == 34:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 35:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 36:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 37:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 38:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 39:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*7) + (sep_height*7)
        elif block == 40:
            charpos[1] -= (sep_length*3) + (sep_height*3)
            charpos[0] += (sep_length*8) + (sep_height*8)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    global Scale_x,Scale_y
    running = True
    block = 0
    counter = 0
    status = 0
    enemy = [1,1]
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        if 0<=block<=17:
            frame1(currentres,block)  
        elif 18<=block<=28:
            frame2(currentres,block,status,enemy)
        elif 29<=block:
            frame3(currentres,block,status,enemy)
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 32<=block<=39:
                        if enemy[0] and block == 34:
                            death2(currentres,status)
                            return "abort"
                        elif block == 37 and enemy[1]:
                            None
                        else:
                            block+=1
                    elif 19<=block<=23:
                        if block == 21 and enemy[0]:
                            None
                        elif block == 21 and enemy[1]:
                            death1(currentres,status)
                            return "abort"
                        else:
                            block+=1
                    elif 25<=block<=26:
                        block+=1
                    elif 11<=block<=17:
                        block-=1
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 33<=block<=40:
                        block-=1
                    elif 20<=block<=24:
                        block-=1
                    elif 26<=block<=27:
                        block-=1
                    elif 10<=block<=16:
                        block+=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 1<=block<=3:
                        block-=1
                    elif block == 0:
                        block = 4
                    elif 4<=block<=6:
                        if block == 6:
                            block = 29
                        else:
                            block+=1
                    elif block == 18:
                        block = 3
                    elif block == 19:
                        block = 18
                    elif 27<=block<=28:
                        if block == 28:
                            block=7
                        else:
                            block+=1
                    elif 7<=block<=9:
                        block+=1
                    elif 29<=block<=31:
                        block+=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 0<=block<=2:
                        block +=1
                    elif 4<=block<=6:
                        if block == 4:
                            block=0
                        else:
                            block-=1
                    elif block == 3:
                        block = 18
                    elif block == 18:
                        block = 19
                    elif block == 28:
                        block = 27
                    elif 7<=block<=10:
                        if block == 7:
                            block = 28
                        else:
                            block-=1
                    elif block == 29:
                        block = 6
                    elif 30<=block<=32:
                        block-=1
                elif events.key == pygame.K_f:
                    if block == 17:
                        finish_ani(currentres)
                        return "finish"
                elif events.key == pygame.K_e:
                    if block == 21 and not enemy[0] and enemy[1]:
                        enemy[1] = 0
                    elif block == 34 and enemy[0]:
                        enemy[0] = 0
                elif events.key == pygame.K_t:
                    if block == 25:
                        teleport()
                        block = 40
                    elif block == 40:
                        teleport()
                        block = 25
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        counter+=1
        if counter >= fps*0.25:
            counter = 0
            status = not status
        pygame.display.update()
    return None

def level7():
    def frame1(currentres,block):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        charpos = [currentres.current_w//8,currentres.current_h//4]
        long1 = pygame.Rect(0,0,(sep_length*8)+(sep_height*9),sep_height)
        long1.left = charpos[0] - (sep_length//2) - sep_height
        long1.bottom = charpos[1] - (sep_length//2)
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("S",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0]
        start_rect.centery = charpos[1]
        screen.blit(Start_text,start_rect)
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_height,sep_length)
        sep1.top = long1.bottom
        sep1.left = long1.left
        for i in range(0,8):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        long2 = pygame.Rect(0,0,(sep_length*7)+(sep_height*8),sep_height)
        long2.left = long1.left
        long2.top = long1.bottom + sep_length
        pygame.draw.rect(screen,white,long2)
        long3 = pygame.Rect(0,0,(sep_height),(sep_height*4)+(sep_length*5))
        long3.right = long2.right
        long3.top = long2.bottom
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_height),(sep_height*4)+(sep_length*6))
        long4.top = long1.bottom
        long4.right= long1.right
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.right = long4.left
        sep2.top = long2.top
        for i in range(0,5):
            pygame.draw.rect(screen,white,sep2)
            sep2.top += sep_length + sep_height
        if block == 1:
            charpos[0] += sep_length + sep_height
        elif block == 2:
            charpos[0] += (sep_length*2) + (sep_height*2)
        elif block == 3:
            charpos[0] += (sep_length*3) + (sep_height*3)
        elif block == 4:
            charpos[0] += (sep_length*4) + (sep_height*4)
        elif block == 5:
            charpos[0] += (sep_length*5) + (sep_height*5)
        elif block == 6:
            charpos[0] += (sep_length*6) + (sep_height*6)
        elif block == 7:
            charpos[0] += (sep_length*7) + (sep_height*7)
        elif block == 8:
            charpos[0] += (sep_length*7) + (sep_height*7)
            charpos[1] += sep_height + sep_length
        elif block == 9:
            charpos[0] += (sep_length*7) + (sep_height*7)
            charpos[1] += (sep_height*2) + (sep_length*2)
        elif block == 10:
            charpos[0] += (sep_length*7) + (sep_height*7)
            charpos[1] += (sep_height*3) + (sep_length*3)
        elif block == 11:
            charpos[0] += (sep_length*7) + (sep_height*7)
            charpos[1] += (sep_height*4) + (sep_length*4)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    def trap1(currentres,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//2,currentres.current_h//2]
        teleport = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleport.center = (charpos[0],charpos[1])
        pygame.draw.rect(screen,red,teleport,status)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "You took the worst possible ending!!"
        context2 = "Don't be angry for it :)"
        context3 = "You may be lucky if you"
        context4 = "don't reach here in one try."
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context3_text = message_font.render(context4,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context3_rect = context3_text.get_rect()
        context_rect.x = (currentres.current_w//10)
        context_rect.y = (currentres.current_h//10)*4
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context3_rect.y = context2_rect.bottom
        context1_rect.x = (currentres.current_w//10)
        context2_rect.x = (currentres.current_w//10)
        context3_rect.x = (currentres.current_w//10)
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        screen.blit(context3_text,context3_rect)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    def trap2(currentres,block,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//2,currentres.current_h//2]
        teleport = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleport.center = (charpos[0],charpos[1])
        pygame.draw.rect(screen,red,teleport,status)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Now now...."
        context2 = "Don't be angry for it again :)"
        context3 = "Failure is the key to success"
        context4 = "Don't lose your hope player!!"
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context3_text = message_font.render(context4,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context3_rect = context3_text.get_rect()
        context_rect.x = (currentres.current_w//10)
        context_rect.y = (currentres.current_h//10)*4
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context3_rect.y = context2_rect.bottom
        context1_rect.x = (currentres.current_w//10)
        context2_rect.x = (currentres.current_w//10)
        context3_rect.x = (currentres.current_w//10)
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        screen.blit(context3_text,context3_rect)
        long1 = pygame.Rect(0,0,(sep_length*2)+(sep_height*3),sep_height)
        sep1 = pygame.Rect(0,0,(sep_height),sep_length)
        long1.left = charpos[0] - (sep_length//2) - sep_height
        long1.bottom = charpos[1] - (sep_length//2)
        pygame.draw.rect(screen,white,long1)
        long1.top += sep_height + sep_length
        pygame.draw.rect(screen,white,long1)
        sep1.bottom = long1.top
        sep1.left = long1.left
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        if block == 98:
            charpos[0] += sep_height + sep_length
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    def trap3(currentres,block,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//2,currentres.current_h//2]
        teleport = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleport.center = (charpos[0],charpos[1])
        pygame.draw.rect(screen,red,teleport,status)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Think out of the block"
        context_text = message_font.render(context,True,white)
        context_rect = context_text.get_rect()
        context_rect.x = (currentres.current_w//10)
        context_rect.y = (currentres.current_h//10)*4
        screen.blit(context_text,context_rect)
        long1 = pygame.Rect(0,0,(sep_length*3)+(sep_height*4),sep_height)
        sep1 = pygame.Rect(0,0,(sep_height),sep_length)
        long1.left = charpos[0] - (sep_length//2) - sep_height
        long1.bottom = charpos[1] - (sep_length//2)
        pygame.draw.rect(screen,white,long1)
        sep2 = pygame.Rect(0,0,sep_length,sep_height)
        sep2.top = long1.bottom + sep_length
        sep2.left = long1.left + (sep_height*2)+(sep_length)
        pygame.draw.rect(screen,white,sep2)
        sep2.top += sep_length + (sep_height)
        pygame.draw.rect(screen,white,sep2)
        long3 = pygame.Rect(0,0,sep_height,(sep_length*3)+(sep_height*2))
        long3.left = long1.left
        long3.top = long1.bottom
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,sep_height,(sep_length)+(sep_height*2))
        long4.top = long1.bottom + sep_length
        long4.left = long1.left + sep_length + sep_height
        pygame.draw.rect(screen,white,long4)
        sep2.right = long4.left
        sep2.top = long4.top
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep2)
            sep2.top += sep_length + sep_height
        long4.left += (sep_length) + (sep_height)
        pygame.draw.rect(screen,white,long4)
        sep2.left = long4.right
        sep2.top = long4.top
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep2)
            sep2.top += sep_length + sep_height
        long3.left += (sep_height*3) + (sep_length*3)
        pygame.draw.rect(screen,white,long3)
        sep1.top = long1.bottom
        sep1.left = long1.left + sep_length + sep_height
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        long1.top += (sep_height*3) + (sep_length*3)
        pygame.draw.rect(screen,white,long1)
        sep1.bottom = long1.top
        sep1.left = long1.left + sep_length + sep_height
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        blockrec = pygame.Rect(0,0,sep_length,sep_length)
        blockrec.center = (charpos[0]+sep_height+sep_length,charpos[1]+sep_height+sep_length)
        pygame.draw.rect(screen,white,blockrec)
        if block == 81:
            charpos[0] += sep_height + sep_length
        elif block == 82:
            charpos[0] += (sep_height*2) + (sep_length*2)
        elif block == 83:
            charpos[0] += (sep_height*2) + (sep_length*2)
            charpos[1] += sep_height + sep_length
        elif block == 84:
            charpos[0] += (sep_height*2) + (sep_length*2)
            charpos[1] += (sep_height*2) + (sep_length*2)
        elif block == 85:
            charpos[0] += (sep_height) + (sep_length)
            charpos[1] += (sep_height*2) + (sep_length*2)
        elif block == 86:
            charpos[1] += (sep_height*2) + (sep_length*2)
        elif block == 87:
            charpos[1] += (sep_height) + (sep_length)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    def trap4(currentres,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//2,currentres.current_h//2]
        teleport = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        teleport.center = (charpos[0],charpos[1])
        pygame.draw.rect(screen,red,teleport,status)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "You are an idiot!!"
        context2 = "Are you the person who"
        context3 = "forget your goal after seeing"
        context4 = "a hole??"
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context3_text = message_font.render(context4,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context3_rect = context3_text.get_rect()
        context_rect.x = (currentres.current_w//10)
        context_rect.y = (currentres.current_h//10)*4
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context3_rect.y = context2_rect.bottom
        context1_rect.x = (currentres.current_w//10)
        context2_rect.x = (currentres.current_w//10)
        context3_rect.x = (currentres.current_w//10)
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        screen.blit(context3_text,context3_rect)
        long1 = pygame.Rect(0,0,(sep_length)+(sep_height*2),sep_height)
        sep1 = pygame.Rect(0,0,(sep_height),sep_length)
        long1.left = charpos[0] - (sep_length//2) - sep_height
        long1.bottom = charpos[1] - (sep_length//2)
        pygame.draw.rect(screen,white,long1)
        long1.top += sep_height + sep_length
        pygame.draw.rect(screen,white,long1)
        sep1.bottom = long1.top
        sep1.left = long1.left
        for i in range(0,2):
            pygame.draw.rect(screen,white,sep1)
            sep1.left += sep_length + sep_height
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    
    def frame2(currentres,block,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//8 + ((sep_length*7) + (sep_height*7)),sep_length//2]
        long1 = pygame.Rect(0,0,sep_height,(sep_length*6)+(sep_height*6))
        long1.right = charpos[0] - (sep_length//2)
        long1.top = 0
        pygame.draw.rect(screen,white,long1)
        long1.right += sep_length + sep_height
        pygame.draw.rect(screen,white,long1)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.right = long1.left
        sep1.top = sep_length
        for i in range(0,6):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_length + sep_height
        tele1 = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        tele1.centerx = charpos[0]
        tele1.centery = charpos[1] + (sep_length*2) + (sep_height*2)
        pygame.draw.rect(screen,red,tele1,status)
        tele1.centery = charpos[1] + (sep_length*3) + (sep_height*3)
        pygame.draw.rect(screen,red,tele1,status)
        tele1.centery = charpos[1] + (sep_length*4) + (sep_height*4)
        pygame.draw.rect(screen,red,tele1,status)
        tele1.centery = charpos[1] + (sep_length*5) + (sep_height*5)
        pygame.draw.rect(screen,red,tele1,status)
        message_font = pygame.font.SysFont("Times New Roman",int(35*avg([Scale_x,Scale_y])),italic=True)
        context = "Red ritual platforms can be used"
        context2 = "only once. Also, there are"
        context3 = "chances that it could lead"
        context4 = "to traps. Choose Wisely"
        context_text = message_font.render(context,True,white)
        context1_text = message_font.render(context2,True,white)
        context2_text = message_font.render(context3,True,white)
        context3_text = message_font.render(context4,True,white)
        context_rect = context_text.get_rect()
        context1_rect = context1_text.get_rect()
        context2_rect = context2_text.get_rect()
        context3_rect = context3_text.get_rect()
        context_rect.x = (currentres.current_w//10)*2
        context_rect.y = (currentres.current_h//10)*4
        context1_rect.y = context_rect.bottom 
        context2_rect.y = context1_rect.bottom
        context3_rect.y = context2_rect.bottom
        context1_rect.x = (currentres.current_w//10)*2
        context2_rect.x = (currentres.current_w//10)*2
        context3_rect.x = (currentres.current_w//10)*2
        screen.blit(context_text,context_rect)
        screen.blit(context1_text,context1_rect)
        screen.blit(context2_text,context2_rect)
        screen.blit(context3_text,context3_rect)
        if block == 13:
            charpos[1] += sep_length + sep_height
        if block == 14:
            charpos[1] += (sep_length*2) + (sep_height*2)
        if block == 15:
            charpos[1] += (sep_length*3) + (sep_height*3)
        if block == 16:
            charpos[1] += (sep_length*4) + (sep_height*4)
        if block == 17:
            charpos[1] += (sep_length*5) + (sep_height*5)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None
    
    def finish_ani(currentres,status):
        counter = 0
        while True:
            screen.fill(black)
            Program_clock.tick(fps)
            global Scale_x,Scale_y
            sep_length = currentres.current_w//15
            sep_height = currentres.current_h//40
            status = int(status)
            charpos = [currentres.current_w//6 ,sep_length//2]
            Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
            Start_text = Start_font.render("F",True,white)
            start_rect = Start_text.get_rect()
            start_rect.centerx = charpos[0] + (sep_length*2) + (sep_height*2)
            start_rect.centery = charpos[1] + (sep_length*4) + (sep_height*4)
            screen.blit(Start_text,start_rect)
            long1 = pygame.Rect(0,0,sep_height,(sep_length*5)+(sep_height*6))
            long1.right = charpos[0] - (sep_length//2)
            long1.top = charpos[1] - (sep_length//2) - sep_height
            pygame.draw.rect(screen,white,long1)
            long2 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
            long2.left = long1.right + sep_length
            long2.top = long1.top
            pygame.draw.rect(screen,white,long2)
            tele1 = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
            tele1.centerx = charpos[0]
            tele1.centery = charpos[1]
            pygame.draw.rect(screen,red,tele1,status)
            tele1.centery += (sep_length*4) + (sep_height*4)
            pygame.draw.rect(screen,red,tele1,status)
            sep1 = pygame.Rect(0,0,sep_length,sep_height)
            sep1.top = long1.top
            sep1.left = long1.right
            for i in range(0,5):
                pygame.draw.rect(screen,white,sep1)
                sep1.top += sep_height + sep_length
            long3 = pygame.Rect(0,0,(sep_length*3)+(sep_height*3),sep_height)
            long3.bottom = long1.bottom
            long3.left = long1.right
            pygame.draw.rect(screen,white,long3)
            long4 = pygame.Rect(0,0,(sep_length*2)+(sep_height*3),(sep_height))
            long4.top = long2.bottom
            long4.left = long2.left
            pygame.draw.rect(screen,white,long4)
            sep2 = pygame.Rect(0,0,sep_height,sep_length)
            sep2.top = long4.bottom
            sep2.left = long4.left
            for i in range(0,3):
                pygame.draw.rect(screen,white,sep2)
                sep2.left += sep_length + sep_height
            charpos[1] += (sep_length*4) + (sep_height*4)
            charpos[0] += (sep_length*2) + (sep_height*2)
            radius = (sep_length//3)
            reducefactor = radius/(fps*1.5)
            radius = radius - (reducefactor*counter)
            if counter>=fps*3 or radius<=0:
                return None
            render_fps(Program_clock.get_fps())
            mousepos = pygame.mouse.get_pos()
            draw_pointer(mousepos)
            counter+=1
            pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),radius)
            pygame.display.update()

    def frame3(currentres,block,status):
        global Scale_x,Scale_y
        sep_length = currentres.current_w//15
        sep_height = currentres.current_h//40
        status = int(status)
        charpos = [currentres.current_w//6 ,sep_length//2]
        Start_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        Start_text = Start_font.render("F",True,white)
        start_rect = Start_text.get_rect()
        start_rect.centerx = charpos[0] + (sep_length*2) + (sep_height*2)
        start_rect.centery = charpos[1] + (sep_length*4) + (sep_height*4)
        screen.blit(Start_text,start_rect)
        long1 = pygame.Rect(0,0,sep_height,(sep_length*5)+(sep_height*6))
        long1.right = charpos[0] - (sep_length//2)
        long1.top = charpos[1] - (sep_length//2) - sep_height
        pygame.draw.rect(screen,white,long1)
        long2 = pygame.Rect(0,0,sep_height,(sep_length*4)+(sep_height*4))
        long2.left = long1.right + sep_length
        long2.top = long1.top
        pygame.draw.rect(screen,white,long2)
        tele1 = pygame.Rect(0,0,(sep_length//6)*5,(sep_length//6)*5)
        tele1.centerx = charpos[0]
        tele1.centery = charpos[1]
        pygame.draw.rect(screen,red,tele1,status)
        tele1.centery += (sep_length*4) + (sep_height*4)
        pygame.draw.rect(screen,red,tele1,status)
        sep1 = pygame.Rect(0,0,sep_length,sep_height)
        sep1.top = long1.top
        sep1.left = long1.right
        for i in range(0,5):
            pygame.draw.rect(screen,white,sep1)
            sep1.top += sep_height + sep_length
        long3 = pygame.Rect(0,0,(sep_length*3)+(sep_height*3),sep_height)
        long3.bottom = long1.bottom
        long3.left = long1.right
        pygame.draw.rect(screen,white,long3)
        long4 = pygame.Rect(0,0,(sep_length*2)+(sep_height*3),(sep_height))
        long4.top = long2.bottom
        long4.left = long2.left
        pygame.draw.rect(screen,white,long4)
        sep2 = pygame.Rect(0,0,sep_height,sep_length)
        sep2.top = long4.bottom
        sep2.left = long4.left
        for i in range(0,3):
            pygame.draw.rect(screen,white,sep2)
            sep2.left += sep_length + sep_height
        if block == 19:
            charpos[1] += sep_length + sep_height
        elif block == 20:
            charpos[1] += (sep_length*2) + (sep_height*2)
        elif block == 21:
            charpos[1] += (sep_length*3) + (sep_height*3)
        elif block == 22:
            charpos[1] += (sep_length*4) + (sep_height*4)
        elif block == 23:
            charpos[1] += (sep_length*4) + (sep_height*4)
            charpos[0] += sep_length + sep_height
        elif block == 24:
            charpos[1] += (sep_length*4) + (sep_height*4)
            charpos[0] += (sep_length*2) + (sep_height*2)
        pygame.draw.circle(screen,cyan,(charpos[0],charpos[1]),(sep_length//3))
        return None

    global Scale_x,Scale_y
    running = True
    block = 0
    counter = 0
    status = 0
    while running:
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        screen.fill(black)
        Program_clock.tick(fps)
        mousepos = pygame.mouse.get_pos()
        if 0<=block<=11:
            frame1(currentres,block)
        elif 12<=block<=17:
            frame2(currentres,block,status)
        elif block == 99:
            trap1(currentres,status)
        elif 97<=block<=98:
            trap2(currentres,block,status)
        elif block == 100:
            trap4(currentres,status)
        elif 80<=block<=87:
            trap3(currentres,block,status)
        elif 18<=block<=24:
            frame3(currentres,block,status)
        pause_button = pygame.Rect(0,0,currentres.current_w//30,currentres.current_h//20)
        pause_button.center = (currentres.current_w//2,(currentres.current_h//50)*2)
        pygame.draw.rect(screen,orange,pause_button,0)
        line1 = pygame.Rect(0,0,currentres.current_h//70,currentres.current_h//25)
        line1.center = pause_button.center
        line1.centerx -= currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        line1.center = pause_button.center
        line1.centerx += currentres.current_h//90
        pygame.draw.rect(screen,green,line1,0)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_F11:
                    fullscreen_function()
                elif events.key == pygame.K_ESCAPE:
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
                elif events.key == pygame.K_d or events.key == pygame.K_RIGHT:
                    if 0<=block<=6:
                        block+=1
                    elif block == 97:
                        block = 98
                    elif 80<=block<=81:
                        block+=1
                    elif 85<=block<=86:
                        block-=1
                    elif 22<=block<=23:
                        block+=1
                elif events.key == pygame.K_a or events.key == pygame.K_LEFT:
                    if 1<=block<=7:
                        block-=1
                    elif block == 98:
                        block = 97
                    elif 81<=block<=82:
                        block-=1
                    elif 84<=block<=85:
                        block+=1
                    elif 23<=block<=24:
                        block-=1
                elif events.key == pygame.K_w or events.key == pygame.K_UP:
                    if 8<=block<=17:
                        block-=1
                    elif 83<=block<=84:
                        block-=1
                    elif 86<=block<=87:
                        if block == 87:
                            block = 80
                        else:
                            block+=1
                    elif 19<=block<=22:
                        block-=1
                elif events.key ==pygame.K_s or events.key == pygame.K_DOWN:
                    if 7<=block<=16:
                        block+=1
                    elif 82<=block<=83:
                        block+=1
                    elif block == 80:
                        block = 87
                    elif 86<=block<=87:
                        block-=1
                    elif 18<=block<=21:
                        block+=1
                elif events.key == pygame.K_f and block == 24:
                    finish_ani(currentres,status)
                    return "finish"
                elif events.key == pygame.K_t:
                    if block == 17:
                        teleport()
                        block = 99
                    elif block == 14:
                        teleport()
                        block = 97
                    elif block == 15:
                        teleport()
                        block = 80
                    elif block == 16:
                        teleport()
                        block = 18
                    elif block == 22:
                        teleport()
                        block = 100
                elif events.key == pygame.K_q:
                    quit_game()
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if is_pause_button():
                    result = pause_game()
                    if result == "restart":
                        return "restart"
                    elif result == "abort":
                        return "abort"
        def is_pause_button():
            if (pause_button.left <= mousepos[0] <= pause_button.right) and (pause_button.top <= mousepos[1] <= pause_button.bottom):
                return True
            return False
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        counter+=1
        if counter >= fps*0.25:
            counter = 0
            status = not status
        pygame.display.update()
    return None

def load_level(level):
    while True:
        Loading_Screen("Loading the Arena (Level-"+str(level)+")")
        result = None
        if level == 1:
            result = level1()
        elif level == 2:
            result = level2()
        elif level == 3:
            result = level3()
        elif level == 4:
            result = level4()
        elif level == 5:
            result = level5()
        elif level == 6:
            result = level6()
        elif level == 7:
            result = level7()
        else:
            break
        if result == "abort":
            a = level_end("Level Failed")
            if a == "restart":
                continue
            else:
                break
        elif result == "restart":
            continue
        elif result == "finish":
            a = level_end("Level Completed")
            if a == "restart":
                continue
            elif a == "next":
                if 1<=level<=6:
                    level+=1
                    continue
                else:
                    break
            else:
                break
    return None

def main():
    global Scale_x,Scale_y
    running = True
    while running:
        screen.fill(black)
        Program_clock.tick(fps)
        currentres = pygame.display.Info()
        Scale_x = currentres.current_h/default_res[1]
        Scale_y = currentres.current_w/default_res[0]
        Global_font = pygame.font.SysFont("Times New Roman",int(60*avg([Scale_x,Scale_y])))
        textfield = Global_font.render("Maze Trace",True,white)
        textrec = textfield.get_rect()
        textrec.center = (currentres.current_w//2,currentres.current_h//5)
        screen.blit(textfield,textrec)

        #Buttons
        mousepos = pygame.mouse.get_pos()
        button_length = (currentres.current_w//10)*2
        button_width = currentres.current_h//20
        menu_button = pygame.Rect(0,0,(currentres.current_w//10)*2,(currentres.current_h//20))
        Menu_font = pygame.font.SysFont("Times New Roman",int(30*avg([Scale_x,Scale_y])))
        play_field = Menu_font.render("Play Game",True,white)
        credits_field = Menu_font.render("Credits",True,white)
        options_field = Menu_font.render("Options",True,white)
        fullscreen_field = Menu_font.render("Change Screen",True,white)
        quit_field = Menu_font.render("Quit Game",True,white)
        play_rect = play_field.get_rect()
        credits_rect = credits_field.get_rect()
        options_rect = options_field.get_rect()
        fullscreen_rect = fullscreen_field.get_rect()
        quit_rect = quit_field.get_rect()
        play_rect.center = ((currentres.current_w//2),(currentres.current_h//10)*4)
        screen.blit(play_field,play_rect)
        credits_rect.center = ((currentres.current_w//2),(currentres.current_h//10)*5)
        screen.blit(credits_field,credits_rect)
        options_rect.center = ((currentres.current_w//2),(currentres.current_h//10)*6)
        screen.blit(options_field,options_rect)
        fullscreen_rect.center = ((currentres.current_w//2),(currentres.current_h//10)*7)
        screen.blit(fullscreen_field,fullscreen_rect)
        quit_rect.center = ((currentres.current_w//2),(currentres.current_h//10)*8)
        screen.blit(quit_field,quit_rect)
        for events in pygame.event.get():
            if events.type == pygame.KEYDOWN:
                if events.key == pygame.K_q:
                    running = False
                elif events.key == pygame.K_F11:
                    fullscreen_function()
            elif events.type == pygame.QUIT:
                running = False
            elif events.type == pygame.MOUSEBUTTONDOWN:
                if events.button == 1:
                    if is_play_button():
                        LevelSelctor()
                    elif is_quit_button():
                        quit_game()
                    elif is_full_button():
                        fullscreen_function()
                    elif is_credit_button():
                        None
                    elif is_option_button():
                        Options_Menu()
        def is_play_button():
            if (play_rect.centerx-(button_length//2) <= mousepos[0] <= play_rect.centerx+(button_length//2)) and ((play_rect.centery - (button_width//2)) <= mousepos[1] <= (play_rect.centery + (button_width//2))):
                return True
            return False
        def is_credit_button():
            if (credits_rect.centerx-(button_length//2) <= mousepos[0] <= credits_rect.centerx+(button_length//2)) and ((credits_rect.centery - (button_width//2)) <= mousepos[1] <= (credits_rect.centery + (button_width//2))):
                return True
            return False
        def is_quit_button():
            if (quit_rect.centerx-(button_length//2) <= mousepos[0] <= quit_rect.centerx+(button_length//2)) and ((quit_rect.centery - (button_width//2)) <= mousepos[1] <= (quit_rect.centery + (button_width//2))):
                return True
            return False
        def is_option_button():
            if (options_rect.centerx-(button_length//2) <= mousepos[0] <= options_rect.centerx+(button_length//2)) and ((options_rect.centery - (button_width//2)) <= mousepos[1] <= (options_rect.centery + (button_width//2))):
                return True
            return False
        def is_full_button():
            if (fullscreen_rect.centerx-(button_length//2) <= mousepos[0] <= fullscreen_rect.centerx+(button_length//2)) and ((fullscreen_rect.centery - (button_width//2)) <= mousepos[1] <= (fullscreen_rect.centery + (button_width//2))):
                return True
            return False
        if is_play_button():
            menu_button.center = play_rect.center
            temp = pygame.draw.rect(screen,pink,menu_button,0)
            screen.blit(play_field,play_rect)
        if is_credit_button():
            menu_button.center = credits_rect.center
            temp = pygame.draw.rect(screen,green,menu_button,0)
            screen.blit(credits_field,credits_rect)
        if is_full_button():
            menu_button.center = fullscreen_rect.center
            temp = pygame.draw.rect(screen,yellow,menu_button,0)
            screen.blit(fullscreen_field,fullscreen_rect)
        if is_quit_button():
            menu_button.center = quit_rect.center
            temp = pygame.draw.rect(screen,red,menu_button,0)
            screen.blit(quit_field,quit_rect)
        if is_option_button():
            menu_button.center = options_rect.center
            temp = pygame.draw.rect(screen,cyan,menu_button,0)
            screen.blit(options_field,options_rect)
        draw_pointer(mousepos)
        render_fps(Program_clock.get_fps())
        pygame.display.update()
    return

Loading_Screen("Loading Maze Trace...")
main()
pygame.quit()
exit()
