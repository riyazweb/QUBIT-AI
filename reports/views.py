from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import HttpResponse, JsonResponse
from django.views import View
import csv
import json
from .analytics_service import get_analytics_data

class ReportsHomeView(TemplateView):
    template_name = 'reports/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        analytics = get_analytics_data(date_filter='30d', category_filter='all')
        context['analytics'] = analytics
        context['analytics_json'] = json.dumps(analytics)
        return context

class AnalyticsDataAPIView(View):
    def get(self, request, *args, **kwargs):
        date_filter = request.GET.get('range', '30d')
        category_filter = request.GET.get('category', 'all')
        data = get_analytics_data(date_filter=date_filter, category_filter=category_filter)
        return JsonResponse(data)

class ExportReportAPIView(View):
    def get(self, request, format_type, *args, **kwargs):
        date_filter = request.GET.get('range', '30d')
        category_filter = request.GET.get('category', 'all')
        analytics = get_analytics_data(date_filter=date_filter, category_filter=category_filter)
        summary = analytics['summary']

        if format_type.lower() in ['csv', 'excel']:
            response = HttpResponse(content_type='text/csv')
            filename = f"QuantumAI_Analytics_Report_{date_filter}.csv"
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            
            writer = csv.writer(response)
            writer.writerow(['=========================================================='])
            writer.writerow(['QUANTUMAI ENTERPRISE TELEMETRY & ANALYTICS REPORT'])
            writer.writerow([f'Time Range: {date_filter.upper()}', f'Category Filter: {category_filter.upper()}'])
            writer.writerow(['=========================================================='])
            writer.writerow([])
            
            writer.writerow(['--- EXECUTIVE METRICS SUMMARY ---'])
            writer.writerow(['Metric Name', 'Value', 'Status / Benchmark'])
            writer.writerow(['AI Prompts Synthesized', summary['total_circuits'], 'Active Generation'])
            writer.writerow(['Average Circuit Depth', summary['avg_depth'], 'Qiskit Transpiled'])
            writer.writerow(['Average Gate Count', summary['avg_gate_count'], 'Optimized Gates'])
            writer.writerow(['Average Qubits per Circuit', summary['avg_qubits'], 'Multi-Qubit Entanglement'])
            writer.writerow(['Optimization Depth Savings', summary['avg_depth_reduction'], 'PassManager Reduction'])
            writer.writerow(['Quantum Simulations Executed', summary['total_simulations'], 'Statevector & QASM'])
            writer.writerow(['Total Quantum Shots Executed', summary['total_shots'], 'Cloud Backend Runs'])
            writer.writerow(['Completed Learning Lessons', summary['completed_lessons'], 'Certified Badges'])
            writer.writerow(['Total Platform Users', summary['total_users'], 'Active Accounts'])
            writer.writerow(['System Quantum Fidelity', summary['system_fidelity'], 'Quantum Error Mitigation'])
            writer.writerow([])

            writer.writerow(['--- RECENT TELEMETRY LOGS ---'])
            writer.writerow(['Module', 'Activity / Prompt', 'Metrics & Details', 'Status', 'Timestamp'])
            for log in analytics['telemetry_logs']:
                writer.writerow([log['module'], log['activity'], log['metrics'], log['status'], log['timestamp']])

            return response

        elif format_type.lower() == 'pdf':
            # Printable executive HTML PDF response optimized for browser print-to-pdf download
            html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>QuantumAI Analytics Report - {date_filter.upper()}</title>
    <style>
        body {{ font-family: 'Segoe UI', Helvetica, Arial, sans-serif; color: #0f172a; margin: 30px; line-height: 1.5; }}
        .header {{ border-bottom: 3px solid #00f2fe; padding-bottom: 15px; margin-bottom: 25px; display: flex; justify-content: space-between; align-items: center; }}
        .brand {{ font-size: 24px; font-weight: bold; color: #0f172a; }}
        .brand span {{ color: #7928ca; }}
        .meta {{ font-size: 13px; color: #64748b; text-align: right; }}
        .summary-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 30px; }}
        .card {{ background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 15px; text-align: center; }}
        .card-title {{ font-size: 11px; text-transform: uppercase; color: #64748b; font-weight: 600; margin-bottom: 5px; }}
        .card-value {{ font-size: 22px; font-weight: bold; color: #0f172a; }}
        .card-sub {{ font-size: 11px; color: #16a34a; margin-top: 4px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; font-size: 13px; }}
        th {{ background: #0f172a; color: #ffffff; text-align: left; padding: 10px; }}
        td {{ padding: 10px; border-bottom: 1px solid #e2e8f0; }}
        tr:nth-child(even) {{ background: #f8fafc; }}
        .footer {{ margin-top: 40px; border-top: 1px solid #e2e8f0; padding-top: 15px; font-size: 11px; color: #94a3b8; text-align: center; }}
        @media print {{ body {{ margin: 0; }} }}
    </style>
</head>
<body>
    <div class="header">
        <div class="brand">Atom <span>QuantumAI</span> Executive Telemetry Report</div>
        <div class="meta">
            <div><strong>Time Period:</strong> {date_filter.upper()}</div>
            <div><strong>Generated:</strong> {analytics.get('generated_at', '2026-08-05')}</div>
            <div><strong>Status:</strong> Verified Telemetry Data</div>
        </div>
    </div>

    <h3>Executive Summary Metrics</h3>
    <div class="summary-grid">
        <div class="card">
            <div class="card-title">AI Prompts Synthesized</div>
            <div class="card-value">{summary['total_circuits']}</div>
            <div class="card-sub">Active Quantum AI Pass</div>
        </div>
        <div class="card">
            <div class="card-title">Depth Reduction %</div>
            <div class="card-value">{summary['avg_depth_reduction']}</div>
            <div class="card-sub">Avg PassManager Savings</div>
        </div>
        <div class="card">
            <div class="card-title">Simulations Run</div>
            <div class="card-value">{summary['total_simulations']}</div>
            <div class="card-sub">{summary['total_shots']} Shots Executed</div>
        </div>
        <div class="card">
            <div class="card-title">Learning Lessons</div>
            <div class="card-value">{summary['completed_lessons']}</div>
            <div class="card-sub">Completed & Certified</div>
        </div>
    </div>

    <h3>Detailed Telemetry & Module Activity Logs</h3>
    <table>
        <thead>
            <tr>
                <th>Module</th>
                <th>Activity Description / Prompt</th>
                <th>Performance Metrics</th>
                <th>Execution Status</th>
                <th>Timestamp</th>
            </tr>
        </thead>
        <tbody>"""

            for log in analytics['telemetry_logs']:
                html_content += f"""
            <tr>
                <td><strong>{log['module']}</strong></td>
                <td>{log['activity']}</td>
                <td>{log['metrics']}</td>
                <td><span style="color: #16a34a; font-weight: 600;">{log['status']}</span></td>
                <td>{log['timestamp']}</td>
            </tr>"""

            html_content += """
        </tbody>
    </table>

    <div class="footer">
        Confidential QuantumAI Assistant Executive Report &bull; Generated Automatically by Quantum Telemetry Subsystem &bull; All Rights Reserved
    </div>
    <script>
        window.onload = function() {
            // Auto trigger print dialog if requested
            if (window.location.search.includes('print=true')) {
                window.print();
            }
        }
    </script>
</body>
</html>"""
            response = HttpResponse(html_content, content_type='text/html')
            if request.GET.get('download') == 'true':
                response['Content-Disposition'] = f'attachment; filename="QuantumAI_Executive_Report_{date_filter}.html"'
            return response

        return JsonResponse({'status': 'success', 'message': f'Generated {format_type.upper()} report for timeframe: {date_filter}.'})
