import tkinter as tk
import math

root = tk.Tk()
root.title("Bedroom Interior Layout Visualization")

WIDTH = 800
HEIGHT = 600

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#e8e6df")
canvas.pack()

# ---------------- ROOM ----------------

canvas.create_rectangle(90,90,710,510,width=4)
canvas.create_rectangle(100,100,700,500,fill="#d8b384",outline="black",width=3)

# ---------------- WINDOW ----------------

canvas.create_rectangle(360,90,440,140,fill="#cfcfcf",width=2)

window_left = canvas.create_rectangle(365,95,400,135,fill="#aee1f9")
window_right = canvas.create_rectangle(400,95,435,135,fill="#aee1f9")

canvas.create_line(400,95,400,135,width=2)
canvas.create_line(365,115,435,115,width=2)

# CURTAINS
curtain_left = canvas.create_rectangle(350,90,365,140,fill="#d16ba5")
curtain_right = canvas.create_rectangle(435,90,450,140,fill="#d16ba5")

# ---------------- BED ----------------

canvas.create_rectangle(140,320,300,420,fill="#8fb7c7",outline="black",width=2)
canvas.create_rectangle(150,330,210,360,fill="white")

# ---------------- TABLE ----------------

canvas.create_rectangle(500,320,580,380,fill="#7b4a2e",outline="black",width=2)

# ---------------- LAMP ----------------

canvas.create_rectangle(535,290,545,320,fill="black")
lamp_light = canvas.create_oval(520,260,560,300,fill="gray")
lamp_on = False

# ---------------- WARDROBE ----------------

canvas.create_rectangle(540,150,650,300,fill="#d6c3a5",outline="black",width=2)
canvas.create_line(595,170,595,280,width=3)

# ---------------- CARPET ----------------

canvas.create_rectangle(350,420,480,470,fill="#e8a1a8",outline="black")

# ---------------- DOOR ----------------

hinge_x = 100
hinge_y = 500
door_length = 90

door_angle = 0
door_open = False

door = canvas.create_line(
    hinge_x,
    hinge_y,
    hinge_x + door_length,
    hinge_y,
    width=6,
    fill="#b5651d"
)

# ---------------- FAN (3 BLADES) ----------------

fan_center_x = 400
fan_center_y = 200
fan_radius = 40

fan_angle = 0

# fan rod
canvas.create_line(400,160,400,200,width=5)

fan_blade1 = canvas.create_line(0,0,0,0,width=4)
fan_blade2 = canvas.create_line(0,0,0,0,width=4)
fan_blade3 = canvas.create_line(0,0,0,0,width=4)

# ------------------------------------------------
# ANIMATION FUNCTIONS
# ------------------------------------------------

# DOOR ROTATION
def rotate_door():

    angle = math.radians(door_angle)

    x = hinge_x + door_length * math.cos(angle)
    y = hinge_y - door_length * math.sin(angle)

    canvas.coords(door,hinge_x,hinge_y,x,y)


def animate_door(target):

    global door_angle

    if door_angle != target:

        step = 3 if target > door_angle else -3
        door_angle += step

        rotate_door()

        root.after(20,lambda: animate_door(target))


def toggle_door():

    global door_open

    if door_open:
        animate_door(0)
    else:
        animate_door(90)

    door_open = not door_open


# WINDOW SLIDING
window_open = False

def toggle_window():

    global window_open

    if not window_open:

        canvas.move(window_left,-15,0)
        canvas.move(window_right,15,0)

    else:

        canvas.move(window_left,15,0)
        canvas.move(window_right,-15,0)

    window_open = not window_open


# CURTAIN
curtain_open = False

def toggle_curtain():

    global curtain_open

    if not curtain_open:

        canvas.move(curtain_left,-25,0)
        canvas.move(curtain_right,25,0)

    else:

        canvas.move(curtain_left,25,0)
        canvas.move(curtain_right,-25,0)

    curtain_open = not curtain_open


# FAN ROTATION
def rotate_fan():

    global fan_angle

    fan_angle += 10

    angle1 = math.radians(fan_angle)
    angle2 = math.radians(fan_angle + 120)
    angle3 = math.radians(fan_angle + 240)

    x1 = fan_center_x + fan_radius * math.cos(angle1)
    y1 = fan_center_y + fan_radius * math.sin(angle1)

    x2 = fan_center_x + fan_radius * math.cos(angle2)
    y2 = fan_center_y + fan_radius * math.sin(angle2)

    x3 = fan_center_x + fan_radius * math.cos(angle3)
    y3 = fan_center_y + fan_radius * math.sin(angle3)

    canvas.coords(fan_blade1,fan_center_x,fan_center_y,x1,y1)
    canvas.coords(fan_blade2,fan_center_x,fan_center_y,x2,y2)
    canvas.coords(fan_blade3,fan_center_x,fan_center_y,x3,y3)

    root.after(80,rotate_fan)


# LAMP
def toggle_lamp():

    global lamp_on

    if lamp_on:
        canvas.itemconfig(lamp_light,fill="gray")
    else:
        canvas.itemconfig(lamp_light,fill="yellow")

    lamp_on = not lamp_on


# ------------------------------------------------
# CONTROL BUTTONS
# ------------------------------------------------

control = tk.Frame(root)
control.pack(pady=10)

tk.Button(control,text="Open / Close Door",width=18,command=toggle_door).grid(row=0,column=0,padx=5,pady=5)

tk.Button(control,text="Open / Close Window",width=18,command=toggle_window).grid(row=0,column=1,padx=5,pady=5)

tk.Button(control,text="Open / Close Curtain",width=18,command=toggle_curtain).grid(row=1,column=0,padx=5,pady=5)

tk.Button(control,text="Lamp ON / OFF",width=18,command=toggle_lamp).grid(row=1,column=1,padx=5,pady=5)

tk.Button(control,text="Exit",width=18,command=root.destroy).grid(row=2,column=0,columnspan=2,pady=10)


# START FAN ANIMATION
rotate_fan()

root.mainloop()