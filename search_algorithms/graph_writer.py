import directory
import os
import random
from search_algorithms import adjacency_list


def write_graph(n_vertices_list):
    graphs_dir = os.path.join('search_algorithms', 'graphs')
    directory.make_new_dir(graphs_dir)

    for n_vertices in n_vertices_list:
        with open(os.path.join(graphs_dir, f'{n_vertices}_nodes.txt'), 'w') as fwrite:
            print(f'{n_vertices}', file=fwrite)

            vertices = [chr(i + 65) for i in range(n_vertices)]
            adj_list = adjacency_list.generate_random_adjacency_list(
                vertices)
            for _, neighbors in adj_list.items():
                if len(neighbors) == 0:
                    print('None', file=fwrite)
                    continue

                neighbors = ' '.join(f'{k},{v}' for k, v in neighbors.items())
                print(neighbors, file=fwrite)

            start = random.choice(vertices)
            print(f'{start}', file=fwrite)

            while (end := random.choice(vertices)) == start:
                pass
            print(f'{end}', file=fwrite)

            print(f'{random.randint(1, n_vertices)}', file=fwrite)
