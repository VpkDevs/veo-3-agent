"""
VEO-3 AUTONOMOUS AGENT - REST API INTERFACE
===========================================
Flask-based REST API for the Veo-3 Agent
Enables web service integration and remote access
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from veo3_agent_core import (
    Veo3AutonomousAgent,
    CharacterProfile,
    ContentDomain,
    create_agent
)
import os
from functools import wraps
from datetime import datetime
import secrets


# ============================================================================
# API CONFIGURATION
# ============================================================================

app = Flask(__name__)
CORS(app)  # Enable CORS for web clients

# Configuration
API_VERSION = "v1"
API_KEY = os.environ.get('VEO3_API_KEY', secrets.token_urlsafe(32))

# Global agent instance
agent = create_agent()

# Request tracking
request_history = []


# ============================================================================
# AUTHENTICATION
# ============================================================================

def require_api_key(f):
    """Decorator to require API key authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check for API key in headers
        api_key = request.headers.get('X-API-Key')
        
        # In development, allow requests without key
        if os.environ.get('VEO3_DEV_MODE') == 'true':
            return f(*args, **kwargs)
        
        if not api_key or api_key != API_KEY:
            return jsonify({
                'error': 'Invalid or missing API key',
                'message': 'Provide API key in X-API-Key header'
            }), 401
        
        return f(*args, **kwargs)
    return decorated_function


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/')
def index():
    """API root - information and documentation"""
    return jsonify({
        'name': 'Veo-3 Autonomous Agent API',
        'version': API_VERSION,
        'status': 'operational',
        'framework': 'https://github.com/snubroot/Veo-3-Meta-Framework',
        'endpoints': {
            'POST /generate': 'Generate Veo-3 prompt',
            'POST /validate': 'Validate existing prompt',
            'POST /explain': 'Explain generated prompt',
            'GET /stats': 'Get performance statistics',
            'GET /health': 'Health check',
            'GET /docs': 'API documentation'
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'agent_operational': True,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/docs')
def docs():
    """API documentation"""
    return jsonify({
        'api_version': API_VERSION,
        'documentation': {
            'generate': {
                'method': 'POST',
                'endpoint': '/generate',
                'description': 'Generate professional Veo-3 video prompt',
                'request_body': {
                    'user_request': 'string (required) - Description of video',
                    'domain': 'string (optional) - corporate|educational|social_media|creative|technical|marketing',
                    'character': 'object (optional) - Custom character profile',
                    'context': 'object (optional) - Additional context (audience, platform, brand)',
                    'explain': 'boolean (optional) - Include explanation'
                },
                'example': {
                    'user_request': 'CEO presenting quarterly results',
                    'domain': 'corporate',
                    'context': {
                        'audience': 'shareholders',
                        'platform': 'youtube'
                    }
                }
            },
            'validate': {
                'method': 'POST',
                'endpoint': '/validate',
                'description': 'Validate existing prompt against Veo-3 standards',
                'request_body': {
                    'prompt': 'string (required) - Prompt text to validate'
                }
            },
            'explain': {
                'method': 'POST',
                'endpoint': '/explain',
                'description': 'Get detailed explanation of prompt components',
                'request_body': {
                    'prompt_result': 'object (required) - Result from /generate'
                }
            },
            'stats': {
                'method': 'GET',
                'endpoint': '/stats',
                'description': 'Get agent performance statistics'
            }
        },
        'authentication': {
            'type': 'API Key',
            'header': 'X-API-Key',
            'note': 'Set VEO3_DEV_MODE=true environment variable to disable authentication in development'
        }
    })


@app.route('/generate', methods=['POST'])
@require_api_key
def generate_prompt():
    """
    Generate Veo-3 prompt from user request
    
    Request body:
    {
        "user_request": "Description of video",
        "domain": "corporate|educational|social_media|creative|technical|marketing",
        "character": {...},  // optional custom character
        "context": {...},    // optional context
        "explain": false     // optional explanation
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or 'user_request' not in data:
            return jsonify({
                'error': 'Missing required field: user_request'
            }), 400
        
        user_request = data['user_request']
        domain = data.get('domain', 'creative')
        character = data.get('character')
        context = data.get('context')
        explain = data.get('explain', False)
        
        # Generate prompt
        result = agent.generate(
            user_request=user_request,
            domain=domain,
            character=character,
            context=context,
            explain=explain
        )
        
        # Track request
        request_history.append({
            'timestamp': datetime.now().isoformat(),
            'user_request': user_request,
            'domain': domain,
            'quality_score': result['validation']['quality_score']
        })
        
        return jsonify({
            'success': True,
            'result': result,
            'api_version': API_VERSION
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/validate', methods=['POST'])
@require_api_key
def validate_prompt():
    """
    Validate an existing prompt
    
    Request body:
    {
        "prompt": "Prompt text to validate"
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'prompt' not in data:
            return jsonify({
                'error': 'Missing required field: prompt'
            }), 400
        
        prompt_text = data['prompt']
        
        # Validate
        validation = agent.validate_prompt(prompt_text)
        
        return jsonify({
            'success': True,
            'validation': validation,
            'api_version': API_VERSION
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/explain', methods=['POST'])
@require_api_key
def explain_prompt():
    """
    Get explanation of a prompt
    
    Request body:
    {
        "prompt_result": {...}  // Result from /generate
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'prompt_result' not in data:
            return jsonify({
                'error': 'Missing required field: prompt_result'
            }), 400
        
        prompt_result = data['prompt_result']
        
        # Generate explanation
        explanation = agent.explain_prompt(prompt_result)
        
        return jsonify({
            'success': True,
            'explanation': explanation,
            'api_version': API_VERSION
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/stats', methods=['GET'])
@require_api_key
def get_stats():
    """Get agent performance statistics"""
    try:
        stats = agent.get_performance_stats()
        
        return jsonify({
            'success': True,
            'statistics': stats,
            'recent_requests': request_history[-10:],  # Last 10 requests
            'api_version': API_VERSION
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


@app.route('/batch', methods=['POST'])
@require_api_key
def batch_generate():
    """
    Batch generation endpoint
    
    Request body:
    {
        "requests": [
            {
                "user_request": "...",
                "domain": "..."
            },
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'requests' not in data:
            return jsonify({
                'error': 'Missing required field: requests'
            }), 400
        
        requests_list = data['requests']
        
        if len(requests_list) > 10:
            return jsonify({
                'error': 'Maximum 10 requests per batch'
            }), 400
        
        results = []
        
        for req in requests_list:
            if 'user_request' not in req:
                results.append({
                    'success': False,
                    'error': 'Missing user_request'
                })
                continue
            
            result = agent.generate(
                user_request=req['user_request'],
                domain=req.get('domain', 'creative'),
                character=req.get('character'),
                context=req.get('context')
            )
            
            results.append({
                'success': True,
                'result': result
            })
        
        return jsonify({
            'success': True,
            'results': results,
            'count': len(results),
            'api_version': API_VERSION
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'Check /docs for available endpoints'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': str(error)
    }), 500


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == '__main__':
    # Configuration
    host = os.environ.get('VEO3_API_HOST', '0.0.0.0')
    port = int(os.environ.get('VEO3_API_PORT', 5000))
    debug = os.environ.get('VEO3_DEBUG', 'false').lower() == 'true'
    
    print("=" * 70)
    print("🎬 VEO-3 AUTONOMOUS AGENT API")
    print("=" * 70)
    print(f"\n🌐 Starting server on http://{host}:{port}")
    print(f"📚 Documentation: http://{host}:{port}/docs")
    
    if os.environ.get('VEO3_DEV_MODE') == 'true':
        print("⚠️  Development mode: API key authentication disabled")
    else:
        print(f"🔑 API Key: {API_KEY}")
        print("   Set VEO3_API_KEY environment variable to use custom key")
    
    print("\n✅ Ready to accept requests\n")
    print("=" * 70 + "\n")
    
    # Start server
    app.run(host=host, port=port, debug=debug)
