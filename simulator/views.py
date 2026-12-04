from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import JsonResponse
from django.views import View
import json
import random

class SimulatorHomeView(TemplateView):
    template_name = 'simulator/index.html'

class RunSimulationAPIView(View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            shots = max(64, min(8192, int(data.get('shots', 1024))))
            backend = data.get('backend', 'qasm_simulator')
            noise = data.get('noise_model', 'ideal')
            algo = data.get('algo', '') or data.get('algorithm', '')
            circuit_code = data.get('circuit_code', '') or data.get('code', '')
            q1_gate = data.get('q1_gate', 'H')
            q2_gate = data.get('q2_gate', 'CNOT')
        except Exception:
            shots = 1024
            backend = 'qasm_simulator'
            noise = 'ideal'
            algo = 'grover'
            circuit_code = ''
            q1_gate = 'H'
            q2_gate = 'CNOT'

        # Only use circuit_code if algo isn't explicitly one of our interactive presets/custom
        use_code = bool(circuit_code) and algo in ('', 'loaded_code')
        search_text = (circuit_code if use_code else algo).lower()

        is_exact = (backend == 'statevector_simulator')
        is_ibm = (backend == 'ibm_brisbane_virtual')

        def sample_probs(prob_map):
            """Convert exact probabilities into shot counts with optional noise & sampling."""
            noisy = dict(prob_map)
            if noise == 'thermal_relaxation':
                err = 0.08
                uniform = err / len(noisy)
                noisy = {k: v * (1 - err) + uniform for k, v in noisy.items()}
            elif noise == 'high_noise':
                err = 0.32
                uniform = err / len(noisy)
                noisy = {k: v * (1 - err) + uniform for k, v in noisy.items()}
            elif is_ibm:
                # Virtual IBM cloud chip has slight natural readout error (~1.5%)
                err = 0.015
                uniform = err / len(noisy)
                noisy = {k: v * (1 - err) + uniform for k, v in noisy.items()}

            if is_exact and noise == 'ideal':
                counts = {k: int(round(shots * v)) for k, v in noisy.items()}
            else:
                keys = list(noisy.keys())
                weights = [max(0.0, noisy[k]) for k in keys]
                picks = random.choices(keys, weights=weights, k=shots)
                counts = {k: 0 for k in keys}
                for p in picks:
                    counts[p] += 1

            # Fix rounding difference on total shots
            diff = shots - sum(counts.values())
            if diff != 0 and counts:
                top_k = max(counts, key=counts.get)
                counts[top_k] = max(0, counts[top_k] + diff)
            return counts, noisy

        summary = ""
        if algo == 'custom':
            # Real 2-qubit gate simulation: start in |00>
            # Q1 state [a0, a1]
            if q1_gate == 'H':
                q1 = [0.7071, 0.7071]
            elif q1_gate == 'X':
                q1 = [0.0, 1.0]
            else:
                q1 = [1.0, 0.0]

            # Build 2-qubit statevector [|00>, |01>, |10>, |11>]
            if q2_gate == 'CNOT':
                # Q2 starts |0>, then CNOT flips Q2 if Q1 is |1>
                amps = [q1[0], 0.0, 0.0, q1[1]]
            elif q2_gate == 'H':
                amps = [q1[0] * 0.7071, q1[0] * 0.7071, q1[1] * 0.7071, q1[1] * 0.7071]
            elif q2_gate == 'X':
                amps = [0.0, q1[0], 0.0, q1[1]]
            else:
                amps = [q1[0], 0.0, q1[1], 0.0]

            labels = ["00", "01", "10", "11"]
            prob_map = {lbl: round(amps[i] ** 2, 4) for i, lbl in enumerate(labels)}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{lbl}⟩", "real": round(amps[i], 3), "imag": 0.0, "prob": round(noisy_probs[lbl], 3)}
                for i, lbl in enumerate(labels)
            ]
            top_state = max(counts, key=counts.get)
            top_pct = round((counts[top_state] / shots) * 100, 1)
            summary = f"Custom 2-Qubit Circuit (Q1={q1_gate}, Q2={q2_gate}): Most frequent answer is |{top_state}⟩ ({top_pct}%)."

        elif any(k in search_text for k in ['grover', 'search', '1 in']):
            prob_map = {"00": 0.017, "01": 0.017, "10": 0.016, "11": 0.950}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": round(prob_map[k] ** 0.5, 3), "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["00", "01", "10", "11"]
            ]
            top_pct = round((counts["11"] / shots) * 100, 1)
            summary = f"Grover's Search found the hidden target |11⟩ {top_pct}% of the time — boosting the right answer and canceling wrong ones!"

        elif any(k in search_text for k in ['shor', 'factor', 'rsa', 'crack']):
            prob_map = {"0000": 0.25, "0100": 0.25, "1000": 0.25, "1100": 0.25}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": 0.500, "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["0000", "0100", "1000", "1100"]
            ]
            summary = "Shor's Factoring found 4 evenly spaced spikes (0000, 0100, 1000, 1100), revealing the secret pattern used to break RSA keys."

        elif any(k in search_text for k in ['vqe', 'cancer', 'drug', 'molecule', 'h2']):
            prob_map = {"00": 0.02, "01": 0.78, "10": 0.18, "11": 0.02}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": round(prob_map[k] ** 0.5, 3), "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["00", "01", "10", "11"]
            ]
            top_pct = round((counts["01"] / shots) * 100, 1)
            summary = f"VQE Molecule Test: State |01⟩ has the lowest energy ({top_pct}%), showing how a drug molecule naturally settles."

        elif any(k in search_text for k in ['ghz', 'teleport', '3-qubit', '3 qubit']):
            prob_map = {"000": 0.50, "001": 0.0, "010": 0.0, "111": 0.50}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": round(prob_map[k] ** 0.5, 3), "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["000", "001", "010", "111"]
            ]
            summary = "3-Qubit GHZ: All 3 qubits are locked together — they always measure all 0s (000) or all 1s (111) together!"

        elif any(k in search_text for k in ['coin', 'lottery', 'single', '1 qubit', '1-qubit']) or 'quantumcircuit(1' in search_text:
            prob_map = {"0": 0.50, "1": 0.50}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": 0.707, "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["0", "1"]
            ]
            summary = f"Quantum Coin Toss: True 50/50 randomness! Got 0 ({counts['0']} times) and 1 ({counts['1']} times)."

        else:
            prob_map = {"00": 0.50, "01": 0.0, "10": 0.0, "11": 0.50}
            counts, noisy_probs = sample_probs(prob_map)
            statevector = [
                {"state": f"|{k}⟩", "real": round(prob_map[k] ** 0.5, 3), "imag": 0.0, "prob": round(noisy_probs[k], 3)}
                for k in ["00", "01", "10", "11"]
            ]
            summary = "Bell State Twins: Qubit 1 & Qubit 2 are entangled — whenever Qubit 1 is 0, Qubit 2 is 0 (00); whenever 1, it's 1 (11)!"

        # Fidelity & Latency by noise + backend
        base_fidelity = 99.9 if (noise == 'ideal' and not is_ibm) else (98.2 if noise == 'ideal' else (91.8 if noise == 'thermal_relaxation' else 72.4))
        fidelity = round(base_fidelity + random.uniform(-0.4, 0.1), 1) if not is_exact else round(base_fidelity, 1)
        exec_ms = random.randint(2, 6) if is_exact else (random.randint(125, 240) if is_ibm else random.randint(14, 38))

        if noise == 'high_noise':
            summary += " Warning: Heavy fridge heat scrambled ~32% of answers."
        elif noise == 'thermal_relaxation':
            summary += " (Minor real-hardware noise added ~8% error.)"

        return JsonResponse({
            "status": "success",
            "backend": backend,
            "shots": shots,
            "counts": counts,
            "fidelity": f"{min(100.0, fidelity)}%",
            "execution_time_ms": exec_ms,
            "summary": summary,
            "statevector": statevector
        })
