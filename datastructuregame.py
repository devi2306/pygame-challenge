import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🌟 Data Structure Master - Interactive Learning Game 🌟")

# Fonts
title_font = pygame.font.SysFont("Arial", 48, bold=True)
subtitle_font = pygame.font.SysFont("Arial", 32, bold=True)
menu_font = pygame.font.SysFont("Arial", 28)
small_font = pygame.font.SysFont("Arial", 20)
tiny_font = pygame.font.SysFont("Arial", 16)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)                       
DARK_BROWN = (101, 67, 33)
BROWN = (139, 69, 19)
DARK_BLUE = (25, 35, 75)
LIGHT_BLUE = (100, 150, 255)
GREEN = (50, 200, 50)
RED = (220, 50, 50)
ORANGE = (255, 150, 50)
PURPLE = (180, 80, 220)
YELLOW = (255, 220, 50)
GRAY = (100, 100, 100)
LIGHT_GRAY = (220, 220, 220)
SKY_BLUE = (135, 206, 235)
BEIGE_BG = [(245, 245, 220), (220, 210, 200)]
BLUE = (0,0,255)   # 🔥 add this

# Game states
STATE_TITLE = "title"
STATE_OVERVIEW = "overview"
STATE_MENU = "menu"
STATE_TUTORIAL = "tutorial"
STATE_STACK = "stack"
STATE_QUEUE = "queue"
STATE_LINKEDLIST = "linkedlist"
STATE_BST = "bst"

state = STATE_TITLE
options = ["Stack", "Queue", "Linked List", "Binary Search Tree", "Reset Progress"]
selected_option = 0
score = 0
completion = {"stack": 0, "queue": 0, "linkedlist": 0, "bst": 0}
message = ""
message_timer = 0

# Levels tracking
level_unlocked = {"stack": 1, "queue": 1, "linkedlist": 1, "bst": 1}
current_level = 1

# Challenge system (new)
challenge = None          # current challenge dict
challenge_progress = {}   # progress counters for active challenge
challenge_active = False

# Overview text
overview_text = [
    "Welcome to Data Structure Master!",
    "Learn Stack, Queue, Linked List and BST interactively.",
    "Perform operations and master concepts.",
    "Tutorial slides guide you step-by-step.",
    "Complete levels to unlock advanced challenges.",
    "Score points by performing correct operations.",
    "Have fun while learning and competing!"
]

# Tutorial slides (unchanged)
tutorial_slides = {
    "stack":[
        [
            "Stack is a linear data structure.",
            "Follows Last In First Out (LIFO) principle.",
            "Operations: Push adds, Pop removes elements.",
            "Top element is accessed first.",
            "Used in function calls and undo mechanisms."
        ],
        [
            "Push operation adds element at the top.",
            "Pop operation removes the top element.",
            "Cannot remove element from empty stack.",
            "Stack size can be fixed or dynamic.",
            "Implementable via arrays or linked lists."
        ],
        [
            "Stacks are used in expression evaluation.",
            "Useful in reversing sequences.",
            "Helps in recursion management.",
            "Memory allocation in compilers.",
            "Backtracking algorithms use stacks."
        ]
    ],
    "queue":[
        [
            "Queue is a linear data structure.",
            "Follows First In First Out (FIFO) principle.",
            "Enqueue adds element at the rear.",
            "Dequeue removes element from front.",
            "Used in scheduling and buffering."
        ],
        [
            "Front and rear pointers manage queue ends.",
            "Queue size may be fixed or dynamic.",
            "Cannot dequeue from empty queue.",
            "Circular queue optimizes space.",
            "Used in CPU task scheduling."
        ],
        [
            "Queues are used in printer jobs.",
            "Help manage asynchronous data flow.",
            "Important in network packet handling.",
            "Breadth-First Search uses queues.",
            "Event-driven systems rely on queues."
        ]
    ],
    "linkedlist":[
        [
            "Linked List is a collection of nodes.",
            "Each node has data and next pointer.",
            "Can grow dynamically without size limit.",
            "Head points to the first node.",
            "Efficient insertions and deletions."
        ],
        [
            "Insertions can be at head, tail or middle.",
            "Deletions require updating pointers.",
            "Traversal is needed to access elements.",
            "No contiguous memory requirement.",
            "Variants: singly, doubly, circular lists."
        ],
        [
            "Used in dynamic memory allocation.",
            "Implement stacks and queues efficiently.",
            "Useful in polynomial manipulations.",
            "Supports flexible data storage.",
            "Can implement adjacency lists for graphs."
        ]
    ],
    "bst":[
        [
            "Binary Search Tree stores sorted data.",
            "Left child < parent < right child.",
            "Search, Insert, Delete are efficient.",
            "Helps in faster lookup operations.",
            "Tree height affects performance."
        ],
        [
            "Insertion keeps BST property intact.",
            "Searching follows left/right path.",
            "Deletion has 3 cases: leaf, one child, two children.",
            "Used in database indexing.",
            "Supports ordered traversal."
        ],
        [
            "Inorder traversal returns sorted data.",
            "BST helps in implementing sets and maps.",
            "Balance is crucial for performance.",
            "AVL/Red-Black trees maintain balance.",
            "Applications: file systems, priority queues."
        ]
    ]
}

