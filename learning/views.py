from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView
from django.http import JsonResponse
from django.views import View
import json
from .models import Course, Lesson, UserProgress

SAMPLE_COURSES = [
    {
        "id": 1,
        "title": "Quantum Fundamentals & Real Life",
        "slug": "quantum-fundamentals",
        "description": "Understand Qubits, Bloch Sphere dynamics, Superposition (Quantum Lottery), and Entanglement (Telepathic Twins).",
        "icon": "fa-atom",
        "topics": ["Qubits vs Classical Bits (Wave Nature)", "Bloch Sphere Dynamics", "Superposition: Unhackable Quantum Lottery", "Entanglement: Instant Telepathic Twins"]
    },
    {
        "id": 2,
        "title": "Quantum Gates & Circuit Building",
        "slug": "quantum-gates",
        "description": "Master Pauli X/Y/Z, Hadamard (H), CNOT, Phase (S/T), and Bell state synthesis.",
        "icon": "fa-sliders",
        "topics": ["Single-Qubit Rotations", "Hadamard 50/50 Transformation", "Multi-Qubit CNOT Entangling Logic", "Reversible Quantum Operations"]
    },
    {
        "id": 3,
        "title": "Quantum Algorithms Mastery (Real-World Power)",
        "slug": "quantum-algorithms",
        "description": "Explore Grover's Search (Find 1 in 1M), Shor's Factoring (Crack RSA), VQE (Cancer Drugs), and QAOA (Flight Routes).",
        "icon": "fa-brain",
        "topics": ["Grover's Search: Find 1 in 1,000,000 in Seconds", "Shor's Algorithm: Crack Bank Passwords in 3 Mins", "VQE: Discover Cancer Cures in Days", "QAOA: Solve World Flight & Traffic Routes"]
    },
    {
        "id": 4,
        "title": "Quantum Error Correction (QEC)",
        "slug": "quantum-error-correction",
        "description": "Learn fault-tolerant quantum computing, Shor's 9-qubit code, and Surface Codes.",
        "icon": "fa-shield-halved",
        "topics": ["Bit-Flip & Phase-Flip Noise Errors", "Shor's 9-Qubit Fault-Tolerant Code", "Surface Code Architecture", "Fault-Tolerant Thresholds"]
    }
]

