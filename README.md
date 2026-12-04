# ⚛️ QubitAI – Generative AI-Powered Quantum Assistance System

> **Turn plain English questions into executable Qiskit 1.0 quantum circuits, live interactive visualizations, and beginner-friendly real-world analogies.**

[![Python](https://img.shields.io/badge/Python-3.11-0066FF?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.0-6929C4?style=flat-square&logo=qiskit&logoColor=white)](https://www.ibm.com/quantum/qiskit)
[![UI](https://img.shields.io/badge/UI-Light%20Studio%20%230066FF-0066FF?style=flat-square)](#)

---

## 🌟 Why QubitAI?

Classical computers process information using **bits** (`0` OR `1`), checking massive search spaces one step at a time. **Quantum computers (QPUs)** use **qubits** that exploit **Superposition**, **Entanglement**, and **Wave Interference** to evaluate $2^N$ possibilities simultaneously—turning years of brute-force computation into milliseconds.

**QubitAI** bridges the gap between complex quantum linear algebra and everyday understanding:
- 🤖 **AI Quantum Copilot**: Answers normal questions naturally in plain English, and generates commented **Qiskit 1.0** code + **4-layer visual cards** when you ask for circuits.
- 🧪 **Cloud Quantum Simulator & Noise Lab**: Run **Grover's Search**, **VQE**, **Shor's Factoring**, **Bell State**, **3-Qubit GHZ**, **Hadamard Coin Toss**, or an **Interactive 2-Qubit Gate Builder** across Ideal, Real Hardware (~8% error), and Warm Fridge (~32% error) noise models.
- 🧩 **Visual Learning Home**: Interactive **Coin Toss**, **8×6 Rat-Puzzle Maze** (sequential vs. parallel flood), **$2^N$ Qubit Slider**, **Entanglement Beam**, **Wave Interference**, and **Inside the Machine** hardware breakdown (`-273°C` Dilution Refrigerator, QPU, Microwave Wires, Control PC).
- ⚡ **Circuit Studio & Optimizer**: Transpile circuits, inspect gate depth & CNOT counts, and track experiments.

---

## 📐 Core Quantum Formulas (Easy-to-Understand Math)

### 1. 🪙 Superposition (The Spinning Coin)
A classical bit is strictly $0$ or $1$. A single qubit exists in a linear combination (superposition) of both $|0\rangle$ and $|1\rangle$ simultaneously:

$$|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$$

Where $\alpha$ and $\beta$ are complex probability amplitudes satisfying the **Normalization Rule** (total probability always equals $100\%$):

$$|\alpha|^2 + |\beta|^2 = 1$$

Applying the **Hadamard Gate ($H$)** to $|0\rangle$ puts a qubit into an equal $50/50$ superposition:

$$H|0\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle), \quad H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

### 2. 📈 Exponential State Scaling ($2^N$ Answers at Once)
Every extra qubit **doubles** the number of states held simultaneously in one wave:

$$\text{Simultaneous States} = 2^N$$

| Qubits ($N$) | Normal PC Slots Needed | Quantum Qubit States ($2^N$) |
| :--- | :--- | :--- |
| $N = 4$ | $16$ | **$16$** |
| $N = 10$ | $1,024$ | **$1,024$** |
| $N = 30$ | $1,073,741,824$ | **$1.07\text{ Billion}$** |
| $N = 50$ | Exceeds normal PC RAM | **$1,125,899,906,842,624$** |

### 3. 🔗 Quantum Entanglement (Linked "Telepathic" Qubits)
Applying a **Hadamard ($H$)** followed by a **CNOT ($CX$)** gate creates a **Bell State**, locking Qubit A and Qubit B together regardless of distance:

$$|\Phi^+\rangle = \frac{|00\rangle + |11\rangle}{\sqrt{2}}$$

- Measuring Qubit A as $|0\rangle$ **instantly** guarantees Qubit B is $|0\rangle$.
- Measuring Qubit A as $|1\rangle$ **instantly** guarantees Qubit B is $|1\rangle$.

### 4. 🔍 Grover's Search Speedup (Needle in a Haystack)
Finding 1 target item among $N$ unsorted records:
- **Classical PC**: Checks one by one $\rightarrow \mathcal{O}(N)$ steps.
- **Quantum Computer (Grover's Algorithm)**: Amplifies the right answer via wave interference $\rightarrow \mathcal{O}(\sqrt{N})$ steps.

$$\text{Optimal Iterations} \approx \frac{\pi}{4}\sqrt{N}$$

### 5. 🧬 VQE Ground-State Energy (Drug Discovery)
The **Variational Quantum Eigensolver (VQE)** finds the minimum energy $E_0$ of a molecule's Hamiltonian $\hat{H}$ using parameterized quantum circuits $|\psi(\theta)\rangle$:

$$E(\theta) = \langle \psi(\theta) | \hat{H} | \psi(\theta) \rangle \ge E_0$$

### 6. 🔐 Shor's Factoring (Period Finding)
Shor's algorithm factors large $N$-bit integers exponentially faster than classical computers by using the **Quantum Fourier Transform (QFT)** to find the period $r$ of:

$$f(x) = a^x \bmod N$$

### 7. 🌡️ Hardware Noise & Quantum Fidelity
Real quantum chips run inside dilution refrigerators cooled to **$-273^\circ\text{C}$ ($15\text{ mK}$)**. Thermal noise depolarizes the ideal density matrix $\rho$ with error rate $p$:

$$\mathcal{E}(\rho) = (1 - p)\rho + \frac{p}{2^N} I$$

---

## 🗂️ Project Architecture

```text
QUBIT-AI/
├── assistant/          # 🤖 AI Quantum Copilot (Groq LLM + Qiskit synthesizer + conversation memory)
├── simulator/          # 🧪 Cloud Quantum Simulator & Noise Lab (/simulator/api/run/)
├── circuits/           # ⚡ Circuit Optimizer & Transpiler PassManager
├── users/              # 👤 Researcher Dashboard, Circuit Studio, Profile, Saved Projects
├── home/               # 🌐 Interactive Explainer Landing Page & Public Routes
├── learning/           # 📚 Quantum Learning Hub & Modules
├── reports/            # 📊 Experiment Analytics & Reports
├── admin_panel/        # 🛡️ Admin Portal
├── static/             # 🎨 White-Mode Design System (design-system.css) & Generated Images
└── templates/          # 🧩 Clean White-Mode Django Templates
```

---

## 🚀 Quick Start (Local Setup)

1. **Clone the repository**
   ```bash
   git clone https://github.com/riyazweb/QUBIT-AI.git
   cd QUBIT-AI
   ```

2. **Create & activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables (`.env`)**
   ```env
   SECRET_KEY=your-django-secret-key
   DEBUG=True
   GROQ_API_KEY=your-groq-api-key
   ```

5. **Run migrations & start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   Open **http://127.0.0.1:8000/** in your browser.

---

## 🛠️ Tech Stack
- **Backend**: Python 3.11, Django 5, Django Allauth
- **Quantum & AI**: Qiskit 1.0, Groq LLM API (`qwen/qwen3.8-27b` / `openai/gpt-oss-120b`)
- **Frontend**: HTML5, Bootstrap 5, Chart.js, WebGL Aurora Shader, HTML5 Canvas Animations, White-Mode Studio UI (`#FFFFFF` + `#0066FF`)

---

## 👨‍💻 Author
**Mohammad Riyaz**
- GitHub: [@riyazweb](https://github.com/riyazweb)
- Email: `mdriyazweb@gmail.com`
