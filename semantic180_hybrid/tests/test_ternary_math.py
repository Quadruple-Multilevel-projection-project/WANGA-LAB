import unittest

from semantic180_hybrid.ternary_math import (
    bitmask_from_indices,
    bitwise_and,
    bitwise_xor,
    cube_vertices,
    point_is_on_sphere,
    popcount,
    stereographic_plane_to_sphere,
    ternary_dot,
    ternary_lattice_points,
    ternary_quantize,
)


class HybridMathTests(unittest.TestCase):
    def test_ternary_quantizer(self):
        self.assertEqual(ternary_quantize(0.6, 0.35), 1)
        self.assertEqual(ternary_quantize(-0.6, 0.35), -1)
        self.assertEqual(ternary_quantize(0.35, 0.35), 0)
        self.assertEqual(ternary_quantize(-0.35, 0.35), 0)
        with self.assertRaises(ValueError):
            ternary_quantize(1.0, 0)

    def test_ternary_dot(self):
        self.assertEqual(ternary_dot([1, 0, -1], [1, -1, 1]), 0)
        with self.assertRaises(ValueError):
            ternary_dot([2], [1])

    def test_bitsets(self):
        a = bitmask_from_indices([0, 2, 4])
        b = bitmask_from_indices([2, 3])
        self.assertEqual(popcount(a), 3)
        self.assertEqual(popcount(bitwise_and(a, b)), 1)
        self.assertEqual(popcount(bitwise_xor(a, b)), 3)

    def test_cube_has_eight_extreme_vertices(self):
        vertices = cube_vertices()
        self.assertEqual(len(vertices), 8)
        self.assertEqual(len(set(vertices)), 8)
        self.assertTrue(all(all(axis in (-1, 1) for axis in point) for point in vertices))

    def test_ternary_lattice_has_27_points_and_origin(self):
        points = ternary_lattice_points()
        self.assertEqual(len(points), 27)
        self.assertIn((0, 0, 0), points)

    def test_stereographic_map_lands_on_sphere(self):
        for x, y in [(0, 0), (1, 1), (-2, 0.5), (100, -20)]:
            point = stereographic_plane_to_sphere(x, y, radius=2.5)
            self.assertTrue(point_is_on_sphere(point, radius=2.5))


if __name__ == "__main__":
    unittest.main()
