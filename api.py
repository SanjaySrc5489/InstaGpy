"""
Instagram User Info API
A simple Flask API that fetches Instagram user information using InstaGPy
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from instagpy import InstaGPy
from instagpy import config
import os

app = Flask(__name__)
CORS(app)

# Enable UTF-8 support for Hindi, Devanagari, and all Unicode characters
app.config['JSON_AS_ASCII'] = False
app.config['JSONIFY_MIMETYPE'] = 'application/json; charset=utf-8'

# Initialize InstaGPy instance
insta = InstaGPy(use_mutiple_account=False, session_ids=None,
                 min_requests=None, max_requests=None)


@app.route('/')
def home():
    """API Home - shows available endpoints"""
    return jsonify({
        'status': 'success',
        'message': 'Instagram User Info API',
        'endpoints': {
            '/user/<username>': 'Get basic user details (id, username, bio, followers, etc)',
            '/user/info/<username>': 'Get detailed user info',
            '/user/id/<username>': 'Get user ID only',
            '/health': 'Health check endpoint'
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'instagram-api'})


@app.route('/user/<username>')
def get_user_basic(username):
    """
    Get basic user details by username
    
    Returns:
        - id
        - username
        - full_name
        - bio
        - is_private
        - is_verified
        - follower_count
        - following_count
        - media_count
        - website
        - profile_pic_url
    """
    try:
        user_data = insta.get_user_basic_details(username)
        
        if user_data is None:
            return jsonify({
                'status': 'error',
                'message': f'User "{username}" not found or account is restricted'
            }), 404
        
        return jsonify({
            'status': 'success',
            'data': user_data
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/user/info/<username>')
def get_user_info(username):
    """
    Get detailed user info by username
    Requires login for more detailed information
    """
    try:
        user_info = insta.get_user_info(username)
        
        if user_info is None:
            return jsonify({
                'status': 'error',
                'message': f'User "{username}" not found or account is restricted'
            }), 404
        
        return jsonify({
            'status': 'success',
            'data': user_info
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/user/id/<username>')
def get_user_id(username):
    """Get user ID by username"""
    try:
        user_id = insta.get_user_id(username)
        
        if user_id is None:
            return jsonify({
                'status': 'error',
                'message': f'User "{username}" not found'
            }), 404
        
        return jsonify({
            'status': 'success',
            'data': {
                'username': username,
                'id': user_id
            }
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


@app.route('/user/data/<int:user_id>')
def get_user_data_by_id(user_id):
    """
    Get detailed user data by user ID
    Includes contact info (email, phone, address) if available
    Note: May require login for full data
    """
    try:
        user_data = insta.get_user_data(user_id)
        
        if user_data is None:
            return jsonify({
                'status': 'error',
                'message': f'User with ID "{user_id}" not found'
            }), 404
        
        return jsonify({
            'status': 'success',
            'data': user_data
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    print(f"""
╔══════════════════════════════════════════════════════════════╗
║            📸 Instagram User Info API                        ║
╠══════════════════════════════════════════════════════════════╣
║  Endpoints:                                                  ║
║  • GET /user/<username>       - Basic user details           ║
║  • GET /user/info/<username>  - Detailed user info           ║
║  • GET /user/id/<username>    - Get user ID                  ║
║  • GET /user/data/<user_id>   - User data by ID              ║
║  • GET /health                - Health check                 ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
