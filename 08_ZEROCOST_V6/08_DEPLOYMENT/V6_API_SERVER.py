"""
FILE: V6_API_SERVER.py
MÔ TẢ: API server cho hệ thống
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/v6/solve', methods=['POST'])
def solve_problem():
    """API endpoint giải bài toán"""
    data = request.json
    problem = data.get('problem')
    
    # Xử lý bài toán
    result = v6_pipeline.process(problem)
    
    return jsonify({
        'success': True,
        'result': result,
        'confidence': result['confidence']
    })
