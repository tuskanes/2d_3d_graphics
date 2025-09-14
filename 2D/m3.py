import numpy as np

class M3:
    def __init__(self, vertices):
        self.vertices = np.hstack([vertices, np.ones((vertices.shape[0], 1))]) # 3x3


    @classmethod
    def _translation(cls, tx, ty):
        return np.array([
            [1, 0, 0],
            [0, 1, 0],
            [tx, ty, 1],
        ])
    def translate(self, tx, ty):
        self.vertices = np.dot(self.vertices, self._translation(tx, ty))


    @classmethod
    def _scaling(cls, sx, sy):
        return np.array([
            [sx, 0, 0],
            [0, sy, 0],
            [0, 0, 1],
        ])

    def scale(self, sx, sy):
        self.vertices = np.dot(self.vertices, self._scaling(sx, sy))