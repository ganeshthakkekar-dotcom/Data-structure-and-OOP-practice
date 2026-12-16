undo_stack=[]
redo_stack=[]
current_state=""

def action(new_state):
    global current_state
    undo_stack.append(current_state)
    current_state = new_state
    redo_stack.clear()

def undo():
    global current_state
    if undo_stack ==0:
        print("No actions to undo.")
    else:
        redo_stack.append(current_state)
        current_state = undo_stack.pop()
        print("Undo performed. Current state:", current_state)
def redo():
    global current_state
    if redo_stack ==0:
        print("No actions to redo.")
    else:
        undo_stack.append(current_state)
        current_state = redo_stack.pop()
        print("Redo performed. Current state:", current_state)

