import unittest

from johnson_axiom_wiki.engine.multicluster import MultiClusterNetwork


class MultiClusterNetworkTests(unittest.TestCase):
    def test_default_topology_has_exactly_one_hundred_thousand_parameters(self):
        network = MultiClusterNetwork()
        report = network.topology_report()
        self.assertEqual(1000, report["units"])
        self.assertEqual(10, report["teams"])
        self.assertEqual(100000, report["directed_synapses"])
        self.assertEqual(100000, report["trainable_parameters"])
        self.assertEqual(90000, report["intra_team_synapses"])
        self.assertEqual(10000, report["inter_team_synapses"])

    def test_each_unit_has_exact_fanout_and_both_connection_types(self):
        network = MultiClusterNetwork()
        self.assertTrue(all(len(edges) == 100 for edges in network.edges_by_source))
        self.assertTrue(all(
            sum(network.team_of[network.edges[e][1]] != network.team_of[source]
                for e in edges) == 10
            for source, edges in enumerate(network.edges_by_source)
        ))

    def test_training_reduces_error_and_learns_routes(self):
        network = MultiClusterNetwork(seed=180)
        result = network.train_routing(epochs=20)
        self.assertLess(result["final_mse"], result["initial_mse"])
        self.assertEqual(1.0, result["routing_accuracy"])

    def test_one_active_source_sends_one_hundred_messages(self):
        network = MultiClusterNetwork()
        signal = [0.0] * network.unit_count
        signal[1] = 1.0
        output, report = network.send(signal)
        self.assertEqual(1, report.active_sources)
        self.assertEqual(100, report.messages_sent)
        self.assertEqual(10, report.inter_team_messages)
        self.assertEqual(90, report.intra_team_messages)
        self.assertEqual(100, sum(value != 0.0 for value in output))

    def test_multiple_sources_aggregate_traffic(self):
        network = MultiClusterNetwork()
        signal = [0.0] * network.unit_count
        signal[0] = 1.0
        signal[101] = 0.75
        _, report = network.send(signal)
        self.assertEqual(2, report.active_sources)
        self.assertEqual(200, report.messages_sent)
        self.assertEqual(20, report.inter_team_messages)
        self.assertEqual(180, report.intra_team_messages)

    def test_bad_input_dimension_is_rejected(self):
        network = MultiClusterNetwork()
        with self.assertRaises(ValueError):
            network.propagate([1.0, 0.0])


if __name__ == "__main__":
    unittest.main()