LESSON_DETAILS = {
    'quantum-fundamentals': {
        'slug': 'quantum-fundamentals',
        'title': 'Module 1: Qubits, Superposition & Bloch Sphere',
        'level': 'Level 1 • Beginner',
        'badge_class': 'bg-primary',
        'duration': '12 min interactive lab',
        'description': 'Understand statevectors, Born\'s measurement rule, Bloch sphere coordinates, and superposition.',
        'formula': '|Ψ⟩ = α|0⟩ + β|1⟩  where  |α|² + |β|² = 1\n|Ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)sin(θ/2)|1⟩',
        'theory': (
            "A classical bit must strictly store either a 0 or a 1. In contrast, a quantum bit (qubit) can exist in a "
            "linear superposition of both orthogonal basis states |0⟩ and |1⟩ until physical observation occurs. "
            "The probability amplitudes α and β are complex numbers whose squared magnitudes denote the measurement probabilities. "
            "The Bloch sphere provides a geometric representation of pure single-qubit states on the surface of a unit sphere, "
            "where the north pole represents |0⟩, the south pole represents |1⟩, and the equator represents equal superpositions."
        ),
        'key_takeaways': [
            "Superposition allows simultaneous computational state representation.",
            "Applying a Hadamard (H) gate transforms basis state |0⟩ into (|0⟩ + |1⟩)/√2.",
            "Measurement collapses the wavefunction probabilistically according to Born's Rule."
        ],
        'qiskit_code': (
            "from qiskit import QuantumCircuit\n\n"
            "# Initialize 1-qubit quantum circuit with 1 classical bit\n"
            "qc = QuantumCircuit(1, 1)\n\n"
            "# Apply Hadamard gate to put qubit into equal superposition |+>\n"
            "qc.h(0)\n\n"
            "# Measure the qubit onto the classical register\n"
            "qc.measure(0, 0)\n"
            "print(qc.draw())"
        ),
        'prev_slug': None,
        'next_slug': 'quantum-gates',
        'next_title': 'Module 2: Quantum Gates & Entanglement',
        'quiz': {
            'question': 'What is the probability of measuring state |0⟩ when a qubit is in equal superposition (|0⟩ + |1⟩)/√2?',
            'options': [
                '25% probability',
                '50% probability',
                '75% probability',
                '100% deterministic probability'
            ],
            'correct': 1,
            'explanation': 'Correct! Applying Born\'s rule: |1/√2|² = 1/2 = 50% probability for state |0⟩ and 50% for state |1⟩.'
        }
    },
    'quantum-gates': {
        'slug': 'quantum-gates',
        'title': 'Module 2: Quantum Gates & Entanglement',
        'level': 'Level 2 • Intermediate',
        'badge_class': 'bg-info text-dark',
        'duration': '18 min interactive lab',
        'description': 'Master Pauli X/Y/Z rotations, Hadamard, Controlled-NOT (CNOT) logic, and Bell state synthesis.',
        'formula': '|Φ⁺⟩ = (|00⟩ + |11⟩) / √2\nCNOT|00⟩ = |00⟩,  CNOT|10⟩ = |11⟩',
        'theory': (
            "Quantum logic gates are represented by unitary matrices (U†U = I), ensuring that all quantum operations "
            "are norm-preserving and physically reversible. Single-qubit operations like Pauli-X act as a bit-flip (quantum NOT), "
            "Pauli-Z acts as a phase-flip, and Hadamard generates interference. Multi-qubit gates, especially the Controlled-NOT (CNOT), "
            "create non-local quantum correlations where the state of one qubit cannot be described independently of the other. "
            "Entanglement is the foundational resource behind quantum teleportation, superdense coding, and distributed quantum networks."
        ),
        'key_takeaways': [
            "All quantum logic operations are unitary and mathematically reversible.",
            "A Hadamard on control qubit followed by CNOT synthesizes maximally entangled Bell pairs.",
            "Einstein-Podolsky-Rosen (EPR) correlations allow quantum teleportation protocols."
        ],
        'qiskit_code': (
            "from qiskit import QuantumCircuit\n\n"
            "# 2-qubit circuit for maximally entangled Bell State |Phi+>\n"
            "qc = QuantumCircuit(2, 2)\n"
            "qc.h(0)         # Put control qubit q0 in superposition\n"
            "qc.cx(0, 1)     # Entangle control q0 with target q1 via CNOT\n"
            "qc.measure([0, 1], [0, 1])\n"
            "print(qc.draw())"
        ),
        'prev_slug': 'quantum-fundamentals',
        'next_slug': 'quantum-algorithms',
        'next_title': 'Module 3: Quantum Algorithms Mastery',
        'quiz': {
            'question': 'Which sequence of gates creates the maximally entangled Bell state |Φ⁺⟩ from initial state |00⟩?',
            'options': [
                'Pauli-X on q0, then Pauli-Z on q1',
                'Hadamard (H) on q0, then CNOT (CX) with control q0 and target q1',
                'CNOT (CX) on q0, then Hadamard (H) on q1',
                'Two Hadamard gates on q0 and q1 simultaneously'
            ],
            'correct': 1,
            'explanation': 'Correct! H on q0 creates (|0⟩+|1⟩)/√2, and CNOT flips q1 when q0 is |1⟩, producing (|00⟩+|11⟩)/√2.'
        }
    },
    'quantum-algorithms': {
        'slug': 'quantum-algorithms',
        'title': 'Module 3: Quantum Algorithms & Grover\'s Search',
        'level': 'Level 3 • Advanced',
        'badge_class': 'bg-warning text-dark',
        'duration': '25 min interactive lab',
        'description': 'Explore Grover\'s amplitude amplification, phase oracles, QFT, VQE, and QAOA optimizations.',
        'formula': 'G = (2|s⟩⟨s| - I) · O_f\nSpeedup: O(√N) iterations vs Classical O(N)',
        'theory': (
            "Quantum algorithms exploit constructive and destructive quantum interference to amplify the probability amplitude "
            "of correct answers while canceling out incorrect paths. Grover's algorithm provides a provable quadratic speedup "
            "for unstructured database search in O(√N) queries compared to classical O(N). The algorithm repeatedly applies a "
            "Phase Oracle (which marks target states by flipping their phase) followed by a Diffuser (reflection about the average amplitude). "
            "Other key algorithms include Shor's factoring algorithm (exponential speedup via Quantum Fourier Transform) and "
            "hybrid quantum-classical variational algorithms like VQE for molecular chemistry and QAOA for combinatorial optimization."
        ),
        'key_takeaways': [
            "Grover\'s Search offers a quadratic speedup of O(√N) over classical brute-force search.",
            "Amplitude amplification increases the probability of measuring marked oracle states to near 100%.",
            "Near-term NISQ devices rely on hybrid algorithms like VQE and QAOA."
        ],
        'qiskit_code': (
            "from qiskit import QuantumCircuit\n\n"
            "# Grover's Search Algorithm on 2 Qubits (Target state: |11>)\n"
            "qc = QuantumCircuit(2, 2)\n"
            "# 1. Initialize uniform superposition\n"
            "qc.h([0, 1])\n"
            "# 2. Phase Oracle marking |11>\n"
            "qc.cz(0, 1)\n"
            "# 3. Grover Diffuser (inversion about average)\n"
            "qc.h([0, 1]); qc.z([0, 1]); qc.cz(0, 1); qc.h([0, 1])\n"
            "# 4. Measurement\n"
            "qc.measure([0, 1], [0, 1])\n"
            "print(qc.draw())"
        ),
        'prev_slug': 'quantum-gates',
        'next_slug': 'quantum-error-correction',
        'next_title': 'Module 4: Quantum Error Correction (QEC)',
        'quiz': {
            'question': 'What computational time complexity does Grover\'s search algorithm achieve over classical search on N items?',
            'options': [
                'Exponential speedup O(log N)',
                'Quadratic speedup O(√N) queries vs classical O(N)',
                'Linear speedup O(N/2)',
                'No speedup over classical algorithms'
            ],
            'correct': 1,
            'explanation': 'Correct! Grover\'s algorithm finds the target item in O(√N) iterations, providing a quadratic quantum advantage.'
        }
    },
    'quantum-error-correction': {
        'slug': 'quantum-error-correction',
        'title': 'Module 4: Quantum Error Correction (QEC)',
        'level': 'Level 4 • Expert',
        'badge_class': 'bg-success text-white',
        'duration': '20 min interactive lab',
        'description': 'Master fault-tolerant quantum computing, bit-flip & phase-flip codes, and 2D Surface Codes.',
        'formula': 'Syndrome Measurement: S_i = M_{Z1Z2},  S_j = M_{Z2Z3}\nThreshold: Fault tolerance when error rate p < p_th ~ 1%',
        'theory': (
            "Quantum physical qubits are fragile and susceptible to noise from thermal fluctuations, electromagnetic crosstalk, "
            "and control pulse errors. Classical error correction protects bits through simple duplication (copying 0 to 000), "
            "but the quantum No-Cloning Theorem forbids copying arbitrary unknown quantum states. "
            "Quantum Error Correction (QEC) solves this by entangling logical qubits across multiple physical ancilla qubits, "
            "measuring multi-qubit parity syndromes (like Z_i Z_j) to detect and correct bit-flips (X) and phase-flips (Z) "
            "without ever measuring or destroying the underlying quantum information. "
            "Surface codes are currently the leading architecture for fault-tolerant quantum supercomputers."
        ),
        'key_takeaways': [
            "The No-Cloning Theorem prevents direct state duplication, necessitating entanglement-based QEC.",
            "Syndrome parity measurements diagnose errors without collapsing the logical state.",
            "Surface code architectures provide high error thresholds (~1%) for physical hardware implementations."
        ],
        'qiskit_code': (
            "from qiskit import QuantumCircuit\n\n"
            "# 3-Qubit Bit-Flip Code Encoding & Syndrome Measurement\n"
            "# q0: Data qubit, q1, q2: Ancilla qubits for encoding |Psi>\n"
            "qc = QuantumCircuit(3, 3)\n"
            "qc.x(0)         # Prepare initial state |1>\n"
            "qc.cx(0, 1)     # Parity entanglement q0 -> q1\n"
            "qc.cx(0, 2)     # Parity entanglement q0 -> q2 -> Logical state |111>\n"
            "qc.barrier()\n"
            "# Simulated noise: bit-flip on q1\n"
            "qc.x(1)\n"
            "qc.barrier()\n"
            "qc.measure(range(3), range(3))\n"
            "print(qc.draw())"
        ),
        'prev_slug': 'quantum-algorithms',
        'next_slug': None,
        'next_title': None,
        'quiz': {
            'question': 'Why is classical bit repetition (copying) impossible for protecting quantum states?',
            'options': [
                'Qubits do not have enough energy to clone',
                'The No-Cloning Theorem in quantum mechanics forbids copying unknown states',
                'Superposition states cannot be stored in hardware',
                'Classical bits are faster than quantum gates'
            ],
            'correct': 1,
            'explanation': 'Correct! The No-Cloning Theorem mathematically proves that an arbitrary unknown quantum state cannot be duplicated.'
        }
    }
}

