
import matplotlib.pyplot as plt

def init_graph(data, title="Visualizació de l'algorisme"):
    plt.ion()
    fig, ax = plt.subplots()
    bars = ax.bar(range(len(data)), data, color="cyan")
    ax.set_title(title)
    ax.set_xlabel("Posició")
    ax.set_ylabel("Valor")
    plt.show()
    return fig, ax, bars

def update_graph(data, bars, delay=0):
    for bar, val in zip(bars, data):
        bar.set_height(val)
    plt.pause(delay)

def end_graph(bars):
    for bar in bars:
        bar.set_color("blue")
    plt.ioff()
    plt.show()


