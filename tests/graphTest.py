from utils.graph import GraphCalculator

graph = GraphCalculator()

fig = graph.plot(
    "x**2"
)

graph.save(
    fig,
    "quadratic.png"
)

graph.close(fig)

print("Done")