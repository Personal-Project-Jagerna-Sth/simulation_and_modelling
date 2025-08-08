import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def get_target_path(n=12):
    # same as your function — omitted here for brevity
    # ... (you can keep your existing code)
    pass

def get_two_floats(prompt, default=None):
    # same as your function
    pass

def get_float(prompt, default=None):
    # same as your function
    pass

def main():
    # For simplicity, use example circular path and default values here:
    n = 12
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    xc, yc, R = 50.0, 50.0, 30.0
    xb = (xc + R * np.cos(t))
    yb = (yc + R * np.sin(t))
    xf = [0.0]
    yf = [0.0]
    vf = 1.0

    fig, ax = plt.subplots(figsize=(8,6))
    ax.set_xlim(min(xb.min(), 0)-10, max(xb.max(), 0)+10)
    ax.set_ylim(min(yb.min(), 0)-10, max(yb.max(), 0)+10)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.set_xlabel('X position')
    ax.set_ylabel('Y position')
    ax.set_title('Pure Pursuit Animation')

    target_line, = ax.plot([], [], 'bo-', label='Target path')
    fighter_line, = ax.plot([], [], 'ro-', label='Fighter path')
    ax.legend()

    target_line.set_data(xb, yb)

    def update(frame):
        if frame == 0:
            xf.clear()
            yf.clear()
            xf.append(0.0)
            yf.append(0.0)
        else:
            dx = xb[frame-1] - xf[-1]
            dy = yb[frame-1] - yf[-1]
            d = np.hypot(dx, dy)
            if d < 10:
                # Fighter caught the target, stop updating
                return fighter_line,
            xf.append(xf[-1] + vf * dx / d)
            yf.append(yf[-1] + vf * dy / d)
        fighter_line.set_data(xf, yf)
        return fighter_line,

    ani = FuncAnimation(fig, update, frames=n+1, interval=500, blit=True, repeat=False)
    plt.show()

if __name__ == "__main__":
    main()
