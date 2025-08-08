import os
import directory


def write_to(writer, graphs_path, file):
    printed = 'digraph {\n'

    with open(os.path.join(graphs_path, file), 'r') as reader:
        nnodes = int(reader.readline().strip())
        vertices = [chr(0x41 + i) for i in range(nnodes)]

        for vertex in vertices:

            for pair in reader.readline().strip().split():
                if pair == 'None':
                    continue

                neigh, wt = (pair.split(','))
                printed += ('\t' + vertex + ' -> ' + neigh +
                            f' [weight={(100 / float(wt)):.2f}]\n')

    printed += '}'
    writer.write(printed)


def generate_graphs():
    graphs_path = os.path.join('search_algorithms', 'graphs')
    files = os.listdir(graphs_path)

    dots_path = os.path.join('graph_visualization', 'dots')
    directory.make_new_dir(dots_path)

    for file in files:
        with open(
            os.path.join(
                dots_path,
                os.path.splitext(file)[0] + '.dot'
            ),
                'w'
        ) as writer:
            write_to(writer, graphs_path, file)
