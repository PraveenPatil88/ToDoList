import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date
import json
import os


# ---------------- COLOR PALETTE ----------------

# Light Mode
BG_COLOR = "#F4F6FB"
CARD_COLOR = "#FFFFFF"
PRIMARY = "#635BDB"
TEXT_COLOR = "#20243A"
SECONDARY = "#777D91"
GREEN = "#16A36A"
RED = "#E05252"
BLUE = "#3478DB"
GREY = "#777D91"

# Dark Mode
DARK_BG_COLOR = "#171923"
DARK_CARD_COLOR = "#242736"
DARK_PRIMARY = "#8179F5"
DARK_TEXT_COLOR = "#F1F2F8"
DARK_SECONDARY = "#A5A9BC"
DARK_GREEN = "#36C98F"
DARK_RED = "#FF7373"
DARK_BLUE = "#65A5FF"
DARK_GREY = "#A5A9BC"

# Default Theme
dark_mode = False

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("To-Do List App")
root.geometry("950x720")
root.minsize(760, 600)
root.configure(bg=BG_COLOR)

# Current theme
dark_mode = False


# ---------------- TASK DATA STORAGE ----------------

TASKS_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "tasks.json"
)

def load_tasks():
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks():
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()
selected_task = [None]

# ---------------- FUNCTIONS ----------------



def update_task_list():

    # Remove previous task cards
    for widget in task_container.winfo_children():
        widget.destroy()

    # Display tasks
        # Prepare task order based on selected sorting option
    sort_option = sort_var.get()

    task_indices = list(range(len(tasks)))

    priority_orders = {
        "High Priority": {"High": 0, "Medium": 1, "Low": 2},
        "Medium Priority": {"Medium": 0, "High": 1, "Low": 2},
        "Low Priority": {"Low": 0, "Medium": 1, "High": 2}
    }

    if sort_option in priority_orders:
        order = priority_orders[sort_option]

        task_indices.sort(
            key=lambda i: order.get(
                tasks[i].get("priority", "Medium"), 1
            )
        )

    elif sort_option == "Due Date":
        task_indices.sort(
            key=lambda i: (
                not bool(tasks[i].get("due_date")),
                tasks[i].get("due_date") or ""
            )
        )

    # Display tasks in selected order
    for index in task_indices:
        task = tasks[index]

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
        task_card_bg = (
            DARK_CARD_COLOR if dark_mode else "#F9FAFD"
        )

        task_card = tk.Frame(
            task_container,
            bg=task_card_bg,
            highlightbackground="#383D50" if dark_mode else "#E5E8F0",
            highlightthickness=1
        )

        task_card.pack(
            fill="x",
            padx=5,
            pady=7
        )

        if task["completed"]:
            status = "✓"
            status_color = DARK_GREEN if dark_mode else GREEN
            task_color = DARK_SECONDARY if dark_mode else SECONDARY
        else:
            status = "○"
            status_color = DARK_PRIMARY if dark_mode else PRIMARY
            task_color = DARK_TEXT_COLOR if dark_mode else TEXT_COLOR

        status_label = tk.Label(
            task_card,
            text=status,
            font=("Segoe UI", 20, "bold"),
            bg=task_card_bg,
            fg=status_color,
            width=3
        )

        status_label.pack(
            side="left",
            padx=(10, 5),
            pady=12
        )

        # Task name
        task_label = tk.Label(
            task_card,
            text=task["name"],
            font=("Segoe UI", 15, "bold"),
            bg=task_card_bg,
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

        if dark_mode:
            priority_colors = {
                "High": "#512F39",
                "Medium": "#51412D",
                "Low": "#24483B"
            }

            priority_text_colors = {
                "High": "#FF9B9B",
                "Medium": "#FFD18A",
                "Low": "#8DE0B5"
            }

        else:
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

        # Display due date
        due_date = task.get("due_date")

        if due_date:

            deadline = date.fromisoformat(due_date)
            today = date.today()

            if task["completed"]:
                due_text = f"Due: {deadline.strftime('%d-%m-%Y')}"
                due_color = "#383D50" if dark_mode else "#E5E7EB"
                due_text_color = "#A5A9BC" if dark_mode else "#777D91"

            elif deadline < today:
                due_text = f"OVERDUE: {deadline.strftime('%d-%m-%Y')}"
                due_color = "#512F39" if dark_mode else "#FCE4E4"
                due_text_color = "#FF9B9B" if dark_mode else "#D93636"

            elif deadline == today:
                due_text = "DUE TODAY"
                due_color = "#51412D" if dark_mode else "#FFF0D9"
                due_text_color = "#FFD18A" if dark_mode else "#C47A12"

            else:
                due_text = f"Due: {deadline.strftime('%d-%m-%Y')}"
                due_color = "#263D59" if dark_mode else "#E5F0FF"
                due_text_color = "#8DBBFF" if dark_mode else "#3478DB"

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

        selected_bg = "#38324F" if dark_mode else "#EFEDFF"
        
        # Highlight selected task
        if selected_task[0] == index:
            task_card.configure(
                bg=selected_bg,
                highlightbackground=PRIMARY
            )

            task_label.configure(bg=selected_bg)
            status_label.configure(bg=selected_bg)

    # Calculate task statistics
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

    # Update scrolling area
    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))

    # Update dashboard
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
    completion_rate = (
        (completed / total * 100) if total > 0 else 0
    )

    completion_value.config(
        text=f"{completion_rate:.0f}%"
    )
    
    # Update sidebar task progress
    progress_percentage.config(
        text=f"{completion_rate:.0f}%"
    )

    progress_fill.place_configure(
        relwidth=completion_rate / 100
    )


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
        save_tasks()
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
        save_tasks()

        update_task_list()

    else:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task first."
        )

