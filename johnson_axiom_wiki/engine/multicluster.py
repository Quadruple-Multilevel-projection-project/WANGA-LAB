"""Executable sparse multi-cluster neural-network simulation.

This is a small, inspectable neural model: 1,000 recurrent units arranged in
10 teams, with exactly 100,000 trainable directed synapses. Each simulation
step performs weighted message aggregation followed by tanh activation.
The included supervised routing task trains the synaptic weights.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import json
import math
import random
from typing import Dict, Iterable, List, Sequence, Tuple


@dataclass(frozen=True)
class TrafficReport:
    active_sources: int
    messages_sent: int
    active_destinations: int
    intra_team_messages: int
    inter_team_messages: int
    team_flow: Dict[str, int]


class MultiClusterNetwork:
    """Sparse weighted network with explicit team membership and traffic."""

    def __init__(
        self,
        team_count: int = 10,
        units_per_team: int = 100,
        fanout_per_unit: int = 100,
        inter_team_fanout: int = 10,
        seed: int = 180,
    ) -> None:
        if team_count < 2 or units_per_team < 2:
            raise ValueError("at least two teams and two units per team are required")
        if not 0 <= inter_team_fanout <= fanout_per_unit:
            raise ValueError("inter_team_fanout must be between zero and fanout_per_unit")
        total = team_count * units_per_team
        if fanout_per_unit > total - 1:
            raise ValueError("fanout_per_unit cannot exceed the other units")
        if fanout_per_unit - inter_team_fanout > units_per_team - 1:
            raise ValueError("intra-team fanout exceeds available teammates")
        if inter_team_fanout > total - units_per_team:
            raise ValueError("inter-team fanout exceeds available external units")

        self.team_count = team_count
        self.units_per_team = units_per_team
        self.unit_count = total
        self.fanout_per_unit = fanout_per_unit
        self.inter_team_fanout = inter_team_fanout
        self.intra_team_fanout = fanout_per_unit - inter_team_fanout
        self.seed = seed
        self.team_of = tuple(i // units_per_team for i in range(total))

        rng = random.Random(seed)
        self.edges: List[Tuple[int, int]] = []
        self.weights: List[float] = []
        self.edges_by_source: List[List[int]] = [[] for _ in range(total)]
        self.incoming_edges: List[List[int]] = [[] for _ in range(total)]

        for source in range(total):
            source_team = self.team_of[source]
            intra = [
                node for node in range(source_team * units_per_team,
                                       (source_team + 1) * units_per_team)
                if node != source
            ]
            external = [
                node for node in range(total)
                if self.team_of[node] != source_team
            ]
            destinations = (
                rng.sample(intra, self.intra_team_fanout)
                + rng.sample(external, self.inter_team_fanout)
            )
            rng.shuffle(destinations)
            for destination in destinations:
                edge_id = len(self.edges)
                self.edges.append((source, destination))
                self.edges_by_source[source].append(edge_id)
                self.incoming_edges[destination].append(edge_id)
                self.weights.append(rng.uniform(-0.05, 0.05))

        self.parameter_count = len(self.weights)
        if self.parameter_count != total * fanout_per_unit:
            raise AssertionError("synapse/parameter count invariant failed")

        # The supervised demo target is explicit and reproducible. Half of the
        # source units learn an intra-team route; half learn an inter-team route.
        self.teacher_targets: List[int] = []
        for source, edge_ids in enumerate(self.edges_by_source):
            wanted_cross_team = (source % 2 == 1)
            selected = next(
                (self.edges[e][1] for e in edge_ids
                 if (self.team_of[self.edges[e][1]] != self.team_of[source])
                 == wanted_cross_team),
                None,
            )
            if selected is None:
                selected = self.edges[edge_ids[0]][1]
            self.teacher_targets.append(selected)

    def propagate(self, inputs: Sequence[float]) -> Tuple[float, ...]:
        """One weighted message-passing step followed by tanh at each unit."""
        if len(inputs) != self.unit_count:
            raise ValueError(f"expected {self.unit_count} input values")
        sums = [0.0] * self.unit_count
        for edge_id, (source, destination) in enumerate(self.edges):
            value = inputs[source]
            if value:
                sums[destination] += self.weights[edge_id] * value
        return tuple(math.tanh(value) for value in sums)

    def send(self, inputs: Sequence[float]) -> Tuple[Tuple[float, ...], TrafficReport]:
        """Propagate activity and report the actual directed message traffic."""
        if len(inputs) != self.unit_count:
            raise ValueError(f"expected {self.unit_count} input values")
        output = [0.0] * self.unit_count
        team_flow: Dict[str, int] = defaultdict(int)
        active_sources = 0
        messages = 0
        intra = 0
        inter = 0
        for source, activity in enumerate(inputs):
            if activity == 0:
                continue
            active_sources += 1
            source_team = self.team_of[source]
            for edge_id in self.edges_by_source[source]:
                destination = self.edges[edge_id][1]
                output[destination] += self.weights[edge_id] * activity
                messages += 1
                destination_team = self.team_of[destination]
                team_flow[f"{source_team}->{destination_team}"] += 1
                if source_team == destination_team:
                    intra += 1
                else:
                    inter += 1
        activated = tuple(math.tanh(value) for value in output)
        report = TrafficReport(
            active_sources=active_sources,
            messages_sent=messages,
            active_destinations=sum(value != 0.0 for value in activated),
            intra_team_messages=intra,
            inter_team_messages=inter,
            team_flow=dict(sorted(team_flow.items())),
        )
        return activated, report

    def train_routing(self, epochs: int = 20, learning_rate: float = 0.15) -> Dict[str, float]:
        """Train every source's outgoing synapses on a one-hot routing task.

        For each one-hot source signal, its designated teacher destination is
        the positive target and its other outgoing destinations are negatives.
        This is supervised gradient descent on mean squared error.
        """
        if epochs < 1 or learning_rate <= 0:
            raise ValueError("epochs and learning_rate must be positive")

        def source_loss(source: int) -> float:
            edge_ids = self.edges_by_source[source]
            target = self.teacher_targets[source]
            total_loss = 0.0
            for edge_id in edge_ids:
                destination = self.edges[edge_id][1]
                expected = 1.0 if destination == target else 0.0
                prediction = math.tanh(self.weights[edge_id])
                total_loss += (prediction - expected) ** 2
            return total_loss / len(edge_ids)

        initial_loss = sum(source_loss(i) for i in range(self.unit_count)) / self.unit_count
        for _ in range(epochs):
            for source in range(self.unit_count):
                target = self.teacher_targets[source]
                for edge_id in self.edges_by_source[source]:
                    destination = self.edges[edge_id][1]
                    expected = 1.0 if destination == target else 0.0
                    prediction = math.tanh(self.weights[edge_id])
                    gradient = 2.0 * (prediction - expected) * (1.0 - prediction * prediction)
                    self.weights[edge_id] -= learning_rate * gradient

        final_loss = sum(source_loss(i) for i in range(self.unit_count)) / self.unit_count
        correct = 0
        for source in range(self.unit_count):
            best_edge = max(
                self.edges_by_source[source],
                key=lambda edge_id: math.tanh(self.weights[edge_id]),
            )
            if self.edges[best_edge][1] == self.teacher_targets[source]:
                correct += 1
        return {
            "initial_mse": initial_loss,
            "final_mse": final_loss,
            "routing_accuracy": correct / self.unit_count,
            "epochs": float(epochs),
            "learning_rate": learning_rate,
        }

    def route_for(self, source: int) -> Dict[str, object]:
        """Return the strongest learned outgoing route for a source unit."""
        if not 0 <= source < self.unit_count:
            raise IndexError(source)
        edge_id = max(
            self.edges_by_source[source],
            key=lambda item: math.tanh(self.weights[item]),
        )
        destination = self.edges[edge_id][1]
        return {
            "source": source,
            "source_team": self.team_of[source],
            "destination": destination,
            "destination_team": self.team_of[destination],
            "weight": self.weights[edge_id],
            "is_teacher_target": destination == self.teacher_targets[source],
        }

    def topology_report(self) -> Dict[str, object]:
        cross = sum(
            self.team_of[source] != self.team_of[destination]
            for source, destination in self.edges
        )
        return {
            "units": self.unit_count,
            "teams": self.team_count,
            "units_per_team": self.units_per_team,
            "directed_synapses": len(self.edges),
            "trainable_parameters": self.parameter_count,
            "fanout_per_unit": self.fanout_per_unit,
            "intra_team_synapses": len(self.edges) - cross,
            "inter_team_synapses": cross,
            "inter_team_fraction": cross / len(self.edges),
            "seed": self.seed,
        }


def run_demo(epochs: int = 20) -> Dict[str, object]:
    network = MultiClusterNetwork()
    before = network.topology_report()
    training = network.train_routing(epochs=epochs)
    signal = [0.0] * network.unit_count
    signal[1] = 1.0
    _, traffic = network.send(signal)
    return {
        "model": "sparse_multicluster_message_passing",
        "topology": before,
        "training": training,
        "sample_routes": [network.route_for(i) for i in (0, 1, 100, 101, 999)],
        "sample_traffic": {
            "active_sources": traffic.active_sources,
            "messages_sent": traffic.messages_sent,
            "active_destinations": traffic.active_destinations,
            "intra_team_messages": traffic.intra_team_messages,
            "inter_team_messages": traffic.inter_team_messages,
            "team_flow": traffic.team_flow,
        },
        "limitations": [
            "This is a simulated sparse neural network, not a foundation language model.",
            "The routing task is synthetic and validates learning mechanics, not Semantic 180 correctness.",
            "One propagation call performs one message-passing step; recurrent multi-step dynamics are not yet implemented.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_demo(), ensure_ascii=False, indent=2))
