"""Snake game built with turtle. Move with the arrow keys or W, A, S and D."""
import random
import turtle

CELL = 20
LIMIT = 280
DELAY_MS = 120
DIRECTIONS = {"Up": (0, CELL), "Down": (0, -CELL), "Left": (-CELL, 0), "Right": (CELL, 0)}
OPPOSITE = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
KEYS = {"w": "Up", "s": "Down", "a": "Left", "d": "Right"}


class SnakeGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Snake Game")
        self.screen.bgcolor("black")
        self.screen.setup(width=620, height=660)
        self.screen.tracer(0)

        self.pen = turtle.Turtle(visible=False)
        self.pen.penup()
        self.pen.color("white")
        self.pen.goto(0, 295)

        self.brush = turtle.Turtle(shape="square", visible=False)
        self.brush.penup()

        self.best = 0
        self.reset()

        self.screen.listen()
        for key, direction in KEYS.items():
            self.screen.onkeypress(lambda d=direction: self.turn(d), key)
        for direction in DIRECTIONS:
            self.screen.onkeypress(lambda d=direction: self.turn(d), direction)

    def reset(self):
        self.snake = [(0, 0)]
        self.direction = None
        self.next_direction = None
        self.food = self.place_food()

    def place_food(self):
        cells = range(-LIMIT, LIMIT + 1, CELL)
        free = [(x, y) for x in cells for y in cells if (x, y) not in self.snake]
        return random.choice(free)

    def turn(self, direction):
        if self.direction is None or direction != OPPOSITE[self.direction]:
            self.next_direction = direction

    def step(self):
        self.direction = self.next_direction
        if self.direction is None:
            return
        dx, dy = DIRECTIONS[self.direction]
        head = (self.snake[0][0] + dx, self.snake[0][1] + dy)
        ate = head == self.food
        body = self.snake if ate else self.snake[:-1]

        if max(abs(head[0]), abs(head[1])) > LIMIT or head in body:
            self.reset()
            return

        self.snake = [head, *body]
        if ate:
            self.best = max(self.best, len(self.snake) - 1)
            self.food = self.place_food()

    def draw(self):
        self.brush.clear()
        self.stamp(self.food, "red")
        for cell in self.snake[1:]:
            self.stamp(cell, "grey")
        self.stamp(self.snake[0], "white")

        self.pen.clear()
        score = len(self.snake) - 1
        self.pen.write(f"Score: {score}   Best: {self.best}", align="center", font=("Arial", 14, "normal"))
        self.screen.update()

    def stamp(self, position, color):
        self.brush.color(color)
        self.brush.goto(position)
        self.brush.stamp()

    def run(self):
        self.step()
        self.draw()
        self.screen.ontimer(self.run, DELAY_MS)


if __name__ == "__main__":
    SnakeGame().run()
    turtle.mainloop()
