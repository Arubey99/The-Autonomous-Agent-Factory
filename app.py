from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from agents.meta_agent import MetaAgent
from agents.orchestrator import Orchestrator
import os

app = Flask(__name__)
CORS(app)

# Initialize agents
meta_agent = MetaAgent()
orchestrator = Orchestrator()

@app.route('/')
def index():
    """Serve the main chat interface."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages."""
    try:
        data = request.json
        message = data.get('message', '')
        mode = data.get('mode', 'qa')  # 'qa' or 'create'
        
        if not message:
            return jsonify({'error': 'No message provided'}), 400
        
        if mode == 'create':
            # Agent creation mode
            result = meta_agent.create_agent(message)
            
            if result['success']:
                response = f"✅ Agent created successfully!\n\nFile: {result['filename']}\nPath: {result['filepath']}\n\n```python\n{result['code']}\n```"
            else:
                response = f"❌ Error creating agent: {result.get('error', 'Unknown error')}"
            
            return jsonify({
                'response': response,
                'agent': 'MetaAgent',
                'success': result.get('success', False)
            })
        else:
            # Q&A mode with existing agents
            result = orchestrator.handle_query(message)
            return jsonify({
                'response': result['response'],
                'agent': result['agent']
            })
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/agents', methods=['GET'])
def list_agents():
    """List all generated agents."""
    try:
        generated_dir = "agents/generated"
        if os.path.exists(generated_dir):
            files = [f for f in os.listdir(generated_dir) if f.endswith('.py')]
            return jsonify({'agents': files})
        return jsonify({'agents': []})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
