# QubitAI – Generative AI-Powered Quantum Assistance System

An interactive Django + Qiskit web platform featuring:
- **Interactive Quantum Explainer Home**: Coin-toss superposition, 8×6 rat-puzzle maze, $2^N$ qubit explorer, entanglement & wave interference canvases, and quantum hardware breakdown.
- **AI Quantum Copilot**: Natural language Q&A and Qiskit circuit generation with dynamic real-life analogies, classical vs. quantum showdowns, and live algorithm visualizers.
- **Cloud Quantum Simulator & Noise Lab**: 6 algorithm presets, interactive 2-qubit gate builder, noise models, and statevector probability histograms.
- **Circuit Studio, Optimizer, Learning Center & Workspace**: Full researcher dashboard and circuit management tools.

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
