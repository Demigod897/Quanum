"""
01 - Your First Quantum Circuit
================================
This script introduces the basic building blocks of quantum computing with Qiskit:
- Creating a quantum circuit
- Adding quantum gates (Hadamard, CNOT)
- Adding measurements
- Viewing the circuit as a diagram

No simulation is performed here -- we just build and visualize the circuit.
"""

from qiskit import QuantumCircuit

# ============================================================================
# WHAT IS A QUBIT?
# A qubit (quantum bit) is the fundamental unit of quantum information.
# Unlike a classical bit that is either 0 or 1, a qubit can be in a
# "superposition" -- a combination of both 0 and 1 simultaneously.
# When we measure a qubit, it collapses to either 0 or 1.
# ============================================================================

# Create a quantum circuit with 2 qubits and 2 classical bits.
# - Qubits hold quantum information (can be in superposition).
# - Classical bits store measurement results (always 0 or 1).
qc = QuantumCircuit(2, 2)

# ============================================================================
# QUANTUM GATES
# Gates are operations that manipulate qubits. Think of them like logic gates
# in classical computing, but for quantum states.
# ============================================================================

# Hadamard gate (H) on qubit 0:
# Takes |0> and puts it into an equal superposition of |0> and |1>.
# After this gate, measuring qubit 0 gives 0 or 1 with 50% probability each.
qc.h(0)

# CNOT gate (CX) with control=qubit 0, target=qubit 1:
# If the control qubit is |1>, it flips the target qubit.
# If the control qubit is |0>, it does nothing to the target.
# This gate creates ENTANGLEMENT between the two qubits.
qc.cx(0, 1)

# ============================================================================
# MEASUREMENT
# Measurement collapses the quantum state to a classical outcome (0 or 1).
# We measure qubit 0 into classical bit 0, and qubit 1 into classical bit 1.
# ============================================================================
qc.measure([0, 1], [0, 1])

# ============================================================================
# VISUALIZE THE CIRCUIT
# ============================================================================

print("=" * 50)
print("YOUR FIRST QUANTUM CIRCUIT")
print("=" * 50)
print()
print("This circuit creates a Bell state -- an entangled")
print("pair of qubits. Here's what it looks like:")
print()

# print(qc) gives a text-mode ASCII art representation of the circuit.
# Reading the diagram:
#   - Each horizontal line is a qubit (q_0, q_1) or classical bit (c)
#   - Gates are shown as boxes or symbols on the lines
#   - H = Hadamard gate
#   - CX = CNOT gate (shown as a dot on control, + on target)
#   - Arrows pointing down = measurement
print(qc)

print()
print("How to read this circuit (left to right):")
print("  1. q_0 starts in state |0>")
print("  2. H gate puts q_0 into superposition (50% |0>, 50% |1>)")
print("  3. CNOT entangles q_0 and q_1")
print("  4. Both qubits are measured into classical bits")
print()
print("The result? Qubits are ENTANGLED:")
print("  - If q_0 measures 0, q_1 will ALWAYS be 0")
print("  - If q_0 measures 1, q_1 will ALWAYS be 1")
print("  - You'll never see 01 or 10!")
print()
print("Run 02_single_qubit_gates.py next to learn about individual gates.")