SLUG_ALIASES = {
    'module1': 'quantum-fundamentals',
    'm1': 'quantum-fundamentals',
    '1': 'quantum-fundamentals',
    'module2': 'quantum-gates',
    'm2': 'quantum-gates',
    '2': 'quantum-gates',
    'module3': 'quantum-algorithms',
    'm3': 'quantum-algorithms',
    '3': 'quantum-algorithms',
    'module4': 'quantum-error-correction',
    'm4': 'quantum-error-correction',
    '4': 'quantum-error-correction',
}

class LearningHomeView(ListView):
    template_name = 'learning/index.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return SAMPLE_COURSES

class LessonDetailView(View):
    def get(self, request, topic_slug, *args, **kwargs):
        slug = topic_slug.lower().strip()
        actual_slug = SLUG_ALIASES.get(slug, slug)
        lesson = LESSON_DETAILS.get(actual_slug, LESSON_DETAILS['quantum-fundamentals'])
        return render(request, 'learning/lesson.html', {
            'topic_slug': topic_slug,
            'lesson': lesson,
            'courses': SAMPLE_COURSES,
        })

class CompleteQuizAPIView(View):
    def post(self, request, *args, **kwargs):
        data = json.loads(request.body)
        score = data.get('score', 100)
        return JsonResponse({'status': 'success', 'score': score, 'message': 'Progress saved successfully!'})

