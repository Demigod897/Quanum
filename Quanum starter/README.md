# Quantum Computing Starter - Bell States with Qiskit

Learn quantum computing by building Bell states — the simplest examples of quantum entanglement.

## Setup

```bash
# 1. Go to the project root
cd /home/k-saikumar/Documents/quanum

# 2. Create a virtual environment
python3 -m venv .venv

# 3. Activate it
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run your first script
python "Quanum starter/01_first_circuit.py"
```

> If `python3 -m venv` fails, install `virtualenv` instead:
> `pip3 install --user virtualenv && virtualenv .venv`

## Scripts (run in order)

| # | Script | What you'll learn |
|---|--------|-------------------|
| 1 | `01_first_circuit.py` | Create a circuit, add gates, read diagrams |
| 2 | `02_single_qubit_gates.py` | X, H, Z gates and how to simulate |
| 3 | `03_bell_state_phi_plus.py` | Build your first entangled state |
| 4 | `04_all_bell_states.py` | All four Bell states compared |
| 5 | `05_measurement_deep_dive.py` | Shots, probabilities, statistics |
| 6 | `06_visualization.py` | Circuit diagrams and histograms as PNGs |

## Quick Reference

- **Qubit** — Quantum bit. Can be 0, 1, or both at once (superposition).
- **H gate** — Puts a qubit into superposition.
- **X gate** — Flips 0 to 1 (quantum NOT).
- **CNOT gate** — Entangles two qubits.
- **Bell state** — A maximally entangled pair of qubits.
- **Shots** — Number of times a circuit is run. More shots = more accurate results.
