"""
05 - Measurement Deep Dive
===========================
Quantum measurement is probabilistic. Running the same circuit multiple times
gives different outcomes each time, but the PROBABILITIES are fixed.

This script explores:
  - How shot count affects result accuracy
  - Statistical convergence to theoretical probabilities
  - Reproducibility with random seeds
"""

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# ============================================================================
# BUILD THE BELL STATE |Phi+>
# We'll use this same circuit throughout to study measurement behavior.
# ============================================================================

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

print("=" * 60)
print("MEASUREMENT DEEP DIVE: Bell State |Phi+>")
print("=" * 60)
print()
print("Circuit:")
print(qc)
print()
print("Theoretical probabilities:")
print("  P(|00>) = 0.5000  (50%)")
print("  P(|11>) = 0.5000  (50%)")
print("  P(|01>) = 0.0000  (0%)")
print("  P(|10>) = 0.0000  (0%)")

# ============================================================================
# EXPERIMENT 1: HOW SHOT COUNT AFFECTS ACCURACY
#
# "Shots" = the number of times the circuit is executed.
# More shots = more accurate estimate of the true probabilities.
# Think of it like flipping a coin: 10 flips might give 7 heads,
# but 10,000 flips will be very close to 50/50.
# ============================================================================

print("\n" + "=" * 60)
print("EXPERIMENT 1: Shot Count vs. Accuracy")
print("=" * 60)

sampler = StatevectorSampler(seed=42)
shot_counts = [10, 100, 1000, 10000]

print(f"\n{'Shots':<10} {'|00> count':<12} {'|11> count':<12} "
      f"{'P(|00>)':<10} {'P(|11>)':<10} {'Error':<10}")
print("-" * 64)

for shots in shot_counts:
    job = sampler.run([qc], shots=shots)
    counts = job.result()[0].data.meas.get_counts()

    c00 = counts.get("00", 0)
    c11 = counts.get("11", 0)
    total = sum(counts.values())

    p00 = c00 / total
    p11 = c11 / total

    # Error = how far the empirical probability is from the theoretical 0.5
    error = abs(p00 - 0.5)

    print(f"{shots:<10} {c00:<12} {c11:<12} "
          f"{p00:<10.4f} {p11:<10.4f} {error:<10.4f}")

print()
print("Observation: As shots increase, the measured probabilities converge")
print("toward the theoretical values (0.5 each). With 10 shots, the results")
print("can be quite noisy. With 10,000 shots, they're very close to 50/50.")

# ============================================================================
# EXPERIMENT 2: RANDOMNESS ACROSS RUNS
#
# With the same number of shots, different runs give different counts.
# This is genuine quantum randomness (simulated here, but real on hardware).
# ============================================================================

print("\n" + "=" * 60)
print("EXPERIMENT 2: Randomness Across Runs (1024 shots each)")
print("=" * 60)

print(f"\n{'Run':<6} {'|00>':<8} {'|11>':<8} {'P(|00>)':<10}")
print("-" * 35)

for run in range(1, 6):
    # Different seed each time to simulate independent runs
    sampler_run = StatevectorSampler(seed=run * 100)
    job = sampler_run.run([qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()

    c00 = counts.get("00", 0)
    c11 = counts.get("11", 0)
    total = sum(counts.values())

    print(f"  {run:<4} {c00:<8} {c11:<8} {c00/total:<10.4f}")

print()
print("Observation: Each run gives slightly different counts, but all are")
print("close to the 50/50 split. This is quantum randomness in action.")

# ============================================================================
# EXPERIMENT 3: REPRODUCIBILITY WITH SEEDS
#
# Setting the same seed guarantees identical results. This is useful for
# debugging and testing, but remember: on REAL quantum hardware, results
# are truly random and cannot be seeded.
# ============================================================================

print("\n" + "=" * 60)
print("EXPERIMENT 3: Reproducibility with Seeds")
print("=" * 60)

print("\nUsing seed=42 three times:")
for i in range(3):
    sampler_fixed = StatevectorSampler(seed=42)
    job = sampler_fixed.run([qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()
    print(f"  Run {i+1}: {counts}")

print()
print("Observation: Same seed = same results every time.")
print("This is a SIMULATOR feature, not a quantum property.")
print("Real quantum hardware produces truly random results.")

# ============================================================================
# WHAT IS A "SHOT" PHYSICALLY?
# ============================================================================

print("\n" + "=" * 60)
print("WHAT IS A 'SHOT'?")
print("=" * 60)
print()
print("On a real quantum computer:")
print("  1. The qubits are initialized to |0>")
print("  2. The quantum gates are applied")
print("  3. The qubits are measured (this is ONE shot)")
print("  4. The process repeats from step 1")
print()
print("Each shot gives ONE outcome (e.g., '00' or '11').")
print("After many shots, we build up a histogram of outcomes.")
print("The histogram approximates the true quantum probabilities.")
print()
print("More shots = better approximation, but slower execution.")
print("Common choices: 1024, 4096, 8192 shots.")
print()
print("Run 06_visualization.py to see circuit diagrams and histograms!")
