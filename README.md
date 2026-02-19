# Quantum Computing with Qiskit: Bell States Tutorial

Learn quantum computing fundamentals by building and simulating Bell states -- the simplest examples of quantum entanglement.

## Prerequisites

- Python 3.10 or higher
- Basic Python knowledge

## Setup

```bash
cd /home/k-saikumar/Documents/quanum

# Activate the virtual environment
source .venv/bin/activate

# Verify installation
python -c "import qiskit; print('Qiskit version:', qiskit.__version__)"
```

If you need to recreate the environment:

```bash
python3 -m venv .venv       # or: virtualenv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Learning Path

Run the scripts in order. Each builds on the previous one:

| Script | Topic | What You'll Learn |
|--------|-------|-------------------|
| `01_first_circuit.py` | Circuit basics | Create a circuit, add gates, read circuit diagrams |
| `02_single_qubit_gates.py` | Quantum gates | X (NOT), H (superposition), Z (phase), simulation |
| `03_bell_state_phi_plus.py` | Entanglement | Build \|Phi+\>, two simulation approaches |
| `04_all_bell_states.py` | All Bell states | All four Bell states compared side-by-side |
| `05_measurement_deep_dive.py` | Measurement | Shots, probabilities, statistical convergence |
| `06_visualization.py` | Visualization | Circuit diagrams and histograms as PNG files |

Run any script with:

```bash
python 01_first_circuit.py
```

## Quick Reference

**Qubit**: A quantum bit. Can be |0\>, |1\>, or a superposition of both.

**Gate**: An operation on qubits. Common gates:
- **H** (Hadamard): Creates superposition from |0\>
- **X** (NOT): Flips |0\> to |1\> and vice versa
- **Z** (Phase): Flips the phase of |1\> (invisible to direct measurement)
- **CNOT/CX**: Flips target qubit if control qubit is |1\>; creates entanglement

**Bell State**: A maximally entangled state of two qubits. Four types:
- |Phi+\> = (|00\> + |11\>) / sqrt(2) -- qubits always agree
- |Phi-\> = (|00\> - |11\>) / sqrt(2) -- qubits always agree (different phase)
- |Psi+\> = (|01\> + |10\>) / sqrt(2) -- qubits always disagree
- |Psi-\> = (|01\> - |10\>) / sqrt(2) -- qubits always disagree (different phase)

**Entanglement**: Measuring one qubit instantly determines the other's state. This correlation has no classical equivalent.

## Further Reading

- [Qiskit Documentation](https://docs.quantum.ibm.com/)
- [IBM Quantum Learning](https://learning.quantum.ibm.com/)
