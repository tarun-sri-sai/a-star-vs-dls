import os
import directory
from graphviz import Source


def make_png():
    dots_path = os.path.join('graph_visualization', 'dots')
    pngs_path = os.path.join('graph_visualization', 'pngs')

    directory.make_new_dir(pngs_path)

    for file in os.listdir(dots_path):
        file_name = os.path.splitext(file)[0]

        dot_file = os.path.join(dots_path, f'{file_name}.dot')
        png_file = os.path.join(pngs_path, f'{file_name}')

        with open(dot_file, 'r') as f:
            dot_source = f.read()

            src = Source(dot_source)
            src.format = 'png'
            src.render(png_file, cleanup=True)
