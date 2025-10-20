"""
Web demo for Thoughtful's Package Sorter
Provides an interactive interface to test the package sorting algorithm
"""

import os
from flask import Flask, render_template, request, jsonify
from package_sorter import sort

app = Flask(__name__)


@app.route('/')
def index():
    """Render the main demo page."""
    return render_template('index.html')


@app.route('/health')
def health():
    """Health check endpoint for deployment monitoring."""
    return jsonify({'status': 'healthy'}), 200


@app.route('/sort', methods=['POST'])
def sort_package():
    """Handle package sorting requests."""
    if not request.is_json:
        return jsonify({
            'error': 'Content-Type must be application/json'
        }), 400
    
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({
            'error': 'Invalid JSON data'
        }), 400
    
    try:
        required_fields = ['width', 'height', 'length', 'mass']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'error': f'Missing required field: {field}'
                }), 400
        
        width = float(data['width'])
        height = float(data['height'])
        length = float(data['length'])
        mass = float(data['mass'])
        
        if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
            return jsonify({
                'error': 'All dimensions and mass must be positive numbers'
            }), 400
        
        result = sort(width, height, length, mass)
        volume = width * height * length
        is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
        is_heavy = mass >= 20
        
        return jsonify({
            'result': result,
            'volume': f"{volume:,.0f}",
            'is_bulky': is_bulky,
            'is_heavy': is_heavy,
            'width': width,
            'height': height,
            'length': length,
            'mass': mass
        })
    
    except (ValueError, TypeError):
        return jsonify({
            'error': 'Invalid input. Please enter valid numbers.'
        }), 400
    except Exception:
        return jsonify({
            'error': 'An internal error occurred. Please try again.'
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
