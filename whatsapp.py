import os
import uuid
import threading
import time
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

whatsapp_bp = Blueprint('whatsapp', __name__)

# Global dictionary to store running processes
running_processes = {}

# Upload folder for message files
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), '..', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if the uploaded file is a text file"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'txt'

def whatsapp_automation_worker(phone_number, target, haters_name, speed, message_file_path, unique_key):
    """
    Worker function that simulates WhatsApp automation
    This is a placeholder - you would implement actual WhatsApp automation here
    """
    try:
        # Read messages from file
        with open(message_file_path, 'r', encoding='utf-8') as f:
            messages = f.readlines()
        
        messages = [msg.strip() for msg in messages if msg.strip()]
        
        if not messages:
            print(f"No messages found in file for process {unique_key}")
            return
        
        print(f"Starting WhatsApp automation for {target} with {len(messages)} messages")
        print(f"Process ID: {unique_key}")
        print(f"Delay: {speed} seconds between messages")
        
        message_count = 0
        while unique_key in running_processes and running_processes[unique_key]['status'] == 'running':
            for message in messages:
                if unique_key not in running_processes or running_processes[unique_key]['status'] != 'running':
                    break
                
                # Replace placeholder with haters name
                formatted_message = message.replace("{name}", haters_name)
                
                # Simulate sending message (replace with actual WhatsApp automation)
                print(f"Sending to {target}: {formatted_message}")
                message_count += 1
                
                # Update process info
                if unique_key in running_processes:
                    running_processes[unique_key]['messages_sent'] = message_count
                    running_processes[unique_key]['last_message'] = formatted_message
                
                # Wait for specified delay
                time.sleep(int(speed))
        
        # Mark process as completed
        if unique_key in running_processes:
            running_processes[unique_key]['status'] = 'completed'
            print(f"Process {unique_key} completed. Total messages sent: {message_count}")
    
    except Exception as e:
        print(f"Error in automation worker {unique_key}: {str(e)}")
        if unique_key in running_processes:
            running_processes[unique_key]['status'] = 'error'
            running_processes[unique_key]['error'] = str(e)

@whatsapp_bp.route('/connect', methods=['POST'])
def connect():
    """Start WhatsApp automation process"""
    try:
        # Get form data
        phone_number = request.form.get('phoneNumber')
        target = request.form.get('target')
        haters_name = request.form.get('hatersName')
        speed = request.form.get('speed')
        
        # Validate required fields
        if not all([phone_number, target, haters_name, speed]):
            return "❌ All fields are required!", 400
        
        # Validate speed
        try:
            speed_int = int(speed)
            if speed_int < 1:
                return "❌ Speed must be at least 1 second!", 400
        except ValueError:
            return "❌ Invalid speed value!", 400
        
        # Handle file upload
        if 'messageFile' not in request.files:
            return "❌ No message file uploaded!", 400
        
        file = request.files['messageFile']
        if file.filename == '':
            return "❌ No file selected!", 400
        
        if not allowed_file(file.filename):
            return "❌ Only .txt files are allowed!", 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(UPLOAD_FOLDER, unique_filename)
        file.save(file_path)
        
        # Generate unique key for this process
        unique_key = str(uuid.uuid4())[:8]
        
        # Store process information
        running_processes[unique_key] = {
            'status': 'running',
            'phone_number': phone_number,
            'target': target,
            'haters_name': haters_name,
            'speed': speed,
            'file_path': file_path,
            'messages_sent': 0,
            'last_message': '',
            'start_time': time.time()
        }
        
        # Start automation in a separate thread
        thread = threading.Thread(
            target=whatsapp_automation_worker,
            args=(phone_number, target, haters_name, speed, file_path, unique_key)
        )
        thread.daemon = True
        thread.start()
        
        response_message = f"""✅ WhatsApp Automation Started!

📱 Phone: {phone_number}
🎯 Target: {target}
👤 Name: {haters_name}
⏱️ Delay: {speed} seconds

🔑 Stop Key: {unique_key}

⚠️ Save this stop key to stop the process later!"""
        
        return response_message, 200
        
    except Exception as e:
        return f"❌ Error starting automation: {str(e)}", 500

@whatsapp_bp.route('/stop', methods=['POST'])
def stop():
    """Stop WhatsApp automation process"""
    try:
        data = request.get_json()
        unique_key = data.get('uniqueKey')
        
        if not unique_key:
            return jsonify({'message': '❌ Stop key is required!'}), 400
        
        if unique_key not in running_processes:
            return jsonify({'message': '❌ Invalid stop key or process not found!'}), 404
        
        # Stop the process
        if running_processes[unique_key]['status'] == 'running':
            running_processes[unique_key]['status'] = 'stopped'
            
            # Clean up uploaded file
            file_path = running_processes[unique_key].get('file_path')
            if file_path and os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except:
                    pass
            
            messages_sent = running_processes[unique_key].get('messages_sent', 0)
            
            # Remove from running processes
            del running_processes[unique_key]
            
            return jsonify({
                'message': f'✅ Process stopped successfully! Total messages sent: {messages_sent}'
            }), 200
        else:
            status = running_processes[unique_key]['status']
            return jsonify({
                'message': f'ℹ️ Process is already {status}!'
            }), 200
            
    except Exception as e:
        return jsonify({'message': f'❌ Error stopping process: {str(e)}'}), 500

@whatsapp_bp.route('/status/<unique_key>', methods=['GET'])
def get_status(unique_key):
    """Get status of a running process"""
    if unique_key not in running_processes:
        return jsonify({'message': 'Process not found'}), 404
    
    process_info = running_processes[unique_key]
    return jsonify({
        'status': process_info['status'],
        'messages_sent': process_info.get('messages_sent', 0),
        'last_message': process_info.get('last_message', ''),
        'target': process_info.get('target', ''),
        'running_time': int(time.time() - process_info.get('start_time', 0))
    }), 200

