
import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("To-Do List App")
root.geometry("950x720")
root.minsize(760, 600)
root.configure(bg="#F4F6FB")

# Color palette
BG_COLOR = "#F4F6FB"
CARD_COLOR = "#FFFFFF"
PRIMARY = "#635BDB"
TEXT_COLOR = "#20243A"
SECONDARY = "#777D91"
GREEN = "#16A36A"
RED = "#E05252"
BLUE = "#3478DB"
GREY = "#777D91"

tasks = []
selected_task = [None]

# ---------------- FUNCTIONS ----------------


def update_task_list():

    # Remove previous task cards
    for widget in task_container.winfo_children():
        widget.destroy()

    for index, task in enumerate(tasks):
            # Apply selected filter
        if current_filter == "pending" and task["completed"]:
            continue

        if current_filter == "completed" and not task["completed"]:
            continue
            # Apply search filter
        search_text = search_var.get().strip().lower()

        if search_text not in task["name"].lower():
            continue
        
        # Individual task card
        task_card = tk.Frame(
            task_container,
            bg="#F9FAFD",
            highlightbackground="#E5E8F0",
            highlightthickness=1
        )

        task_card.pack(
            fill="x",
            padx=5,
            pady=7
        )

        # Completion indicator
        if task["completed"]:
            status = "✓"
            status_color = GREEN
            task_color = SECONDARY
        else:
            status = "○"
            status_color = PRIMARY
            task_color = TEXT_COLOR

        status_label = tk.Label(
            task_card,
            text=status,
            font=("Segoe UI", 20, "bold"),
            bg="#F9FAFD",
            fg=status_color,
            width=3
        )
        status_label.pack(side="left", padx=(10, 5), pady=12)

        # Task name
        task_label = tk.Label(
            task_card,
            text=task["name"],
            font=("Segoe UI", 15, "bold"),
            bg="#F9FAFD",
            fg=task_color,
            anchor="w"
        )
        task_label.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10,
            pady=15
        )
        # Display task priority

    priority = task.get("priority", "Medium")

    priority_colors = {
        "High": "#FCE4E4",
        "Medium": "#FFF0D9",
        "Low": "#DDF5E8"
    }

    priority_text_colors = {
        "High": "#D93636",
        "Medium": "#C47A12",
        "Low": "#168653"
    }

    priority_badge = tk.Label(
        task_card,
        text=priority.upper(),
        font=("Segoe UI", 10, "bold"),
        bg=priority_colors.get(priority, "#FFF0D9"),
        fg=priority_text_colors.get(priority, "#C47A12"),
        padx=12,
        pady=6
    )

    priority_badge.pack(
        side="right",
        padx=20
    )
    # ---------------- DUE DATE DISPLAY ----------------

    due_date = task.get("due_date")

    if due_date:

        deadline = date.fromisoformat(due_date)
        today = date.today()

        if task["completed"]:
            due_text = f"Due: {deadline.strftime('%d-%m-%Y')}"
            due_color = "#E5E7EB"
            due_text_color = "#777D91"

        elif deadline < today:
            due_text = f"OVERDUE: {deadline.strftime('%d-%m-%Y')}"
            due_color = "#FCE4E4"
            due_text_color = "#D93636"

        elif deadline == today:
            due_text = "DUE TODAY"
            due_color = "#FFF0D9"
            due_text_color = "#C47A12"

        else:
            due_text = f"Due: {deadline.strftime('%d-%m-%Y')}"
            due_color = "#E5F0FF"
            due_text_color = "#3478DB"

        due_label = tk.Label(
            task_card,
            text=due_text,
            font=("Segoe UI", 9, "bold"),
            bg=due_color,
            fg=due_text_color,
            padx=10,
            pady=6
        )

        due_label.pack(
            side="right",
            padx=5
        )

       # Make clicking a card select its task
    def select_task(event, task_index=index):
            selected_task[0] = task_index
            update_task_list()

    task_card.bind("<Button-1>", select_task)
    status_label.bind("<Button-1>", select_task)
    task_label.bind("<Button-1>", select_task)

        # Highlight selected task
    if selected_task[0] == index:
            task_card.configure(
                bg="#EFEDFF",
                highlightbackground=PRIMARY
            )
            task_label.configure(bg="#EFEDFF")
            status_label.configure(bg="#EFEDFF")

    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed
    # Update sidebar task counts

    all_button.config(
        text=f"  ▦   All Tasks ({total})"
    )

    pending_button.config(
        text=f"  ◷   Pending Tasks ({pending})"
    )

    completed_button.config(
        text=f"  ✓   Completed Tasks ({completed})"
    )

    total_label.config(
        text=f"Total: {total} | Completed: {completed} | Pending: {pending}"
    )

    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))
    # ---------------- UPDATE DASHBOARD ----------------

    today = date.today()

    total_value.config(text=str(total))
    completed_value.config(text=str(completed))
    pending_value.config(text=str(pending))

    overdue = sum(
        1 for task in tasks
        if not task["completed"]
        and task.get("due_date")
        and date.fromisoformat(task["due_date"]) < today
    )

    overdue_value.config(text=str(overdue))


