"""
04 - All Four Bell States
==========================
There are exactly FOUR maximally entangled states of two qubits, called
the Bell states. They form a complete basis for 2-qubit entanglement.

  |Phi+> = (|00> + |11>) / sqrt(2)    -- qubits always AGREE
  |Phi-> = (|00> - |11>) / sqrt(2)    -- qubits always AGREE (different phase)
  |Psi+> = (|01> + |10>) / sqrt(2)    -- qubits always DISAGREE
  |Psi-> = (|01> - |10>) / sqrt(2)    -- qubits always DISAGREE (different phase)

This script builds all four and compares their measurement outcomes.
"""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler


def create_bell_state(name):
    """Create one of the four Bell states.

    The construction uses a simple pattern:
      1. Optionally apply X gates to flip qubits from |0> to |1>
      2. Apply H gate to qubit 0 (creates superposition)
      3. Apply CNOT gate (entangles the qubits)

    The X gates before H+CNOT determine WHICH Bell state we get:
      - No X gates    -> |Phi+> = (|00> + |11>) / sqrt(2)
      - X on qubit 0  -> |Phi-> = (|00> - |11>) / sqrt(2)
      - X on qubit 1  -> |Psi+> = (|01> + |10>) / sqrt(2)
      - X on both     -> |Psi-> = (|01> - |10>) / sqrt(2)

    Args:
        name: One of 'phi_plus', 'phi_minus', 'psi_plus', 'psi_minus'

    Returns:
        A QuantumCircuit implementing the requested Bell state with measurements.
    """
    qc = QuantumCircuit(2)

    if name == "phi_plus":
        # |Phi+> = (|00> + |11>) / sqrt(2)
        # No X gates needed -- start from |00>
        pass
    elif name == "phi_minus":
        # |Phi-> = (|00> - |11>) / sqrt(2)
        # Flip qubit 0 before H to introduce a minus sign
        qc.x(0)
    elif name == "psi_plus":
        # |Psi+> = (|01> + |10>) / sqrt(2)
        # Flip qubit 1 to swap the role of 0 and 1 in the output
        qc.x(1)
    elif name == "psi_minus":
        # |Psi-> = (|01> - |10>) / sqrt(2)
        # Flip both qubits to get anti-correlated with a minus sign
        qc.x(0)
        qc.x(1)

    # Core entangling operation (same for all Bell states)
    qc.h(0)       # Superposition on qubit 0
    qc.cx(0, 1)   # Entangle qubit 0 and qubit 1

    qc.measure_all()
    return qc


# ============================================================================
# BUILD AND SIMULATE ALL FOUR BELL STATES
# ============================================================================

bell_states = {
    "phi_plus":  "|Phi+> = (|00> + |11>)/sqrt(2)",
    "phi_minus": "|Phi-> = (|00> - |11>)/sqrt(2)",
    "psi_plus":  "|Psi+> = (|01> + |10>)/sqrt(2)",
    "psi_minus": "|Psi-> = (|01> - |10>)/sqrt(2)",
}

sampler = StatevectorSampler(seed=42)
all_results = {}

for name, formula in bell_states.items():
    qc = create_bell_state(name)

    print("=" * 55)
    print(f"  {formula}")
    print("=" * 55)
    print()
    print(qc)

    # Simulate
    job = sampler.run([qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()
    all_results[name] = counts

    # Display results with visual bars
    total = sum(counts.values())
    for bitstring in ["00", "01", "10", "11"]:
        count = counts.get(bitstring, 0)
        pct = count / total * 100
        bar = "#" * int(pct / 2)
        print(f"  |{bitstring}> : {count:4d} ({pct:5.1f}%) {bar}")
    print()

# ============================================================================
# COMPARISON SUMMARY
# ============================================================================

print("=" * 55)
print("  COMPARISON SUMMARY")
print("=" * 55)
print()
print(f"{'State':<12} {'|00>':<8} {'|01>':<8} {'|10>':<8} {'|11>':<8} {'Pattern'}")
print("-" * 65)

for name, counts in all_results.items():
    label = name.replace("_", " ").replace("phi", "Phi").replace("psi", "Psi")
    c00 = counts.get("00", 0)
    c01 = counts.get("01", 0)
    c10 = counts.get("10", 0)
    c11 = counts.get("11", 0)

    if c00 > 0 and c11 > 0:
        pattern = "qubits AGREE"
    else:
        pattern = "qubits DISAGREE"

    print(f"  {label:<10} {c00:<8} {c01:<8} {c10:<8} {c11:<8} {pattern}")

print()
print("KEY OBSERVATIONS:")
print("  1. Phi states (Phi+, Phi-) produce CORRELATED outcomes:")
print("     qubits always agree (both 0 or both 1).")
print()
print("  2. Psi states (Psi+, Psi-) produce ANTI-CORRELATED outcomes:")
print("     qubits always disagree (one is 0, the other is 1).")
print()
print("  3. The +/- variants (Phi+ vs Phi-, Psi+ vs Psi-) differ only in")
print("     PHASE. Phase is invisible to standard measurement! Both Phi+ and")
print("     Phi- give the same measurement statistics. To distinguish them,")
print("     you need to apply additional gates before measuring.")
print()
print("Run 05_measurement_deep_dive.py to explore measurement statistics!")
