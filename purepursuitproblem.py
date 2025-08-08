import numpy as np
import matplotlib.pyplot as plt

def get_target_path(n=12):
    xb = []
    yb = []
    print(f"Enter {n} target points as: xb yb   (press Enter to use an example circular path)")
    i = 0
    while i < n:
        s = input(f"Point {i}: ").strip()
        if s == "":
            # example: circular path centered at (50,50) radius 30
            t = np.linspace(0, 2 * np.pi, n, endpoint=False)
            xc, yc, R = 50.0, 50.0, 30.0
            xb = (xc + R * np.cos(t)).tolist()
            yb = (yc + R * np.sin(t)).tolist()
            print("Using example circular target path.")
            return xb, yb
        parts = s.replace(",", " ").split()
        if len(parts) < 2:
            print("Invalid input. Please enter two numbers (xb yb).")
            continue
        try:
            xb.append(float(parts[0]))
            yb.append(float(parts[1]))
        except ValueError:
            print("Invalid numbers. Try again.")
            continue
        i += 1
    return xb, yb

def get_two_floats(prompt, default=None):
    s = input(prompt).strip()
    if s == "" and default is not None:
        return default
    parts = s.replace(",", " ").split()
    while len(parts) < 2:
        s = input("Please enter two numbers separated by space: ").strip()
        parts = s.replace(",", " ").split()
    try:
        return float(parts[0]), float(parts[1])
    except ValueError:
        print("Invalid numbers — using default.")
        return default

def get_float(prompt, default=None):
    s = input(prompt).strip()
    if s == "" and default is not None:
        return default
    while True:
        try:
            return float(s)
        except ValueError:
            s = input("Please enter a valid number: ").strip()

def main():
    print("\nSIMULATION OF PURE PURSUIT PROBLEM IN PYTHON\n")

    xb, yb = get_target_path(12)                     # list of 12 target points
    xf0, yf0 = get_two_floats("Enter fighter initial pos 'xf0 yf0' (Enter for default 0 0): ", default=(0.0, 0.0))
    vf = get_float("Enter fighter velocity vf (Enter for default 1.0): ", default=1.0)

    xf = [xf0]
    yf = [yf0]

    caught = False
    for t in range(len(xb)):
        dx = xb[t] - xf[t]
        dy = yb[t] - yf[t]
        d = np.hypot(dx, dy)   # stable distance

        # handle exact overlap or extremely small distance
        if d < 1e-9:
            print(f"\nCaught at step {t}: distance ~0.0")
            caught = True
            break

        # original C code used d < 10 as the catch threshold
        if d < 10.0:
            print(f"\nCaught at step {t}, distance = {d:.4f}")
            caught = True
            break

        # update fighter position (pure pursuit toward current target point)
        xf.append(xf[t] + vf * dx / d)
        yf.append(yf[t] + vf * dy / d)

    if not caught:
        print("Target Escaped")

    # Plot target and fighter paths
    plt.figure(figsize=(8, 6))
    plt.plot(xb, yb, 'bo-', label='Target path')
    plt.plot(xf, yf, 'ro-', label='Fighter path')
    plt.scatter([xb[0]], [yb[0]], marker='x', s=100, label='Target start')
    plt.scatter([xf[0]], [yf[0]], marker='D', s=100, label='Fighter start')
    plt.xlabel('X position')
    plt.ylabel('Y position')
    plt.title('Pure Pursuit Simulation')
    plt.legend()
    plt.grid(True)
    plt.axis('equal')
    plt.show()

if __name__ == "__main__":
    main()
