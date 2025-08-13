# app/api.py
from flask import Blueprint, request, jsonify
from app.worker import message_queue, message_counter, MAX_DAILY_MESSAGES

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "queue_size": message_queue.qsize(),
        "messages_sent_today": message_counter
    })

@api_bp.route('/send', methods=['POST'])
def queue_message():
    """Queue a message to be sent"""
    data = request.json
    
    if not data or 'to_number' not in data or 'message' not in data:
        return jsonify({"error": "Missing required fields"}), 400
    
    # Add message to queue
    message_queue.put({
        "to_number": data["to_number"],
        "message": data["message"]
    })
    
    return jsonify({
        "status": "queued",
        "queue_position": message_queue.qsize(),
        "estimated_send_time": f"Within {message_queue.qsize() // 7 + 1} minutes"
    })

@api_bp.route('/bulk', methods=['POST'])
def bulk_send():
    """Queue multiple messages at once"""
    data = request.json
    
    if not data or 'messages' not in data or not isinstance(data['messages'], list):
        return jsonify({"error": "Invalid format"}), 400
    
    queued_count = 0
    for msg in data['messages']:
        if 'to_number' in msg and 'message' in msg:
            message_queue.put({
                "to_number": msg["to_number"],
                "message": msg["message"]
            })
            queued_count += 1
    
    return jsonify({
        "status": "queued",
        "messages_queued": queued_count,
        "total_queue_size": message_queue.qsize()
    })

@api_bp.route('/status', methods=['GET'])
def get_status():
    """Get system status"""
    return jsonify({
        "queue_size": message_queue.qsize(),
        "messages_sent_today": message_counter,
        "remaining_quota": MAX_DAILY_MESSAGES - message_counter,
        "health": "healthy"
    })