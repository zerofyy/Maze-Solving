from utils.algorithms import *
from utils.maze_solver import MazeSolver
from utils.maze_generator import MazeGenerator
from utils.assets import Coloring


Coloring.init()


if __name__ == '__main__':
    input('... preventing program from starting by waiting for input ...\n'
          '... full-screen the terminal before continuing ...')

    algorithm = {
        'algorithm' : WandererThreaded,
        'args' : {'num_threads' : 4, 'confused' : False}
    }

    mazes = [
        {'maze' : MazeGenerator.generate(size = 22, start_pos = 'random_corner', end_pos = 'random_corner'),
         'max_steps' : 'unlimited', 'num_iterations' : 1},

        {'maze' : MazeGenerator.generate(size = 100, start_pos = 'random_any', end_pos = 'random_corner'),
         'max_steps' : 'unlimited', 'num_iterations' : 1}
    ]

    solver = MazeSolver(
        algorithm_args = algorithm,
        mazes = mazes,
        measure_performance = True,
        wait_after_step = 25,
        show_progress = 'detailed',
        coloring = True
    )

    solver.run(wait_after_iter = True)

    input('... preventing program from stopping by waiting for input ...')
