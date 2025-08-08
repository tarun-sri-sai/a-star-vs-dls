import sys
from search_algorithms import graph_writer
from search_algorithms import algorithm
from graph_visualization import graph_generator
from graph_visualization import graph_coloring
from graph_visualization import png_maker


def is_valid(vertex):
    return isinstance(vertex, int) and 1 <= vertex <= 26


def parse_arguments():
    if len(sys.argv) != 4:
        print('Enter no. of vertices for 3 graphs')
        sys.exit()

    vertices = [int(x) for x in sys.argv[1:]]

    if len(vertices) > len(set(vertices)):
        print('No. of vertices must be unique')
        sys.exit()

    if any(not is_valid(x) for x in vertices):
        print('No. of vertices should be integers in the range 1 to 26')
        sys.exit()

    return vertices


def main():
    graph_writer.write_graph(parse_arguments())
    algorithm.run_algorithms()

    graph_generator.generate_graphs()
    graph_coloring.color_graphs()
    png_maker.make_png()


if __name__ == '__main__':
    main()
