import tkinter as tk
import time

WIDTH = 600
HEIGHT = 400

class HanoiGUI:
    def __init__(self, root, n=4):
        self.root = root
        self.n = n
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
        self.canvas.pack()

        self.rods_x = [150, 300, 450]
        self.rods = [list(range(n, 0, -1)), [], []]

        self.speed = 0.5
        self.moves = 0

        self.draw_rods()
        self.draw_disks()

        self.button = tk.Button(root, text="Start", command=self.start)
        self.button.pack(pady=10)

    def draw_rods(self):
        for x in self.rods_x:
            self.canvas.create_line(x, 100, x, 350, width=5)

    def draw_disks(self):
        self.canvas.delete("disk")
        colors = ["red", "green", "blue", "orange", "purple"]

        for i in range(3):
            for j, disk in enumerate(self.rods[i]):
                x = self.rods_x[i]
                y = 350 - j * 20
                width = disk * 20

                self.canvas.create_rectangle(
                    x - width, y - 10,
                    x + width, y + 10,
                    fill=colors[disk % len(colors)],
                    tags="disk"
                )

        self.root.update()

    def move_disk(self, from_rod, to_rod):
        disk = self.rods[from_rod].pop()
        self.rods[to_rod].append(disk)

        self.moves += 1
        print(f"Move {self.moves}: {from_rod} → {to_rod}")

        self.draw_disks()
        time.sleep(self.speed)

    def hanoi(self, n, source, auxiliary, destination):
        if n == 1:
            self.move_disk(source, destination)
            return

        self.hanoi(n-1, source, destination, auxiliary)
        self.move_disk(source, destination)
        self.hanoi(n-1, auxiliary, source, destination)

    def start(self):
        self.hanoi(self.n, 0, 1, 2)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Tower of Hanoi GUI")

    app = HanoiGUI(root, n=4)

    root.mainloop()
