import numpy as np
import math

class M4:
    projection_matrix = np.array(
        [[1, 0, 0, 0],
         [0, 1, 0, 0],
         [0, 0, 0, 0],
         [0, 0, 1, 0]])

    def __init__(self, vertices):
        self.vertices = np.hstack([vertices, np.ones((vertices.shape[0], 1))])  # 4x4
        self.projected = None


    @classmethod
    def _x_rotation(cls,angle_in_radians):
        cos = math.cos(angle_in_radians)
        sin = math.sin(angle_in_radians)
        return np.array([[1, 0, 0, 0],
                         [0, cos, -sin, 0],
                         [0, sin, cos, 0],
                         [0, 0, 0, 1]])

    @classmethod
    def _y_rotation(cls, angle_in_radians):
        cos = math.cos(angle_in_radians)
        sin = math.sin(angle_in_radians)
        return np.array([[cos, 0, sin, 0],
                         [0, 1, 0, 0],
                         [-sin, 0, cos, 0],
                         [0, 0, 0, 1]])

    @classmethod
    def _z_rotation(cls, angle_in_radians):
        cos = math.cos(angle_in_radians)
        sin = math.sin(angle_in_radians)
        return np.array([[cos, -sin, 0, 0],
                         [sin, cos, 0, 0],
                         [0, 0, 1, 0],
                         [0, 0, 0, 1]])


    def x_rotate(self, angle_in_radians):
        self.vertices = np.dot(self.vertices, self._x_rotation(angle_in_radians))

    def y_rotate(self, angle_in_radians):
        self.vertices = np.dot(self.vertices, self._y_rotation(angle_in_radians))

    def z_rotate(self, angle_in_radians):
        self.vertices = np.dot(self.vertices, self._z_rotation(angle_in_radians))

    def projection(self):
        self.projected = np.dot(self.vertices, self.projection_matrix)
