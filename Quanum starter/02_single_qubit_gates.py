"""
02 - Single Qubit Gates
========================
Before jumping into entanglement, let's understand what individual gates do
to a single qubit. We'll explore three fundamental gates:
  - X gate (NOT / bit flip)
  - H gate (Hadamard / superposition)
  - Z gate (phase flip)

For each gate, we build a circuit, simulate it, and look at the results.
"""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# ============================================================================
# HOW SIMULATION WORKS
# StatevectorSampler is a simulator that runs quantum circuits on your
# classical computer. It simulates perfect quantum behavior (no noise).
#
# Key concepts:
#   - "shots" = how many times the circuit is run (like repeating an experiment)
#   - "counts" = how many times each outcome was observed
#   - seed = makes results reproducible (same seed = same random outcomes)
# ============================================================================

sampler = StatevectorSampler(seed=42)

# ============================================================================
# GATE 1: X GATE (NOT / BIT FLIP)
# The X gate flips a qubit: |0> becomes |1>, and |1> becomes |0>.
# It's the quantum equivalent of a classical NOT gate.
# ============================================================================

print("=" * 50)
print("GATE 1: X GATE (NOT / Bit Flip)")
print("=" * 50)

qc_x = QuantumCircuit(1)   # 1 qubit, starting in state |0>
qc_x.x(0)                  # Apply X gate: flips |0> to |1>
qc_x.measure_all()         # measure_all() adds measurements on all qubits

print("\nCircuit:")
print(qc_x)

# Run the simulation with 1024 shots
# - sampler.run([circuit], shots=N) submits the circuit for simulation
# - result[0] gets the first (and only) circuit's result
# - .data.meas accesses the measurement register ("meas" is the default name
#   created by measure_all())
# - .get_counts() returns a dictionary like {'1': 1024}
job = sampler.run([qc_x], shots=1024)
result = job.result()
counts = result[0].data.meas.get_counts()

print(f"\nResults (1024 shots): {counts}")
print("Explanation: The X gate flipped |0> to |1>, so we ALWAYS measure 1.")

# ============================================================================
# GATE 2: H GATE (HADAMARD / SUPERPOSITION)
# The H gate creates a superposition: |0> becomes (|0> + |1>)/sqrt(2).
# This means measuring gives 0 or 1 with equal probability (50% each).
# ============================================================================

print("\n" + "=" * 50)
print("GATE 2: H GATE (Hadamard / Superposition)")
print("=" * 50)

qc_h = QuantumCircuit(1)   # 1 qubit, starting in state |0>
qc_h.h(0)                  # Apply H gate: creates superposition
qc_h.measure_all()

print("\nCircuit:")
print(qc_h)

job = sampler.run([qc_h], shots=1024)
counts = result[0].data.meas.get_counts()
counts = job.result()[0].data.meas.get_counts()

print(f"\nResults (1024 shots): {counts}")
print("Explanation: The H gate creates superposition, so we get roughly")
print("50% '0' and 50% '1'. The exact split varies due to randomness.")

# ============================================================================
# GATE 3: Z GATE (PHASE FLIP)
# The Z gate flips the phase of |1>: |0> stays |0>, |1> becomes -|1>.
# When applied to |0>, it has NO visible effect in measurement!
# Phase is a "hidden" property that only shows up in interference.
# ============================================================================

print("\n" + "=" * 50)
print("GATE 3: Z GATE (Phase Flip)")
print("=" * 50)

qc_z = QuantumCircuit(1)   # 1 qubit, starting in state |0>
qc_z.z(0)                  # Apply Z gate: no visible effect on |0>
qc_z.measure_all()

print("\nCircuit:")
print(qc_z)

job = sampler.run([qc_z], shots=1024)
counts = job.result()[0].data.meas.get_counts()

print(f"\nResults (1024 shots): {counts}")
print("Explanation: The Z gate on |0> does nothing observable. We always get 0.")
print("The Z gate only affects the PHASE of |1>, which is invisible to")
print("simple measurement. Phase matters in multi-gate circuits and interference.")

# ============================================================================
# BONUS: COMBINING H AND Z
# Let's see the Z gate's effect when the qubit IS in superposition.
# H puts it in superposition, then Z flips the phase, then another H
# converts the phase difference back into a measurable difference.
# This is called a "Hadamard sandwich" or "phase kickback."
# ============================================================================

print("\n" + "=" * 50)
print("BONUS: H -> Z -> H (Revealing the Phase Flip)")
print("=" * 50)

qc_hzh = QuantumCircuit(1)
qc_hzh.h(0)    # Superposition: (|0> + |1>)/sqrt(2)
qc_hzh.z(0)    # Phase flip:    (|0> - |1>)/sqrt(2)
qc_hzh.h(0)    # Convert back:  |1>
qc_hzh.measure_all()

print("\nCircuit:")
print(qc_hzh)

job = sampler.run([qc_hzh], shots=1024)
counts = job.result()[0].data.meas.get_counts()

print(f"\nResults (1024 shots): {counts}")
print("Explanation: H-Z-H is equivalent to an X gate! The Z gate's phase")
print("flip, sandwiched between H gates, becomes a bit flip. We always get 1.")
print("This shows that phase IS real -- it just needs the right context to see it.")

print("\n" + "=" * 50)
print("Run 03_bell_state_phi_plus.py next to create your first entangled state!")
print("=" * 50)