# Data Structures
stack, stack_size = [], 6
queue, queue_size = [], 6
linked_list = []
bst = []

# Progress tracking (unchanged)
stack_progress = {"pushes":0,"pops":0}
queue_progress = {"enqueues":0,"dequeues":0}
ll_progress = {"adds":0,"deletes":0}
bst_progress = {"inserts":0,"searches":0}

last_bst_search_val=None
last_bst_search_found=False

clock = pygame.time.Clock()

# Stars background
stars=[]
for _ in range(100):
    stars.append([random.randint(0,WIDTH),random.randint(0,HEIGHT),random.randint(1,3)])

def draw_stars():
    for star in stars:
        star[1]+=0.5
        if star[1]>HEIGHT:
            star[0]=random.randint(0,WIDTH)
            star[1]=0
            star[2]=random.randint(1,3)
        pygame.draw.circle(screen,WHITE,(int(star[0]),int(star[1])),star[2])

def draw_gradient_background():
    for y in range(HEIGHT):
        ratio=y/HEIGHT
        r=int(BEIGE_BG[0][0]*(1-ratio)+BEIGE_BG[1][0]*ratio)
        g=int(BEIGE_BG[0][1]*(1-ratio)+BEIGE_BG[1][1]*ratio)
        b=int(BEIGE_BG[0][2]*(1-ratio)+BEIGE_BG[1][2]*ratio)
        pygame.draw.line(screen,(r,g,b),(0,y),(WIDTH,y))

