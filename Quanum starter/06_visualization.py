"""
06 - Visualization
===================
This script demonstrates Qiskit's visualization tools:
  - Circuit diagrams (text and matplotlib)
  - Measurement histograms

All matplotlib figures are saved to the figures/ directory as PNG files.
"""

import os

# Use non-interactive backend so this works without a display server
import matplotlib
matplotlib.use("Agg")

from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram

# Create output directory for figures
FIGURES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(FIGURES_DIR, exist_ok=True)


def create_bell_state(name):
    """Create a Bell state circuit (same as 04_all_bell_states.py)."""
    qc = QuantumCircuit(2)
    if name == "phi_minus":
        qc.x(0)
    elif name == "psi_plus":
        qc.x(1)
    elif name == "psi_minus":
        qc.x(0)
        qc.x(1)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()
    return qc


# ============================================================================
# PART 1: CIRCUIT DIAGRAMS
# ============================================================================

print("=" * 55)
print("PART 1: Circuit Diagrams")
print("=" * 55)

bell_names = ["phi_plus", "phi_minus", "psi_plus", "psi_minus"]
display_names = {
    "phi_plus": "|Phi+>",
    "phi_minus": "|Phi->",
    "psi_plus": "|Psi+>",
    "psi_minus": "|Psi->",
}

for name in bell_names:
    qc = create_bell_state(name)
    label = display_names[name]

    # Text-mode circuit diagram (works in any terminal)
    print(f"\n{label} circuit (text mode):")
    print(qc.draw(output="text"))

    # Matplotlib circuit diagram (saved as PNG)
    fig = qc.draw(output="mpl")
    filename = f"{name}_circuit.png"
    filepath = os.path.join(FIGURES_DIR, filename)
    fig.savefig(filepath, dpi=150, bbox_inches="tight")
    matplotlib.pyplot.close(fig)
    print(f"  Saved to: figures/{filename}")

# ============================================================================
# PART 2: SIMULATION AND HISTOGRAMS
# ============================================================================

print("\n" + "=" * 55)
print("PART 2: Measurement Histograms")
print("=" * 55)

sampler = StatevectorSampler(seed=42)
all_counts = {}

for name in bell_names:
    qc = create_bell_state(name)
    job = sampler.run([qc], shots=1024)
    counts = job.result()[0].data.meas.get_counts()
    all_counts[name] = counts

    label = display_names[name]
    print(f"\n{label} measurement results: {counts}")

    # Individual histogram for each Bell state
    fig = plot_histogram(
        counts,
        title=f"Bell State {label} - Measurement Results (1024 shots)",
        figsize=(8, 5),
    )
    filename = f"{name}_histogram.png"
    filepath = os.path.join(FIGURES_DIR, filename)
    fig.savefig(filepath, dpi=150, bbox_inches="tight")
    matplotlib.pyplot.close(fig)
    print(f"  Histogram saved to: figures/{filename}")

# ============================================================================
# PART 3: COMBINED COMPARISON HISTOGRAM
# ============================================================================

print("\n" + "=" * 55)
print("PART 3: Combined Comparison")
print("=" * 55)

# Side-by-side histogram comparing all four Bell states
fig_combined = plot_histogram(
    [all_counts[name] for name in bell_names],
    legend=[display_names[name] for name in bell_names],
    title="All Four Bell States - Measurement Comparison (1024 shots each)",
    figsize=(12, 6),
)
filepath = os.path.join(FIGURES_DIR, "all_bell_states_comparison.png")
fig_combined.savefig(filepath, dpi=150, bbox_inches="tight")
matplotlib.pyplot.close(fig_combined)
print(f"\nCombined histogram saved to: figures/all_bell_states_comparison.png")

# ============================================================================
# SUMMARY
# ============================================================================

print("\n" + "=" * 55)
print("ALL FIGURES SAVED")
print("=" * 55)

print(f"\nGenerated files in {FIGURES_DIR}/:")
for f in sorted(os.listdir(FIGURES_DIR)):
    size_kb = os.path.getsize(os.path.join(FIGURES_DIR, f)) / 1024
    print(f"  {f} ({size_kb:.1f} KB)")

print()
print("To view the figures, open the PNG files in any image viewer.")
print()
print("=" * 55)
print("CONGRATULATIONS!")
print("=" * 55)
print()
print("You've completed the Bell States tutorial! Here's what you learned:")
print("  1. How to create quantum circuits with Qiskit")
print("  2. What quantum gates (H, X, Z, CNOT) do")
print("  3. How to build all four Bell states")
print("  4. How to simulate circuits and interpret measurements")
print("  5. How shot count affects statistical accuracy")
print("  6. How to visualize circuits and results")
print()
print("Next steps:")
print("  - Try modifying the circuits and see what happens")
print("  - Explore 3-qubit entanglement (GHZ states)")
print("  - Add noise models with AerSimulator for realistic simulation")
print("  - Connect to IBM Quantum to run on real quantum hardware")
