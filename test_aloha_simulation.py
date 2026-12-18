import unittest
from unittest.mock import patch

from aloha_simulation import simulate


class SimulationTests(unittest.TestCase):
    def test_seed_reproduces_throughput(self):
        self.assertEqual(simulate(0.5, 1000, 42), simulate(0.5, 1000, 42))

    @patch("aloha_simulation.random.Random")
    def test_cross_slot_overlap_only_collides_in_pure_aloha(self, rng):
        rng.return_value.expovariate.side_effect = [1.75, 0.5, 2.0]
        self.assertEqual(simulate(1, 2, 42), (0.0, 1.0))

    @patch("aloha_simulation.random.Random")
    def test_arrival_before_window_can_collide_in_pure_aloha(self, rng):
        rng.return_value.expovariate.side_effect = [0.75, 0.5, 2.0]
        self.assertEqual(simulate(1, 1, 42), (0.0, 1.0))
