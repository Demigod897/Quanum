"""
03 - Bell State |Phi+>
=======================
This script builds the most famous entangled state in quantum computing:
the Bell state |Phi+> = (|00> + |11>) / sqrt(2).

We simulate it using TWO different approaches:
  1. StatevectorSampler -- the modern Qiskit primitives API (recommended)
  2. AerSimulator -- the traditional backend approach (widely used in tutorials)

Both give the same results. Understanding both helps you follow any tutorial.
"""

from qiskit import QuantumCircuit, transpile
from qiskit.primitives import StatevectorSampler
from qiskit_aer import AerSimulator

# ============================================================================
# WHAT IS ENTANGLEMENT?
#
# Entanglement is a quantum phenomenon where two qubits become correlated
# in a way that has no classical equivalent. When qubits are entangled:
#   - Measuring one qubit INSTANTLY determines the other's state
#   - This correlation holds no matter how far apart the qubits are
#   - It's not that we don't know the states -- they literally don't have
#     individual states until measured
#
# THE BELL STATE |Phi+>
#   |Phi+> = (|00> + |11>) / sqrt(2)
#
# This means:
#   - 50% chance of measuring both qubits as 0 (outcome "00")
#   - 50% chance of measuring both qubits as 1 (outcome "11")
#   - 0% chance of "01" or "10" -- the qubits ALWAYS agree
# ============================================================================

# Build the Bell state circuit
qc = QuantumCircuit(2)
qc.h(0)        # Step 1: Put qubit 0 in superposition
qc.cx(0, 1)    # Step 2: Entangle qubit 0 and qubit 1
qc.measure_all()

print("=" * 50)
print("BELL STATE |Phi+> CIRCUIT")
print("=" * 50)
print()
print(qc)
print()
print("Step-by-step state evolution:")
print("  Start:     |00>                       (both qubits are 0)")
print("  After H:   (|0> + |1>)/sqrt(2) x |0>  (qubit 0 in superposition)")
print("           = (|00> + |10>)/sqrt(2)")
print("  After CX:  (|00> + |11>)/sqrt(2)      (CNOT flips qubit 1 when")
print("                                         qubit 0 is |1>)")
print("  This is the Bell state |Phi+>!")

# ============================================================================
# APPROACH 1: StatevectorSampler (Modern Primitives API)
#
# This is the RECOMMENDED way to run circuits in Qiskit 1.x.
# StatevectorSampler simulates the exact quantum state and samples from it.
# ============================================================================

print("\n" + "=" * 50)
print("APPROACH 1: StatevectorSampler (Modern API)")
print("=" * 50)

sampler = StatevectorSampler(seed=42)
job = sampler.run([qc], shots=1024)
result = job.result()
counts_sampler = result[0].data.meas.get_counts()

print(f"\nResults (1024 shots): {counts_sampler}")

total = sum(counts_sampler.values())
for bitstring, count in sorted(counts_sampler.items()):
    pct = count / total * 100
    bar = "#" * int(pct / 2)
    print(f"  |{bitstring}> : {count:4d} ({pct:5.1f}%) {bar}")

# ============================================================================
# APPROACH 2: AerSimulator (Traditional Backend API)
#
# AerSimulator is a high-performance simulator from the qiskit-aer package.
# It supports noise models and other advanced features. The API is slightly
# different: you need to transpile the circuit first, then run on the backend.
# ============================================================================

print("\n" + "=" * 50)
print("APPROACH 2: AerSimulator (Traditional API)")
print("=" * 50)

simulator = AerSimulator()

# Transpile: convert the circuit into gates the backend understands.
# For a simulator this is mostly a no-op, but it's required for real hardware.
compiled_circuit = transpile(qc, simulator)

job_aer = simulator.run(compiled_circuit, shots=1024)
result_aer = job_aer.result()
counts_aer = result_aer.get_counts(compiled_circuit)

print(f"\nResults (1024 shots): {counts_aer}")

total = sum(counts_aer.values())
for bitstring, count in sorted(counts_aer.items()):
    pct = count / total * 100
    bar = "#" * int(pct / 2)
    print(f"  |{bitstring}> : {count:4d} ({pct:5.1f}%) {bar}")

# ============================================================================
# INTERPRETING THE RESULTS
# ============================================================================

print("\n" + "=" * 50)
print("WHAT DO THE RESULTS MEAN?")
print("=" * 50)
print()
print("Both approaches should show roughly the same thing:")
print("  - ~50% of shots give '00' (both qubits measured as 0)")
print("  - ~50% of shots give '11' (both qubits measured as 1)")
print("  - 0 shots give '01' or '10'")
print()
print("This is ENTANGLEMENT in action:")
print("  The qubits don't have individual values until measured.")
print("  But when you DO measure them, they ALWAYS agree.")
print("  This isn't just ignorance -- it's a fundamental property")
print("  of quantum mechanics, confirmed by experiments.")
print()
print("Note: The exact counts differ between runs (quantum randomness!)")
print("but the pattern (only 00 and 11) is always the same.")
print()
print("Run 04_all_bell_states.py next to see all four Bell states!")
