from django.shortcuts import render
from django.http import JsonResponse
from django.views import View
from django.views.generic import TemplateView
from .services.circuit_builder import generate_circuit_from_prompt
from .models import GeneratedCircuit

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

class AIChatView(TemplateView):
    template_name = 'assistant/chat.html'

@method_decorator(csrf_exempt, name='dispatch')
class GenerateCircuitAPIView(View):
    def post(self, request, *args, **kwargs):
        import json
        try:
            data = json.loads(request.body)
            prompt = data.get('prompt', '').strip()
            history = data.get('history', [])
        except Exception:
            prompt = request.POST.get('prompt', '').strip()
            history = []

        if not prompt:
            return JsonResponse({'error': 'Prompt is required.'}, status=400)

        res = generate_circuit_from_prompt(prompt, history=history)

        circuit_id = None
        try:
            circuit = GeneratedCircuit.objects.create(
                user=request.user if request.user.is_authenticated else None,
                prompt=prompt,
                qiskit_code=res['qiskit_code'],
                explanation=res['explanation'],
                optimization_suggestions=res['optimization_suggestions'],
                gate_count=res['gate_count'],
                circuit_depth=res['circuit_depth'],
                qubit_count=res['qubit_count'],
                execution_cost=res['execution_cost'],
                hardware_compatibility=res['hardware_compatibility']
            )
            circuit_id = circuit.id
        except Exception:
            pass

        return JsonResponse({
            'id': circuit_id,
            'prompt': prompt,
            'real_life_title': res.get('real_life_title', 'Quantum Circuit Algorithm'),
            'real_life_problem': res.get('real_life_problem', ''),
            'real_life_analogy': res.get('real_life_analogy'),
            'showdown': res.get('showdown', {}),
            'visualization': res.get('visualization', {}),
            'qiskit_code': res['qiskit_code'],
            'explanation': res['explanation'],
            'optimization_suggestions': res['optimization_suggestions'],
            'gate_count': res['gate_count'],
            'circuit_depth': res['circuit_depth'],
            'qubit_count': res['qubit_count'],
            'execution_cost': res['execution_cost'],
            'hardware_compatibility': res['hardware_compatibility']
        })
