import turtle
import math
import time

TEXT = "I Love You "
FONT_NAME = "Arial"
FONT_SIZE = 11
SCALE = 15
STEP = 0.08
ANIMATION_SPEED = 0.02
TRAIL_LENGTH = 40
WINDOW_SIZE = 800
BACKGROUND = "black"

wn = turtle.Screen()
wn.setup(WINDOW_SIZE, WINDOW_SIZE)
wn.title("Flowing Heart Text - I Love You ♥")
wn.bgcolor(BACKGROUND)
wn.tracer(0)

pink_gradient = [
    "#FF1493",
    "#FF69B4",
    "#FF91A4",
    "#FFB6C1",
    "#FFC0CB",
    "#FFCCCB",
    "#FFD6E1",
    "#FFE4E1",
]


def heart_point(t):
    x = 16 * (math.sin(t) ** 3)
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x * SCALE, y * SCALE


def heart_derivative(t):
    dx = 48 * (math.cos(t) * (math.sin(t) ** 2))
    dy = -13 * math.sin(t) + 10 * math.sin(2 * t) + 6 * math.sin(3 * t) + 4 * math.sin(4 * t)
    return dx * SCALE, dy * SCALE


heart_points = []
heart_angles = []
t = -math.pi
while t <= math.pi:
    point = heart_point(t)
    dx, dy = heart_derivative(t)
    angle = math.degrees(math.atan2(dy, dx))

    heart_points.append(point)
    heart_angles.append(angle)
    t += STEP


class MovingText:
    def __init__(self, position_index, age=0):
        self.turtle = turtle.Turtle()
        self.turtle.hideturtle()
        self.turtle.penup()
        self.turtle.speed(0)
        self.position_index = position_index
        self.age = age

    def update_and_draw(self, current_frame):
        # حساب الموضع الحالي على القلب
        pos_index = (self.position_index + current_frame) % len(heart_points)
        x, y = heart_points[pos_index]
        angle = heart_angles[pos_index]

        color_index = min(self.age, len(pink_gradient) - 1)
        color = pink_gradient[color_index]

        self.turtle.goto(x, y)
        self.turtle.setheading(angle)
        self.turtle.color(color)
        self.turtle.write(TEXT, align="center", font=(FONT_NAME, FONT_SIZE, "normal"))

        self.age += 1

    def clear(self):
        self.turtle.clear()


moving_texts = []

text_spacing = len(heart_points) // TRAIL_LENGTH
for i in range(TRAIL_LENGTH):
    start_pos = i * text_spacing
    text_obj = MovingText(start_pos, i)
    moving_texts.append(text_obj)

frame = 0
try:
    while True:
        for text in moving_texts:
            text.clear()

        for i, text in enumerate(moving_texts):
            text.age = i % len(pink_gradient)
            text.update_and_draw(frame)

        wn.update()

        frame += 1
        if frame >= len(heart_points):
            frame = 0

        time.sleep(ANIMATION_SPEED)

except KeyboardInterrupt:
    print("تم إيقاف الأنيميشن")

except Exception as e:
    print(f"حدث خطأ: {e}")

finally:
    try:
        for text in moving_texts:
            text.clear()
        wn.exitonclick()
    except:
        pass