def add_task():
    task = task_entry.get().strip()

    if task:
        # Get selected due date

        if due_date_enabled.get():
            selected_date = due_date_picker.get_date().strftime("%Y-%m-%d")
        else:
            selected_date = None

    # Save task

        tasks.append({
            "name": task,
            "completed": False,
            "priority": priority_var.get(),
            "due_date": selected_date
        })
        selected_task[0] = None

        update_task_list()
        task_entry.delete(0, tk.END)
        priority_var.set("Medium")
        due_date_enabled.set(False)
        due_date_picker.config(state="disabled")
        task_entry.focus()
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")
        

def toggle_complete():

    index = selected_task[0]

    if index is not None and index < len(tasks):

        tasks[index]["completed"] = not tasks[index]["completed"]

        update_task_list()

    else:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task first."
        )
def update_task():

    index = selected_task[0]

    if index is not None and index < len(tasks):

        current_task = tasks[index]["name"]

        new_task = simpledialog.askstring(
            "Update Task",
            "Edit your task:",
            initialvalue=current_task,
            parent=root
        )

        if new_task and new_task.strip():
            tasks[index]["name"] = new_task.strip()
            update_task_list()

    else:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task to update."
        )
        
def delete_task():

    index = selected_task[0]

    if index is not None and index < len(tasks):

        del tasks[index]
        selected_task[0] = None

        update_task_list()

    else:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task to delete."
        )

def clear_all():
    if not tasks:
        return

    answer = messagebox.askyesno(
        "Clear All Tasks",
        "Are you sure you want to delete all tasks?"
    )

    if answer:
        tasks.clear()
        selected_task[0] = None
        update_task_list()

# Press Enter to add a task
def enter_key(event):
    add_task()

# ---------------- STYLING ----------------

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Vertical.TScrollbar",
    background="#D9DCE8",
    troughcolor=CARD_COLOR,
    bordercolor=CARD_COLOR,
    arrowcolor=SECONDARY
)

# ---------------- HEADER ----------------

header = tk.Frame(root, bg=BG_COLOR)
header.pack(fill="x", padx=35, pady=(20, 12))

