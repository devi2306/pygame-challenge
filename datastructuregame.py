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
code_font = pygame.font.SysFont("Consolas", 22)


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
BLUE = (0, 0, 255)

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

# Levels tracking (1..3)
ds_levels = {"stack": 1, "queue": 1, "linkedlist": 1, "bst": 1}

current_level = 1

# Challenge system
challenge = None
challenge_progress = {}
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

# Tutorial slides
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

# Progress tracking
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

# ---------------- Drawing Helpers ----------------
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

def draw_text_wrapped(surface, text, font, color, rect):
    words = text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] < rect.width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)

    y = rect.top
    for line in lines:
        line_surface = font.render(line, True, color)
        surface.blit(line_surface, (rect.centerx - line_surface.get_width() // 2, y))
        y += font.get_linesize()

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
        screen.blit(idx_text,(rect.x+35,rect.y-20))


# ---------------- Linked List Drawing ----------------
def draw_linkedlist():
    x,y=150,HEIGHT//2
    for i,val in enumerate(linked_list):
        pygame.draw.rect(screen,ORANGE,(x,y,80,40),0,5)
        pygame.draw.rect(screen,DARK_BROWN,(x,y,80,40),2,5)
        text=subtitle_font.render(str(val),True,WHITE)
        screen.blit(text,(x+40-text.get_width()//2,y+20-text.get_height()//2))
        
        if i < len(linked_list) - 1:
            pygame.draw.line(screen, DARK_BROWN, (x + 80, y + 20), (x + 120, y + 20), 3)
            pygame.draw.polygon(screen,DARK_BROWN,[(x+120,y+20),(x+110,y+15),(x+110,y+25)])
            
        idx_text=tiny_font.render(str(i),True,BLACK)
        screen.blit(idx_text,(x+35,y-20))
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

# ---------------- Challenge helpers ----------------
def generate_challenge_for(ds):
    if ds == "stack":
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
        return {
            "type":"bst_insert_search",
            "desc": f"Insert {inserts} nodes (UP). After that, search for one random inserted value (DOWN).",
            "target": {"inserts":inserts,"search_done":1},
            "progress":{"inserts":0,"search_done":0},
            "inserted_values": []
        }
    return None

def start_challenge(ds):
    global challenge, challenge_active, challenge_progress
    challenge = generate_challenge_for(ds)
    challenge_active = bool(challenge)
    challenge_progress = challenge["progress"].copy() if challenge else {}

def check_challenge_complete(ds):
    global challenge, challenge_active, message, message_timer, score, completion, ds_levels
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
        message = "Level 1 Complete! Quiz unlocked (Level 2). ★"
        message_timer = 240
        score += 10
        completion[ds] = min(100, completion.get(ds,0)+50)
        ds_levels[ds] = 2
        challenge = None
        challenge_active = False
        return True
    return False

# ---------------- Data Structure Handlers ----------------
def handle_stack_input(event):
    global stack, stack_progress, score, message, message_timer, challenge
    if event.key==pygame.K_UP:
        if len(stack) < stack_size:
            val=random.randint(10,99)
            stack.append(val)
            stack_progress["pushes"]+=1
            score+=2
            message=f"Pushed {val} ✓"
            if challenge and challenge["type"]=="stack_pushpop":
                challenge["progress"]["pushes"] += 1
        else:
            message = "Stack is Full! ✗"
            score = max(0, score-1)
    elif event.key==pygame.K_DOWN:
        if stack:
            val=stack.pop()
            stack_progress["pops"]+=1
            score+=2
            message=f"Popped {val} ✓"
            if challenge and challenge["type"]=="stack_pushpop":
                challenge["progress"]["pops"] += 1
        else:
            message="Stack Empty ✗"
            score=max(0,score-1)
    message_timer=120
    if challenge:
        check_challenge_complete("stack")

def handle_queue_input(event):
    global queue, queue_progress, score, message, message_timer, challenge
    if event.key==pygame.K_RIGHT:
        if len(queue) < queue_size:
            val=random.randint(10,99)
            queue.append(val)
            queue_progress["enqueues"]+=1
            score+=2
            message=f"Enqueued {val} ✓"
            if challenge and challenge["type"]=="queue_enqdeq":
                challenge["progress"]["enqueues"] += 1
        else:
            message = "Queue is Full! ✗"
            score = max(0, score-1)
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
    if challenge:
        check_challenge_complete("linkedlist")

def bst_insert(tree,val):
    if not tree: return [val,None,None]
    if val<tree[0]: tree[1]=bst_insert(tree[1],val)
    elif val>tree[0]: tree[2]=bst_insert(tree[2],val)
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
        if challenge and challenge["type"]=="bst_insert_search":
            challenge.setdefault("inserted_values",[]).append(val)
            challenge["progress"]["inserts"] += 1
    elif event.key==pygame.K_DOWN:
        if bst:
            if challenge and challenge["type"]=="bst_insert_search" and challenge.get("inserted_values"):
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
                if found and val in challenge.get("inserted_values",[]):
                    challenge["progress"]["search_done"] = min(challenge["progress"].get("search_done",0)+1, challenge["target"].get("search_done",1))
        else:
            message="Tree Empty ✗"
            score=max(0,score-1)
            last_bst_search_val=None
    message_timer=120
    if challenge:
        check_challenge_complete("bst")

# 🔥 ADDED: 3 new questions for each data structure
quiz_bank = {
    "stack": [
        {"q": "Stack follows which order?", "opts": ["FIFO", "LIFO", "Random", "Priority"], "a": 1},
        {"q": "Which operation adds an element to a stack?", "opts": ["Pop", "Push", "Enqueue", "Dequeue"], "a": 1},
        {"q": "What is the term for trying to pop from an empty stack?", "opts": ["Overflow", "Underflow", "Full Error", "Corruption"], "a": 1},
        {"q": "The 'peek' or 'top' operation on a stack has a time complexity of:", "opts": ["O(1)", "O(n)", "O(log n)", "O(n^2)"], "a": 0},
        {"q": "A real-world example of a stack is:", "opts": ["A printer queue", "Browser history (Back button)", "A line at a ticket counter", "A movie playlist"], "a": 1},
        {"q": "Pushing an element onto a full stack (with a fixed size) causes:", "opts": ["Underflow", "A crash", "Overflow", "Nothing"], "a": 2},
        {"q": "Which data structure is best for reversing a word?", "opts": ["Queue", "Stack", "Linked List", "BST"], "a": 1},
        {"q": "Function calls in a program are managed using a:", "opts": ["Call Queue", "Call Heap", "Call Stack", "Call Tree"], "a": 2},
    ],
    "queue": [
        {"q": "Queue follows which order?", "opts": ["LIFO", "FIFO", "Priority", "None"], "a": 1},
        {"q": "What operation adds an element to the rear of a queue?", "opts": ["Removes front", "Enqueue", "Sorts", "Searches"], "a": 1},
        {"q": "Which algorithm heavily uses a queue?", "opts": ["Depth-First Search (DFS)", "Breadth-First Search (BFS)", "Binary Search", "Merge Sort"], "a": 1},
        {"q": "A circular queue helps to:", "opts": ["Increase time complexity", "Optimize space usage", "Remove all elements", "Sort elements"], "a": 1},
        {"q": "A data structure where elements can be added/removed from either end is a:", "opts": ["Stack", "Priority Queue", "Deque", "Standard Queue"], "a": 2},
        {"q": "In a priority queue, which element is dequeued first?", "opts": ["The newest", "The oldest", "The smallest", "The highest priority"], "a": 3},
        {"q": "CPU task scheduling is often managed by a:", "opts": ["Stack", "Queue", "Graph", "Hash Table"], "a": 1},
        {"q": "The time complexity to enqueue an element is typically:", "opts": ["O(n)", "O(log n)", "O(1)", "O(n^2)"], "a": 2},
    ],
    "linkedlist": [
        {"q": "A Linked List node contains data and a...", "opts": ["Key", "Pointer/Link", "Value only", "Index only"], "a": 1},
        {"q": "What is the time complexity to insert a new node at the head of a list?", "opts": ["O(1)", "O(n)", "O(log n)", "O(n^2)"], "a": 0},
        {"q": "A linked list where nodes have pointers to the next and previous nodes is called:", "opts": ["Singly", "Doubly", "Circular", "Header"], "a": 1},
        {"q": "The main advantage of a linked list over an array is:", "opts": ["Faster element access", "Dynamic size", "Contiguous memory", "Simpler to implement"], "a": 1},
        {"q": "What is a major disadvantage of linked lists?", "opts": ["Slow insertion", "Slow deletion", "Slow random access (indexing)", "Fixed size"], "a": 2},
        {"q": "Detecting a cycle in a linked list can be solved with which algorithm?", "opts": ["Binary Search", "Floyd's Tortoise and Hare", "Dijkstra's Algorithm", "BFS"], "a": 1},
        {"q": "The last node in a singly linked list points to:", "opts": ["The head node", "Itself", "NULL / None", "The second node"], "a": 2},
        {"q": "To find the middle element of a linked list in one pass, you can use:", "opts": ["A single fast pointer", "Two pointers (slow and fast)", "A hash map", "Recursion only"], "a": 1},
    ],
    "bst": [
        {"q": "The BST property is:", "opts": ["Left > Parent > Right", "Left < Parent < Right", "No order", "Nodes are balanced"], "a": 1},
        {"q": "Which traversal of a BST gives the elements in sorted order?", "opts": ["Pre-order", "Post-order", "In-order", "Level-order"], "a": 2},
        {"q": "A completely unbalanced BST (e.g., inserting 1,2,3,4,5) resembles a:", "opts": ["Queue", "Linked List", "Heap", "Balanced Tree"], "a": 1},
        {"q": "Balanced BSTs (like AVL trees) ensure:", "opts": ["Faster worst-case operations", "More memory usage", "Slower search", "A perfect shape"], "a": 0},
        {"q": "Deleting a node with two children requires finding its:", "opts": ["In-order successor or predecessor", "Parent node only", "Root node", "Sibling node"], "a": 0},
        {"q": "The height of a balanced BST with 'n' nodes is:", "opts": ["O(n)", "O(1)", "O(log n)", "O(n log n)"], "a": 2},
        {"q": "Which traversal visits the root node last?", "opts": ["In-order", "Pre-order", "Post-order", "Level-order"], "a": 2},
        {"q": "A BST is not suitable for data that is:", "opts": ["Random", "Already sorted", "Numerical", "Frequently updated"], "a": 1},
    ]
}

statement_problems = {
    "stack": {
        "title": "Stack Problem: Balanced Parentheses",
        "desc": "Check if a string of parentheses '()[]{}' is balanced. For example, '()[]{}' is balanced, but the string '([)]' is not.",
        "hint": "Hint: Push opening brackets onto a stack. When you find a closing bracket, check if the stack top matches. If it does, pop. If not, or if the stack is empty, the string is unbalanced."
    },
    "queue": {
        "title": "Queue Problem: First Non-Repeating Character",
        "desc": "Find the first non-repeating character in a stream of characters. For the input stream 'aabcbc', the first non-repeating character is 'b'.",
        "hint": "Hint: Use a queue to store characters and a frequency map. Dequeue from the front until a character with a frequency of 1 is found."
    },
    "linkedlist": {
        "title": "Linked List Problem: Reverse a Linked List",
        "desc": "Given the head of a singly linked list, reverse the list and return the new head. For example, a list 1->2->3 should become 3->2->1 after reversal.",
        "hint": "Hint: Iterate through the list, changing each node's 'next' pointer to point to its previous node. You will need to keep track of the previous, current, and next nodes."
    },
    "bst": {
        "title": "BST Problem: Validate a Binary Search Tree",
        "desc": "Determine if a given binary tree is a valid Binary Search Tree (BST). A valid BST has the property: left_child < parent < right_child for all nodes.",
        "hint": "Hint: Perform a recursive check. For each node, verify if its value is within a valid minimum and maximum range, and update this range for its children."
    }
}

# quiz runtime state
quiz_active = False
quiz_questions = []
quiz_index = 0
quiz_selected = 0
quiz_correct = 0
current_quiz_ds = None

# problem runtime state
problem_active = False
problem_solved = False
current_problem_ds = None

# ---------------- Main Loop ----------------
running=True
ds_name=""
slide_index=0
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        elif event.type==pygame.KEYDOWN:
            # --- navigation between core screens ---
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
                        stack.clear(); queue.clear(); linked_list.clear(); bst.clear()
                        ds_levels = {k:1 for k in ds_levels}
                        quiz_active=False; problem_active=False
                        message="Progress Reset!"
                        message_timer=180
                    else:
                        ds_name=choice.lower().replace(" ","")
                        if ds_name=="binarysearchtree": ds_name="bst"
                        slide_index=0
                        state=STATE_TUTORIAL
                        quiz_active=False; problem_active=False
                        current_quiz_ds=None; current_problem_ds=None

            elif state==STATE_TUTORIAL:
                if event.key==pygame.K_RETURN:
                    slide_index+=1
                    if slide_index>=len(tutorial_slides[ds_name]):
                        current_level=1
                        start_challenge(ds_name)
                        state=ds_name
                        if ds_levels.get(ds_name,1) < 1: ds_levels[ds_name] = 1
                        quiz_active=False; problem_active=False
                        current_quiz_ds=None; current_problem_ds=None
                elif event.key==pygame.K_ESCAPE:
                    state = STATE_MENU

            # --- if we're in a data-structure screen, behavior depends on level ---
            elif state in [STATE_STACK, STATE_QUEUE, STATE_LINKEDLIST, STATE_BST]:
                ds = state
                if event.key == pygame.K_ESCAPE:
                    state = STATE_MENU
                    continue
                
                level = ds_levels.get(ds,1)

                if level == 2: # --- QUIZ MODE ---
                    if not quiz_active or current_quiz_ds != ds:
                        qpool = quiz_bank.get(ds,[])[:]
                        random.shuffle(qpool)
                        # 🔥 UPDATED: Quiz is now 5 questions long
                        quiz_questions = qpool[:5] 
                        quiz_index = 0; quiz_selected = 0; quiz_correct = 0
                        quiz_active = True
                        current_quiz_ds = ds
                        message = "Quiz started! Use UP/DOWN and ENTER."
                        message_timer = 180
                    
                    if quiz_active and event.key==pygame.K_UP:
                        quiz_selected = (quiz_selected-1) % len(quiz_questions[quiz_index]["opts"])
                    elif quiz_active and event.key==pygame.K_DOWN:
                        quiz_selected = (quiz_selected+1) % len(quiz_questions[quiz_index]["opts"])
                    elif quiz_active and event.key==pygame.K_RETURN:
                        correct_idx = quiz_questions[quiz_index]["a"]
                        if quiz_selected == correct_idx:
                            quiz_correct += 1
                            message = "Correct!"
                            score += 5
                        else:
                            message = f"Wrong! Ans: {quiz_questions[quiz_index]['opts'][correct_idx]}"
                            score = max(0, score - 2)
                        message_timer = 120
                        quiz_index += 1
                        quiz_selected = 0
                        if quiz_index >= len(quiz_questions):
                            quiz_active = False
                            # 🔥 UPDATED: Pass threshold is now 3 out of 5
                            if quiz_correct >= 3: 
                                ds_levels[ds] = 3
                                problem_active = True
                                current_problem_ds = ds
                                message = "Quiz Passed! Level 3 unlocked."
                            else:
                                message = f"Quiz Failed ({quiz_correct}/5). Try again."
                            message_timer = 240
                
                elif level == 3: # --- PROBLEM MODE ---
                    if not problem_active or current_problem_ds != ds:
                        problem_active = True
                        current_problem_ds = ds
                        problem_solved = False
                        message = "Level 3: This is a conceptual challenge."
                        message_timer = 300
                    
                    if event.key==pygame.K_c:
                        problem_solved = True
                        score += 15
                        completion[ds] = 100
                        message = "Problem mastered! Congratulations! ★"
                        message_timer = 240
                        problem_active = False 
                
                else: # --- LEVEL 1 GAMEPLAY ---
                    handler_map = {
                        "stack": handle_stack_input,
                        "queue": handle_queue_input,
                        "linkedlist": handle_linkedlist_input,
                        "bst": handle_bst_input
                    }
                    handler_map[ds](event)

    # ---------------- Drawing Logic ----------------
    screen.fill(DARK_BLUE)
    draw_stars()
    
    if state == STATE_TITLE:
        draw_text_center("Data Structure Master", title_font, YELLOW, HEIGHT//2 - 100)
        draw_text_center("Press ENTER to Begin", menu_font, WHITE, HEIGHT//2 + 50)
    
    elif state == STATE_OVERVIEW:
        draw_gradient_background()
        draw_text_center("Game Overview", title_font, DARK_BROWN, 80)
        for i, line in enumerate(overview_text):
            draw_text_center(line, menu_font, BLACK, 200 + i * 50)
        draw_text_center("Press ENTER to Continue", small_font, DARK_BROWN, HEIGHT - 80)

    elif state == STATE_MENU:
        draw_gradient_background()
        draw_text_center("Main Menu", title_font, DARK_BROWN, 100)
        for i, option in enumerate(options):
            color = ORANGE if i == selected_option else BLACK
            draw_text_center(option, subtitle_font, color, 250 + i * 60)
        draw_score()
        draw_completion_badges()

    elif state == STATE_TUTORIAL:
        draw_gradient_background()
        draw_text_center(f"{ds_name.upper()} Tutorial - Slide {slide_index+1}", subtitle_font, DARK_BROWN, 50)
        current_slide = tutorial_slides[ds_name][slide_index]
        for i, line in enumerate(current_slide):
            draw_text_center(line, menu_font, BLACK, 200 + i * 50)
        draw_text_center("Press ENTER for next slide, ESC for menu", small_font, DARK_BROWN, HEIGHT - 80)

    elif state in [STATE_STACK, STATE_QUEUE, STATE_LINKEDLIST, STATE_BST]:
        draw_gradient_background()
        draw_text_center(state.upper(), title_font, DARK_BROWN, 40)
        level = ds_levels.get(state, 1)

        # 🔥 FIXED: Only draw the DS visualization on Level 1
        if level == 1:
            if state == STATE_STACK: draw_stack()
            elif state == STATE_QUEUE: draw_queue()
            elif state == STATE_LINKEDLIST: draw_linkedlist()
            elif state == STATE_BST: draw_bst_tree(bst, WIDTH//2, 200, 200, last_bst_search_val if last_bst_search_found else None)
        
        level_text = small_font.render(f"Level: {level}", True, DARK_BROWN)
        screen.blit(level_text, (20, HEIGHT - 40))
        
        if level == 1:
            if challenge:
                challenge_surf = small_font.render(f"Challenge: {challenge['desc']}", True, DARK_BROWN)
                screen.blit(challenge_surf, (WIDTH//2 - challenge_surf.get_width()//2, 120))
        elif level == 2 and quiz_active:
            q = quiz_questions[quiz_index]
            draw_text_center(f"Q{quiz_index+1}: {q['q']}", subtitle_font, DARK_BROWN, 150)
            for i, opt in enumerate(q["opts"]):
                color = ORANGE if i == quiz_selected else BLACK
                opt_surf = menu_font.render(f"{i+1}. {opt}", True, color)
                screen.blit(opt_surf, (WIDTH//2 - 200, 250 + i * 50))
        elif level == 3:
            prob = statement_problems[state]
            draw_text_center(prob['title'], subtitle_font, DARK_BROWN, 150)
            
            # 🔥 ADDED: Clearer instructions for Level 3
            draw_text_center("Understand the problem and its solution. Press 'C' when you've mastered it.", small_font, DARK_BROWN, 200)

            desc_rect = pygame.Rect(100, 250, WIDTH - 200, 150)
            draw_text_wrapped(screen, prob['desc'], code_font, BLACK, desc_rect)
            
            hint_rect = pygame.Rect(100, 420, WIDTH - 200, 150)
            draw_text_wrapped(screen, prob['hint'], small_font, GRAY, hint_rect)
        
        draw_score()
        draw_completion_badges()
        
    if message_timer > 0:
        message_timer -= 1
        color = GREEN if "✓" in message or "★" in message else RED if "✗" in message else WHITE
        bg_color = (50,50,50,200)
        msg_surf = subtitle_font.render(message, True, color)
        bg_rect = pygame.Rect(0,0, msg_surf.get_width() + 40, msg_surf.get_height() + 20)
        bg_rect.center = (WIDTH // 2, HEIGHT - 50)
        
        temp_surface = pygame.Surface(bg_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(temp_surface, bg_color, temp_surface.get_rect(), border_radius=10)
        screen.blit(temp_surface, bg_rect.topleft)
        screen.blit(msg_surf, (bg_rect.centerx - msg_surf.get_width()//2, bg_rect.centery - msg_surf.get_height()//2))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()