def draw_text_center(text,font,color,y):
    surf=font.render(text,True,color)
    screen.blit(surf,(WIDTH//2 - surf.get_width()//2,y))

def draw_score():
    surf=small_font.render(f"Score: {score}",True,DARK_BROWN)
    screen.blit(surf,(WIDTH-150,20))

def draw_completion_badges():
    x,y=20,20
    for ds,comp in completion.items():
        color=GREEN if comp==100 else YELLOW if comp>=50 else RED
        pygame.draw.circle(screen,color,(x,y+20),15)
        text=tiny_font.render(ds.upper()[0],True,BLACK)
        screen.blit(text,(x-text.get_width()//2,y+20-text.get_height()//2))
        x+=40

# ---------------- Stack Drawing ----------------
def draw_stack():
    pygame.draw.rect(screen,LIGHT_GRAY,(WIDTH//2-60,220,120,350),0,5)
    pygame.draw.rect(screen,GRAY,(WIDTH//2-60,220,120,350),2,5)
    base_y=550
    for i,val in enumerate(stack):
        y_pos=base_y - i*50
        color=[min(c+i*15,255) for c in LIGHT_BLUE]
        pygame.draw.rect(screen,color,(WIDTH//2-50,y_pos-40,100,40),0,5)
        pygame.draw.rect(screen,DARK_BLUE,(WIDTH//2-50,y_pos-40,100,40),2,5)
        text=subtitle_font.render(str(val),True,WHITE)
        screen.blit(text,(WIDTH//2-text.get_width()//2,y_pos-35))
        idx_text=tiny_font.render(str(i),True,BLACK)
        screen.blit(idx_text,(WIDTH//2+60,y_pos-35))
    for i in range(len(stack),stack_size):
        y_pos=base_y - i*50
        pygame.draw.rect(screen,GRAY,(WIDTH//2-50,y_pos-40,100,40),2,5)
        idx_text=tiny_font.render(str(i),True,BLACK)
        screen.blit(idx_text,(WIDTH//2+60,y_pos-35))

# ---------------- Queue Drawing ----------------
def draw_queue():
    x_start,y=200,HEIGHT//2
    for i in range(queue_size):
        rect=pygame.Rect(x_start+i*90,y,80,60)
        pygame.draw.rect(screen,LIGHT_GRAY if i>=len(queue) else LIGHT_BLUE,rect,0,5)
        pygame.draw.rect(screen,GRAY,rect,2,5)
        if i<len(queue):
            text=subtitle_font.render(str(queue[i]),True,WHITE)
            screen.blit(text,(rect.centerx - text.get_width()//2,rect.centery - text.get_height()//2))
        idx_text=tiny_font.render(str(i),True,BLACK)
        screen.blit(idx_text,(rect.x+90,rect.y+10))

# ---------------- Linked List Drawing ----------------
def draw_linkedlist():
    x,y=150,HEIGHT//2
    for i,val in enumerate(linked_list):
        pygame.draw.rect(screen,ORANGE,(x,y,80,40),0,5)
        pygame.draw.rect(screen,RED,(x,y,80,40),2,5)
        text=subtitle_font.render(str(val),True,WHITE)
        screen.blit(text,(x+40-text.get_width()//2,y+20-text.get_height()//2))
        pygame.draw.polygon(screen,WHITE,[(x+80,y+20),(x+100,y+10),(x+100,y+30)])
        idx_text=tiny_font.render(str(i),True,BLACK)
        screen.blit(idx_text,(x+90,y))
        x+=120

# ---------------- BST Drawing ----------------
def draw_bst_node(x,y,val,highlight=False):
    color=(255,255,100) if highlight else PURPLE
    pygame.draw.circle(screen,color,(x,y),25)
    pygame.draw.circle(screen,WHITE,(x,y),25,2)
    text_color=BLACK if highlight else WHITE
    text=small_font.render(str(val),True,text_color)
    screen.blit(text,(x-text.get_width()//2,y-text.get_height()//2))

def draw_bst_tree(tree,x,y,dx,highlight_val=None):
    if not tree: return
    val,left,right=tree
    if left:
        pygame.draw.line(screen,WHITE,(x,y),(x-dx,y+80),2)
        draw_bst_tree(left,x-dx,y+80,dx//2,highlight_val)
    if right:
        pygame.draw.line(screen,WHITE,(x,y),(x+dx,y+80),2)
        draw_bst_tree(right,x+dx,y+80,dx//2,highlight_val)
    draw_bst_node(x,y,val,highlight=(val==highlight_val))

# ---------------- Challenge helpers (NEW) ----------------
def generate_challenge_for(ds):
    """
    Returns a challenge dict for the given ds:
    { 'type': 'push_count'/'pop_count'/...,
      'desc': text,
      'target': number or value,
      'progress': initial progress dict (keys depend on type)
    }
    """
    if ds == "stack":
        # require X pushes and Y pops in any order (simple)
        push_target = random.randint(3,5)
        pop_target = random.randint(2,4)
        return {
            "type":"stack_pushpop",
            "desc": f"Perform {push_target} pushes and {pop_target} pops (use UP/DOWN).",
            "target":{"pushes":push_target,"pops":pop_target},
            "progress":{"pushes":0,"pops":0}
        }
    if ds == "queue":
        enq = random.randint(3,5)
        deq = random.randint(2,4)
        return {
            "type":"queue_enqdeq",
            "desc": f"Enqueue {enq} items and Dequeue {deq} items (use RIGHT/LEFT).",
            "target":{"enqueues":enq,"dequeues":deq},
            "progress":{"enqueues":0,"dequeues":0}
        }
    if ds == "linkedlist":
        adds = random.randint(3,5)
        deletes = random.randint(2,4)
        return {
            "type":"ll_adddel",
            "desc": f"Add {adds} nodes and Delete {deletes} nodes (use '+' and '-').",
            "target":{"adds":adds,"deletes":deletes},
            "progress":{"adds":0,"deletes":0}
        }
    if ds == "bst":
        inserts = random.randint(3,5)
        # require also to search for one of the inserted values
        return {
            "type":"bst_insert_search",
            "desc": f"Insert {inserts} nodes (UP). After that, search for one random inserted value (DOWN).",
            "target": {"inserts":inserts,"search_done":1},
            "progress":{"inserts":0,"search_done":0},
            "inserted_values": []  # to store values that must be searched
        }
    return None

def start_challenge(ds):
    global challenge, challenge_active, challenge_progress
    challenge = generate_challenge_for(ds)
    challenge_active = bool(challenge)
    challenge_progress = challenge["progress"].copy() if challenge else {}

def check_challenge_complete(ds):
    """
    Check current challenge dict if completed. If yes, mark completion and give reward.
    """
    global challenge, challenge_active, message, message_timer, score, completion
    if not challenge:
        return False
    t = challenge["target"]
    p = challenge["progress"]
    typ = challenge["type"]
    completed = False
    if typ == "stack_pushpop":
        if p["pushes"] >= t["pushes"] and p["pops"] >= t["pops"]:
            completed = True
    elif typ == "queue_enqdeq":
        if p["enqueues"] >= t["enqueues"] and p["dequeues"] >= t["dequeues"]:
            completed = True
    elif typ == "ll_adddel":
        if p["adds"] >= t["adds"] and p["deletes"] >= t["deletes"]:
            completed = True
    elif typ == "bst_insert_search":
        if p["inserts"] >= t["inserts"] and p["search_done"] >= t["search_done"]:
            completed = True

    if completed:
        # reward and mark
        message = "Level Complete! ★"
        message_timer = 180
        score += 10
        # set completion percent heuristically
        if ds == "stack": completion["stack"] = min(100, completion["stack"]+33)
        if ds == "queue": completion["queue"] = min(100, completion["queue"]+33)
        if ds == "linkedlist": completion["linkedlist"] = min(100, completion["linkedlist"]+33)
        if ds == "bst": completion["bst"] = min(100, completion["bst"]+33)
        # stop challenge and auto-generate next when re-entered
        challenge = None
        challenge_active = False
        return True
    return False

# ---------------- Data Structure Handlers (modified to update challenge progress) ----------------
def handle_stack_input(event):
    global stack, stack_progress, score, message, message_timer, challenge
    if event.key==pygame.K_UP and len(stack)<stack_size:
        val=random.randint(10,99)
        stack.append(val)
        stack_progress["pushes"]+=1
        score+=2
        message=f"Pushed {val} ✓"
        # update challenge
        if challenge and challenge["type"]=="stack_pushpop":
            challenge["progress"]["pushes"] += 1
    elif event.key==pygame.K_DOWN:
        if stack:
            val=stack.pop()
            stack_progress["pops"]+=1
            score+=2
            message=f"Popped {val} ✓"
            if challenge and challenge["type"]=="stack_pushpop":
                # don't allow pops to go negative in progress
                challenge["progress"]["pops"] += 1
        else:
            message="Stack Empty ✗"
            score=max(0,score-1)
    message_timer=120
    if stack_progress["pushes"]>=5 and stack_progress["pops"]>=5:
        completion["stack"]=100
        message="Stack Mastered! ★"
        message_timer=180
    # check challenge
    if challenge:
        check_challenge_complete("stack")

def handle_queue_input(event):
    global queue, queue_progress, score, message, message_timer, challenge
    if event.key==pygame.K_RIGHT and len(queue)<queue_size:
        val=random.randint(10,99)
        queue.append(val)
        queue_progress["enqueues"]+=1
        score+=2
        message=f"Enqueued {val} ✓"
        if challenge and challenge["type"]=="queue_enqdeq":
            challenge["progress"]["enqueues"] += 1
    elif event.key==pygame.K_LEFT:
        if queue:
            val=queue.pop(0)
            queue_progress["dequeues"]+=1
            score+=2
            message=f"Dequeued {val} ✓"
            if challenge and challenge["type"]=="queue_enqdeq":
                challenge["progress"]["dequeues"] += 1
        else:
            message="Queue Empty ✗"
            score=max(0,score-1)
    message_timer=120
    if queue_progress["enqueues"]>=5 and queue_progress["dequeues"]>=5:
        completion["queue"]=100
        message="Queue Mastered! ★"
        message_timer=180
    # check challenge
    if challenge:
        check_challenge_complete("queue")

def handle_linkedlist_input(event):
    global linked_list, ll_progress, score, message, message_timer, challenge
    if event.unicode=="+":
        val=random.randint(10,99)
        linked_list.append(val)
        ll_progress["adds"]+=1
        score+=2
        message=f"Added {val} ✓"
        if challenge and challenge["type"]=="ll_adddel":
            challenge["progress"]["adds"] += 1
    elif event.unicode=="-":
        if linked_list:
            val=linked_list.pop()
            ll_progress["deletes"]+=1
            score+=2
            message=f"Deleted {val} ✓"
            if challenge and challenge["type"]=="ll_adddel":
                challenge["progress"]["deletes"] += 1
        else:
            message="List Empty ✗"
            score=max(0,score-1)
    message_timer=120
    if ll_progress["adds"]>=5 and ll_progress["deletes"]>=5:
        completion["linkedlist"]=100
        message="Linked List Mastered! ★"
        message_timer=180
    # check challenge
    if challenge:
        check_challenge_complete("linkedlist")

def bst_insert(tree,val):
    if not tree: return [val,None,None]
    if val<tree[0]: tree[1]=bst_insert(tree[1],val)
    else: tree[2]=bst_insert(tree[2],val)
    return tree

def bst_search(tree,val):
    if not tree: return False
    if tree[0]==val: return True
    if val<tree[0]: return bst_search(tree[1],val)
    return bst_search(tree[2],val)

def handle_bst_input(event):
    global bst, bst_progress, score, message, message_timer,last_bst_search_val,last_bst_search_found, challenge
    if event.key==pygame.K_UP:
        val=random.randint(10,99)
        bst=bst_insert(bst,val)
        bst_progress["inserts"]+=1
        score+=2
        message=f"Inserted {val} ✓"
        last_bst_search_val=None
        # if there's an active bst challenge, record inserted values
        if challenge and challenge["type"]=="bst_insert_search":
            challenge.setdefault("inserted_values",[]).append(val)
            challenge["progress"]["inserts"] += 1
    elif event.key==pygame.K_DOWN:
        if bst:
            # pick a random number to search (for challenge we search a random inserted value 50% of time else a random)
            if challenge and challenge["type"]=="bst_insert_search" and challenge.get("inserted_values"):
                # 60% chance to search for one of the inserted values to satisfy challenge
                if random.random() < 0.6:
                    val = random.choice(challenge["inserted_values"])
                else:
                    val = random.randint(10,99)
            else:
                val=random.randint(10,99)
            found=bst_search(bst,val)
            bst_progress["searches"]+=1
            score+=2 if found else -1
            message=f"Search {val}: {'Found ✓' if found else 'Not Found ✗'}"
            last_bst_search_val=val
            last_bst_search_found=found
            if challenge and challenge["type"]=="bst_insert_search":
                # if we searched for one of the inserted values and found it, mark search_done
                if found and val in challenge.get("inserted_values",[]):
                    challenge["progress"]["search_done"] = min(challenge["progress"].get("search_done",0)+1, challenge["target"].get("search_done",1))
        else:
            message="Tree Empty ✗"
            score=max(0,score-1)
            last_bst_search_val=None
    message_timer=120
    if bst_progress["inserts"]>=5 and bst_progress["searches"]>=5:
        completion["bst"]=100
        message="BST Mastered! ★"
        message_timer=180
    # check challenge
    if challenge:
        check_challenge_complete("bst")

# ---------------- Main Loop ----------------
running=True
ds_name=""
slide_index=0
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.KEYDOWN:
            if state==STATE_TITLE and event.key==pygame.K_RETURN:
                state=STATE_OVERVIEW
            elif state==STATE_OVERVIEW and event.key==pygame.K_RETURN:
                state=STATE_MENU
            elif state==STATE_MENU:
                if event.key==pygame.K_DOWN:
                    selected_option=(selected_option+1)%len(options)
                elif event.key==pygame.K_UP:
                    selected_option=(selected_option-1)%len(options)
                elif event.key==pygame.K_RETURN:
                    choice=options[selected_option]
                    if choice=="Reset Progress":
                        score=0
                        completion={"stack":0,"queue":0,"linkedlist":0,"bst":0}
                        stack.clear()
                        queue.clear()
                        linked_list.clear()
                        bst.clear()
                        stack_progress={"pushes":0,"pops":0}
                        queue_progress={"enqueues":0,"dequeues":0}
                        ll_progress={"adds":0,"deletes":0}
                        bst_progress={"inserts":0,"searches":0}
                        message="Progress Reset!"
                        message_timer=180
                    else:
                        ds_name=choice.lower().replace(" ","")
                        # Fix: map Binary Search Tree to "bst"
                        if ds_name=="binarysearchtree":
                            ds_name="bst"
                        slide_index=0
                        state=STATE_TUTORIAL
            elif state==STATE_TUTORIAL:
                if event.key==pygame.K_RETURN:
                    slide_index+=1
                    if slide_index>=len(tutorial_slides[ds_name]):
                        current_level=1
                        # When entering the DS proper, start a challenge for it
                        start_challenge(ds_name)
                        state=ds_name
            elif state==STATE_STACK:
                handle_stack_input(event)
            elif state==STATE_QUEUE:
                handle_queue_input(event)
            elif state==STATE_LINKEDLIST:
                handle_linkedlist_input(event)
            elif state==STATE_BST:
                handle_bst_input(event)
            if event.key==pygame.K_ESCAPE:
                state=STATE_MENU

    # --- Drawing ---
    draw_gradient_background()
    draw_stars()

    if state==STATE_TITLE:
        draw_text_center("🌟 Data Structure Master 🌟",title_font,SKY_BLUE,200)
        draw_text_center("Interactive Learning Game",subtitle_font,WHITE,280)
        draw_text_center("Press ENTER to Start",subtitle_font,GREEN,400)

    elif state==STATE_OVERVIEW:
        draw_text_center("Game Overview",title_font,BROWN,80)
        y=160
        for line in overview_text:
            draw_text_center(line,menu_font,BLACK,y)
            y+=50
        draw_text_center("Press ENTER to Continue",subtitle_font,BLUE,600)

    elif state==STATE_MENU:
        draw_text_center("Choose a Data Structure",title_font,DARK_BROWN,80)
        y=180
        for i,opt in enumerate(options):
            color=GREEN if i==selected_option else BLACK
            draw_text_center(opt,menu_font,color,y)
            y+=50

    elif state==STATE_TUTORIAL:
        slide=tutorial_slides[ds_name][slide_index]
        draw_text_center(f"{ds_name.upper()} Tutorial",title_font,DARK_BROWN,60)
        y=180
        for line in slide:
            draw_text_center(line,menu_font,BLACK,y)
            y+=50
        draw_text_center("Press ENTER to continue",small_font,GRAY,600)

    elif state==STATE_STACK:
        draw_text_center("Stack Operations",title_font,DARK_BROWN,60)
        draw_stack()
        instr=["UP Arrow: Push","DOWN Arrow: Pop","ESC: Menu"]
        for i,line in enumerate(instr):
            text=small_font.render(line,True,BLACK)
            screen.blit(text,(50,550+i*30))
        # challenge display
        if challenge_active and challenge:
            draw_text_center("Challenge:",small_font,BROWN,120)
            draw_text_center(challenge["desc"],menu_font,BLACK,150)
            # show progress
            prog = challenge["progress"]
            tgt = challenge["target"]
            ptext = f"Progress - Pushes: {prog.get('pushes',0)}/{tgt.get('pushes',0)}  Pops: {prog.get('pops',0)}/{tgt.get('pops',0)}"
            draw_text_center(ptext,tiny_font,BLACK,520)

    elif state==STATE_QUEUE:
        draw_text_center("Queue Operations",title_font,DARK_BROWN,60)
        draw_queue()
        instr=["RIGHT Arrow: Enqueue","LEFT Arrow: Dequeue","ESC: Menu"]
        for i,line in enumerate(instr):
            text=small_font.render(line,True,BLACK)
            screen.blit(text,(50,550+i*30))
        # challenge display
        if challenge_active and challenge:
            draw_text_center("Challenge:",small_font,BROWN,120)
            draw_text_center(challenge["desc"],menu_font,BLACK,150)
            prog = challenge["progress"]
            tgt = challenge["target"]
            ptext = f"Progress - Enq: {prog.get('enqueues',0)}/{tgt.get('enqueues',0)}  Deq: {prog.get('dequeues',0)}/{tgt.get('dequeues',0)}"
            draw_text_center(ptext,tiny_font,BLACK,520)

    elif state==STATE_LINKEDLIST:
        draw_text_center("Linked List Operations",title_font,DARK_BROWN,60)
        draw_linkedlist()
        instr=["+ : Add Node","- : Delete Node","ESC: Menu"]
        for i,line in enumerate(instr):
            text=small_font.render(line,True,BLACK)
            screen.blit(text,(50,550+i*30))
        # challenge display
        if challenge_active and challenge:
            draw_text_center("Challenge:",small_font,BROWN,120)
            draw_text_center(challenge["desc"],menu_font,BLACK,150)
            prog = challenge["progress"]
            tgt = challenge["target"]
            ptext = f"Progress - Adds: {prog.get('adds',0)}/{tgt.get('adds',0)}  Deletes: {prog.get('deletes',0)}/{tgt.get('deletes',0)}"
            draw_text_center(ptext,tiny_font,BLACK,520)

    elif state==STATE_BST:
        draw_text_center("Binary Search Tree Operations",title_font,DARK_BROWN,60)
        if bst:
            draw_bst_tree(bst,WIDTH//2,180,200,last_bst_search_val if last_bst_search_found else None)
        else:
            draw_text_center("Tree is empty",subtitle_font,GRAY,250)
        instr=["UP Arrow: Insert","DOWN Arrow: Search Random","ESC: Menu"]
        for i,line in enumerate(instr):
            text=small_font.render(line,True,BLACK)
            screen.blit(text,(50,550+i*30))
        # challenge display
        if challenge_active and challenge:
            draw_text_center("Challenge:",small_font,BROWN,120)
            draw_text_center(challenge["desc"],menu_font,BLACK,150)
            prog = challenge["progress"]
            tgt = challenge["target"]
            # For bst, show inserted count and whether search_done is done
            ptext = f"Progress - Inserts: {prog.get('inserts',0)}/{tgt.get('inserts',0)}  SearchDone: {prog.get('search_done',0)}/{tgt.get('search_done',0)}"
            draw_text_center(ptext,tiny_font,BLACK,520)

    draw_score()
    draw_completion_badges()
    if message and message_timer>0:
        surf=subtitle_font.render(message,True,BLACK)
        screen.blit(surf,(WIDTH//2 - surf.get_width()//2,HEIGHT-60))
        message_timer-=1

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