def update_task():

    index = selected_task[0]

    if index is not None and index < len(tasks):

        current_task = tasks[index]

        edit_window = tk.Toplevel(root)
        edit_window.title("Update Task")
        edit_window.geometry("350x480")
        edit_window.resizable(False, False)
        edit_window.configure(bg=BG_COLOR)
        edit_window.transient(root)
        edit_window.grab_set()

        tk.Label(
            edit_window,
            text="Update Task",
            font=("Arial", 16, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(pady=15)

        # Task name
        tk.Label(
            edit_window,
            text="Task Name",
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(anchor="w", padx=25)

        name_var = tk.StringVar(value=current_task["name"])

        name_entry = tk.Entry(
            edit_window,
            textvariable=name_var,
            width=35
        )
        name_entry.pack(padx=25, pady=8)
        name_entry.focus_set()

        # Priority
        tk.Label(
            edit_window,
            text="Priority",
            bg=BG_COLOR,
            fg=TEXT_COLOR
        ).pack(anchor="w", padx=25, pady=(10, 0))

        priority_var = tk.StringVar(
            value=current_task.get("priority", "Medium")
        )

        priority_box = ttk.Combobox(
            edit_window,
            textvariable=priority_var,
            values=["High", "Medium", "Low"],
            state="readonly",
            width=32
        )
        priority_box.pack(padx=25, pady=8)

        # Due date
        due_date_var = tk.BooleanVar(
            value=bool(current_task.get("due_date"))
        )

        tk.Checkbutton(
            edit_window,
            text="Set Due Date",
            variable=due_date_var,
            bg=BG_COLOR,
            fg=TEXT_COLOR,
            activebackground=BG_COLOR
        ).pack(pady=8)

        date_entry = DateEntry(
            edit_window,
            width=30,
            date_pattern="yyyy-mm-dd"
        )
        date_entry.pack(pady=5)

        if current_task.get("due_date"):
            date_entry.set_date(
                date.fromisoformat(current_task["due_date"])
            )

        def save_changes():

            new_name = name_var.get().strip()

            if not new_name:
                messagebox.showwarning(
                    "Invalid Task",
                    "Task name cannot be empty.",
                    parent=edit_window
                )
                return

            current_task["name"] = new_name
            current_task["priority"] = priority_var.get()

            if due_date_var.get():
                current_task["due_date"] = date_entry.get_date().isoformat()
            else:
                current_task["due_date"] = None

            save_tasks()
            update_task_list()
            edit_window.destroy()

        tk.Button(
            edit_window,
            text="Save Changes",
            command=save_changes,
            bg="#635BDB",
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2"
        ).pack(pady=20)

    else:
        messagebox.showwarning(
            "Selection Error",
            "Please select a task to update."
        )

        
def delete_task():

    index = selected_task[0]

    if index is not None and index < len(tasks):

        del tasks[index]
        save_tasks()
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
        save_tasks()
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

# Theme toggle button
theme_button = tk.Button(
    header,
    text="🌙 Dark Mode",
    font=("Segoe UI", 10, "bold"),
    bg=PRIMARY,
    fg="white",
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=8,
    command=lambda: toggle_theme()
)

theme_button.pack(side="right", anchor="n")



def toggle_theme():

    global dark_mode

    if dark_mode:
        # ---------------- LIGHT MODE ----------------

        root.configure(bg=BG_COLOR)
        header.configure(bg=BG_COLOR)
        title.configure(bg=BG_COLOR, fg=TEXT_COLOR)
        subtitle.configure(bg=BG_COLOR, fg=SECONDARY)
        workspace.configure(bg=CARD_COLOR)

        theme_button.configure(
            text="🌙 Dark Mode",
            bg=PRIMARY,
            fg="white"
        )

        dark_mode = False

        sidebar.configure(bg=SIDEBAR_COLOR)
        sidebar_title.configure(
            bg=SIDEBAR_COLOR,
            fg=SECONDARY
        )
        
                # Sidebar Buttons - Light Mode
        for button in (all_button, pending_button, completed_button):
            button.configure(
                bg="#F7F7FC",
                fg=TEXT_COLOR,
                activebackground="#EFEDFF",
                activeforeground=PRIMARY
            )
        
        # Sidebar Progress - Light Mode
        progress_section.configure(bg=SIDEBAR_COLOR)

        progress_heading.configure(
            bg=SIDEBAR_COLOR,
            fg=SECONDARY
        )

        progress_percentage.configure(
            bg=SIDEBAR_COLOR,
            fg=PRIMARY
        )

        progress_track.configure(bg="#E5E8F0")
        progress_fill.configure(bg=PRIMARY)

        task_area.configure(bg=CARD_COLOR)
        button_section.configure(bg=CARD_COLOR)
        list_frame.configure(bg=CARD_COLOR)
        canvas.configure(bg=CARD_COLOR)
        task_container.configure(bg=CARD_COLOR)
        dashboard.configure(bg=CARD_COLOR)
        dashboard_title.configure(
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        )
        stats_frame.configure(bg=CARD_COLOR)

        # Restore statistic cards to Light Mode
        for card in (
            total_card,
            completed_card,
            pending_card,
            overdue_card,
            completion_card
        ):
            card.configure(
                bg="#F7F8FC",
                highlightbackground="#E5E8F0"
            )

        for value in (
            total_value,
            completed_value,
            pending_value,
            overdue_value,
            completion_value
        ):
            value.configure(bg="#F7F8FC")

        for label in (
            total_title,
            completed_title,
            pending_title,
            overdue_title,
            completion_title
        ):
            label.configure(
                bg="#F7F8FC",
                fg=SECONDARY
            )

        # Restore Add Task section
        input_section.configure(bg=CARD_COLOR)
        input_title.configure(
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        )

        entry_row.configure(bg=CARD_COLOR)
        priority_row.configure(bg=CARD_COLOR)
        due_date_row.configure(bg=CARD_COLOR)

        priority_label.configure(
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        )

        due_date_check.configure(
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            activebackground=CARD_COLOR,
            selectcolor=CARD_COLOR
        )

        # Restore task input box
        task_entry.configure(
            bg="#F7F8FC",
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            highlightbackground="#E1E4ED",
            highlightcolor=PRIMARY
        )

        # Restore dropdowns
        style.configure(
            "TCombobox",
            fieldbackground="white",
            background="#F0F0F0",
            foreground=TEXT_COLOR,
            arrowcolor=TEXT_COLOR
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", "white")],
            foreground=[("readonly", TEXT_COLOR)]
        )

        # Light Mode Date Picker
        style.configure(
            "DateEntry",
            fieldbackground="white",
            background=PRIMARY,
            foreground=TEXT_COLOR,
            arrowcolor=TEXT_COLOR
        )

        # Restore Task List Header
        list_header.configure(bg=CARD_COLOR)

        task_list_title.configure(
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        )
        # Restore Search Box
        search_entry.configure(
            bg="#F7F8FC",
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            highlightbackground="#E1E4ED",
            highlightcolor=PRIMARY
        )

        # Restore Task Count
        total_label.configure(
            bg="#F0EFFF",
            fg=PRIMARY
        )

    else:
        # ---------------- DARK MODE ----------------

        root.configure(bg=DARK_BG_COLOR)
        header.configure(bg=DARK_BG_COLOR)
        title.configure(bg=DARK_BG_COLOR, fg=DARK_TEXT_COLOR)
        subtitle.configure(bg=DARK_BG_COLOR, fg=DARK_SECONDARY)
        workspace.configure(bg=DARK_CARD_COLOR)

        theme_button.configure(
            text="☀ Light Mode",
            bg=DARK_PRIMARY,
            fg="white"
        )

        dark_mode = True

        sidebar.configure(bg=DARK_SIDEBAR_COLOR)
        sidebar_title.configure(
            bg=DARK_SIDEBAR_COLOR,
            fg=DARK_SECONDARY
        )
        
                # Sidebar Buttons - Dark Mode
        for button in (all_button, pending_button, completed_button):
            button.configure(
                bg=DARK_CARD_COLOR,
                fg=DARK_TEXT_COLOR,
                activebackground="#383D50",
                activeforeground=DARK_PRIMARY
            )
        # Sidebar Progress - Dark Mode
        progress_section.configure(bg=DARK_SIDEBAR_COLOR)

        progress_heading.configure(
            bg=DARK_SIDEBAR_COLOR,
            fg=DARK_SECONDARY
        )

        progress_percentage.configure(
            bg=DARK_SIDEBAR_COLOR,
            fg=DARK_PRIMARY
        )

        progress_track.configure(bg="#383D50")
        progress_fill.configure(bg=DARK_PRIMARY)
        
        
        task_area.configure(bg=DARK_CARD_COLOR)
        button_section.configure(bg=DARK_CARD_COLOR)
        list_frame.configure(bg=DARK_CARD_COLOR)
        canvas.configure(bg=DARK_CARD_COLOR)
        task_container.configure(bg=DARK_CARD_COLOR)
        dashboard.configure(bg=DARK_CARD_COLOR)
        dashboard_title.configure(
            bg=DARK_CARD_COLOR,
            fg=DARK_TEXT_COLOR
        )
        stats_frame.configure(bg=DARK_CARD_COLOR)

        # Update statistic cards
        for card in (
            total_card,
            completed_card,
            pending_card,
            overdue_card,
            completion_card
        ):
            card.configure(
                bg=DARK_CARD_COLOR,
                highlightbackground="#383D50"
            )

        for value in (
            total_value,
            completed_value,
            pending_value,
            overdue_value,
            completion_value
        ):
            value.configure(bg=DARK_CARD_COLOR)

        for label in (
            total_title,
            completed_title,
            pending_title,
            overdue_title,
            completion_title
        ):
            label.configure(
                bg=DARK_CARD_COLOR,
                fg=DARK_SECONDARY
            )

        total_value.configure(fg=DARK_PRIMARY)
        completed_value.configure(fg=DARK_GREEN)
        pending_value.configure(fg=DARK_BLUE)
        overdue_value.configure(fg=DARK_RED)
        completion_value.configure(fg=DARK_PRIMARY)

        # Update Add Task section
        input_section.configure(bg=DARK_CARD_COLOR)
        input_title.configure(
            bg=DARK_CARD_COLOR,
            fg=DARK_TEXT_COLOR
        )

        entry_row.configure(bg=DARK_CARD_COLOR)
        priority_row.configure(bg=DARK_CARD_COLOR)
        due_date_row.configure(bg=DARK_CARD_COLOR)

        priority_label.configure(
            bg=DARK_CARD_COLOR,
            fg=DARK_TEXT_COLOR
        )

        due_date_check.configure(
            bg=DARK_CARD_COLOR,
            fg=DARK_TEXT_COLOR,
            activebackground=DARK_CARD_COLOR,
            selectcolor=DARK_BG_COLOR
        )

        # Style task input box
        task_entry.configure(
            bg=DARK_BG_COLOR,
            fg=DARK_TEXT_COLOR,
            insertbackground=DARK_TEXT_COLOR,
            highlightbackground="#383D50",
            highlightcolor=DARK_PRIMARY
        )

        # Style dropdowns
        style.configure(
            "TCombobox",
            fieldbackground=DARK_BG_COLOR,
            background=DARK_CARD_COLOR,
            foreground=DARK_TEXT_COLOR,
            arrowcolor=DARK_TEXT_COLOR
        )

        style.map(
            "TCombobox",
            fieldbackground=[("readonly", DARK_BG_COLOR)],
            foreground=[("readonly", DARK_TEXT_COLOR)]
        )

        # Dark Mode Date Picker
        style.configure(
            "DateEntry",
            fieldbackground=DARK_BG_COLOR,
            background=DARK_PRIMARY,
            foreground=DARK_TEXT_COLOR,
            arrowcolor=DARK_TEXT_COLOR
        )

        # Task List Header
        list_header.configure(bg=DARK_CARD_COLOR)

        task_list_title.configure(
            bg=DARK_CARD_COLOR,
            fg=DARK_TEXT_COLOR
        )

        # Search Box
        search_entry.configure(
            bg=DARK_BG_COLOR,
            fg=DARK_TEXT_COLOR,
            insertbackground=DARK_TEXT_COLOR,
            highlightbackground="#383D50",
            highlightcolor=DARK_PRIMARY
        )

        # Task Count
        total_label.configure(
            bg="#303449",
            fg=DARK_PRIMARY
        )

        
        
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

SIDEBAR_COLOR = "#F7F7FC"
DARK_SIDEBAR_COLOR = "#202333"

sidebar = tk.Frame(
    workspace,
    bg=SIDEBAR_COLOR,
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
    bg=SIDEBAR_COLOR,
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
        bg=DARK_CARD_COLOR if dark_mode else "#F7F7FC",
        fg=DARK_TEXT_COLOR if dark_mode else TEXT_COLOR,
        activebackground="#383D50" if dark_mode else "#EFEDFF",
        activeforeground=DARK_PRIMARY if dark_mode else PRIMARY,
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

# ---------------- SORT TASKS ----------------

def sort_tasks(event=None):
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


# ---------------- SIDEBAR TASK PROGRESS ----------------

progress_section = tk.Frame(
    sidebar,
    bg=SIDEBAR_COLOR
)
progress_section.pack(
    fill="x",
    padx=15,
    pady=(30, 10)
)

# Progress heading
progress_heading = tk.Label(
    progress_section,
    text="TASK PROGRESS",
    font=("Segoe UI", 10, "bold"),
    bg=SIDEBAR_COLOR,
    fg=SECONDARY
)
progress_heading.pack(anchor="w", pady=(0, 12))

# Percentage label
progress_percentage = tk.Label(
    progress_section,
    text="0%",
    font=("Segoe UI", 18, "bold"),
    bg=SIDEBAR_COLOR,
    fg=PRIMARY
)
progress_percentage.pack(anchor="w", pady=(0, 8))

# Progress bar background
progress_track = tk.Frame(
    progress_section,
    bg="#E5E8F0",
    height=9
)
progress_track.pack(fill="x")

progress_track.pack_propagate(False)

# Progress bar fill
progress_fill = tk.Frame(
    progress_track,
    bg=PRIMARY
)
progress_fill.place(
    relx=0,
    rely=0,
    relwidth=0,
    relheight=1
)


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

    title_label = tk.Label(
        card,
        text=title,
        font=("Segoe UI", 9),
        bg="#F7F8FC",
        fg=SECONDARY
    )

    title_label.pack(anchor="w", padx=10, pady=(0, 7))

    return card, value_label, title_label


total_card, total_value, total_title = create_stat_card(
    stats_frame, "Total Tasks", PRIMARY
)

completed_card, completed_value, completed_title = create_stat_card(
    stats_frame, "Completed", GREEN
)

pending_card, pending_value, pending_title = create_stat_card(
    stats_frame, "Pending", BLUE
)

overdue_card, overdue_value, overdue_title = create_stat_card(
    stats_frame, "Overdue", RED
)

completion_card, completion_value, completion_title = create_stat_card(
    stats_frame, "Completion Rate", PRIMARY
)

for card in (
    total_card,
    completed_card,
    pending_card,
    overdue_card,
    completion_card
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

task_list_title = tk.Label(
    list_header,
    text="Your Task List",
    font=("Segoe UI", 17, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

task_list_title.pack(side="left")

# Sort Tasks
sort_var = tk.StringVar(value="Default")

sort_combo = ttk.Combobox(
    list_header,
    textvariable=sort_var,
    values=[
        "Default",
        "High Priority",
        "Medium Priority",
        "Low Priority",
        "Due Date"
    ],
    state="readonly",
    font=("Segoe UI", 9),
    width=16
)

sort_combo.pack(side="right", padx=(5, 5), ipady=3)
sort_combo.bind("<<ComboboxSelected>>", sort_tasks)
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


list_frame = tk.Frame(
    task_area,
    bg=DARK_CARD_COLOR if dark_mode else CARD_COLOR
)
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
    bg=DARK_CARD_COLOR if dark_mode else CARD_COLOR,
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
task_container = tk.Frame(
    canvas,
    bg=DARK_CARD_COLOR if dark_mode else CARD_COLOR
)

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

update_task_list()
task_entry.focus()
root.mainloop()