title = tk.Label(
    header,
    text="My Tasks",
    font=("Segoe UI", 30, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
title.pack(anchor="w")

subtitle = tk.Label(
    header,
    text="Organize your day, one task at a time.",
    font=("Segoe UI", 12),
    bg=BG_COLOR,
    fg=SECONDARY
)
subtitle.pack(anchor="w", pady=(5, 0))

# ---------------- MAIN CARD ----------------

main_card = tk.Frame(
    root,
    bg=CARD_COLOR,
    highlightbackground="#E5E8F0",
    highlightthickness=1
)
main_card.pack(fill="both", expand=True, padx=35, pady=(0, 20))

# ---------------- WORKSPACE ----------------

workspace = tk.Frame(
    main_card,
    bg=CARD_COLOR
)

workspace.pack(
    fill="both",
    expand=True,
    padx=12,
    pady=10
)

# ---------------- SIDEBAR ----------------

sidebar = tk.Frame(
    workspace,
    bg="#F7F7FC",
    width=180
)

sidebar.pack(
    side="left",
    fill="y",
    padx=(0, 20)
)

sidebar.pack_propagate(False)

# Sidebar heading
sidebar_title = tk.Label(
    sidebar,
    text="WORKSPACE",
    font=("Segoe UI", 9, "bold"),
    bg="#F7F7FC",
    fg=SECONDARY
)

sidebar_title.pack(
    anchor="w",
    padx=15,
    pady=(15, 12)
)

# Main content area
task_area = tk.Frame(
    workspace,
    bg=CARD_COLOR
)

task_area.pack(
    side="left",
    fill="both",
    expand=True
)

# ---------------- SIDEBAR NAVIGATION ----------------

def create_sidebar_button(text, icon, command):

    return tk.Button(
        sidebar,
        text=f"  {icon}   {text}",
        font=("Segoe UI", 10, "bold"),
        bg="#F7F7FC",
        fg=TEXT_COLOR,
        activebackground="#EFEDFF",
        activeforeground=PRIMARY,
        relief="flat",
        anchor="w",
        cursor="hand2",
        padx=10,
        pady=9,
        command=command
    )

   
# ---------------- TASK FILTER FUNCTIONS ----------------

current_filter = "all"

def show_all_tasks():
    global current_filter
    current_filter = "all"
    selected_task[0] = None
    update_task_list()

def show_pending_tasks():
    global current_filter
    current_filter = "pending"
    selected_task[0] = None
    update_task_list()

def show_completed_tasks():
    global current_filter
    current_filter = "completed"
    selected_task[0] = None
    update_task_list()

# ---------------- SEARCH TASKS ----------------

def search_tasks(event=None):
    selected_task[0] = None
    update_task_list()
    
# ---------------- NAVIGATION BUTTONS ----------------

all_button = create_sidebar_button(
    "All Tasks",
    "☷",
    show_all_tasks
)
all_button.pack(fill="x", padx=10, pady=5)

pending_button = create_sidebar_button(
    "Pending Tasks",
    "◷",
    show_pending_tasks
)
pending_button.pack(fill="x", padx=10, pady=5)

completed_button = create_sidebar_button(
    "Completed Tasks",
    "✓",
    show_completed_tasks
)
completed_button.pack(fill="x", padx=10, pady=5)

# ---------------- DASHBOARD ----------------

dashboard = tk.Frame(
    task_area,
    bg=CARD_COLOR
)

dashboard.pack(
    fill="x",
    padx=15,
    pady=(8, 5)
)

dashboard_title = tk.Label(
    dashboard,
    text="Dashboard Overview",
    font=("Segoe UI", 16, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

dashboard_title.pack(anchor="w", pady=(0, 8))

stats_frame = tk.Frame(
    dashboard,
    bg=CARD_COLOR
)

stats_frame.pack(fill="x")

def create_stat_card(parent, title, color):

    card = tk.Frame(
        parent,
        bg="#F7F8FC",
        highlightbackground="#E5E8F0",
        highlightthickness=1
    )

    value_label = tk.Label(
        card,
        text="0",
        font=("Segoe UI", 19, "bold"),
        bg="#F7F8FC",
        fg=color
    )

    value_label.pack(anchor="w", padx=10, pady=(7, 0))

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 9),
        bg="#F7F8FC",
        fg=SECONDARY
    ).pack(anchor="w", padx=10, pady=(0, 7))

    return card, value_label


total_card, total_value = create_stat_card(
    stats_frame, "Total Tasks", PRIMARY
)

completed_card, completed_value = create_stat_card(
    stats_frame, "Completed", GREEN
)

pending_card, pending_value = create_stat_card(
    stats_frame, "Pending", BLUE
)

overdue_card, overdue_value = create_stat_card(
    stats_frame, "Overdue", RED
)

for card in (
    total_card,
    completed_card,
    pending_card,
    overdue_card
):
    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )
# ---------------- INPUT SECTION ----------------

input_section = tk.Frame(task_area, bg=CARD_COLOR)
input_section.pack(fill="x", padx=20, pady=12)

input_title = tk.Label(
    input_section,
    text="ADD A NEW TASK",
    font=("Segoe UI", 11, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)
input_title.pack(anchor="w", pady=(0, 10))

entry_row = tk.Frame(input_section, bg=CARD_COLOR)
entry_row.pack(fill="x")

task_entry = tk.Entry(
    entry_row,
    font=("Segoe UI", 12),
    bg="#F7F8FC",
    fg=TEXT_COLOR,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground="#E1E4ED",
    highlightcolor=PRIMARY
)
task_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=8,
    padx=(0, 15)
)

add_button = tk.Button(
    entry_row,
    text="+  Add Task",
    font=("Segoe UI", 11, "bold"),
    bg=PRIMARY,
    fg="white",
    activebackground="#5149C2",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=8,
    command=add_task
)
add_button.pack(side="right")

task_entry.bind("<Return>", enter_key)

# ---------------- TASK PRIORITY ----------------

priority_row = tk.Frame(
    input_section,
    bg=CARD_COLOR
)

priority_row.pack(
    fill="x",
    pady=(7, 3)
)

priority_label = tk.Label(
    priority_row,
    text="Task Priority:",
    font=("Segoe UI", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

priority_label.pack(side="left", padx=(0, 15))

priority_var = tk.StringVar(value="Medium")

priority_combo = ttk.Combobox(
    priority_row,
    textvariable=priority_var,
    values=["High", "Medium", "Low"],
    state="readonly",
    font=("Segoe UI", 10),
    width=12
)

priority_combo.pack(side="left")

# ---------------- TASK DUE DATE ----------------

due_date_row = tk.Frame(
    input_section,
    bg=CARD_COLOR
)

due_date_row.pack(
    fill="x",
    pady=(7, 3)
)

due_date_enabled = tk.BooleanVar(value=False)

due_date_check = tk.Checkbutton(
    due_date_row,
    text="Set Due Date",
    variable=due_date_enabled,
    font=("Segoe UI", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR,
    activebackground=CARD_COLOR,
    command=lambda: toggle_due_date()
)

due_date_check.pack(side="left", padx=(0, 15))

due_date_picker = DateEntry(
    due_date_row,
    width=12,
    font=("Segoe UI", 10),
    date_pattern="dd-mm-yyyy",
    background=PRIMARY,
    foreground="white",
    borderwidth=2,
    state="disabled"
)

due_date_picker.pack(side="left")


def toggle_due_date():
    if due_date_enabled.get():
        due_date_picker.config(state="readonly")
    else:
        due_date_picker.config(state="disabled")

# ---------------- TASK LIST HEADER ----------------

list_header = tk.Frame(task_area, bg=CARD_COLOR)
list_header.pack(fill="x", padx=20, pady=(5, 8))

tk.Label(
    list_header,
    text="Your Task List",
    font=("Segoe UI", 17, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
).pack(side="left")

# Search box
search_var = tk.StringVar()

search_entry = tk.Entry(
    list_header,
    textvariable=search_var,
    font=("Segoe UI", 10),
    bg="#F7F8FC",
    fg=TEXT_COLOR,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#E1E4ED",
    highlightcolor=PRIMARY,
    width=22
)

search_entry.pack(side="right", padx=(10, 15), ipady=5)

search_entry.bind("<KeyRelease>", search_tasks)

total_label = tk.Label(
    list_header,
    text="0 tasks",
    font=("Segoe UI", 10,"bold"),
    bg="#F0EFFF",
    fg=PRIMARY,
    padx=12,
    pady=5
)
total_label.pack(side="right")


# ---------------- ACTION BUTTON CONTAINER ----------------

button_section = tk.Frame(
    task_area,
    bg=CARD_COLOR
)

button_section.pack(
    side="bottom",
    fill="x",
    padx=20,
    pady=8
)


list_frame = tk.Frame(task_area, bg=CARD_COLOR)
list_frame.pack(
    side="top",
    fill="both",
    expand=True,
    padx=35,
    pady=(0, 15)
)

# Canvas for scrolling
canvas = tk.Canvas(
    list_frame,
    bg=CARD_COLOR,
    highlightthickness=0
)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=canvas.yview
)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

# Frame containing all task cards
task_container = tk.Frame(canvas, bg=CARD_COLOR)

canvas_window = canvas.create_window(
    (0, 0),
    window=task_container,
    anchor="nw"
)

# Update scrolling area
def update_scroll_region(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))

task_container.bind("<Configure>", update_scroll_region)

def resize_task_container(event):
    canvas.itemconfig(canvas_window, width=event.width)

canvas.bind("<Configure>", resize_task_container)


def create_button(parent, text, color, command):
    return tk.Button(
        parent,
        text=text,
        font=("Segoe UI", 10, "bold"),
        bg=color,
        fg="white",
        activebackground=color,
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        padx=8,
        pady=7,
        command=command
    )

complete_button = create_button(
    button_section,
    "Mark Complete",
    GREEN,
    toggle_complete
)

complete_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5,
    pady=10
)

update_button = create_button(
    button_section, "Update", BLUE, update_task
)


update_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5,
    pady=10
)


delete_button = create_button(
    button_section, "Delete", RED, delete_task
)
delete_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5,
    pady=10
)


clear_button = create_button(
    button_section, "Clear All", GREY, clear_all
)
clear_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=5,
    pady=10
)

# ---------------- START APPLICATION ----------------

task_entry.focus()
root.mainloop()
