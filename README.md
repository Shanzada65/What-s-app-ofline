# WhatsApp Automation Tool

A Flask-based web application for automating WhatsApp message sending with a beautiful cyberpunk-themed interface.

## Features

- 🚀 **Bulk Message Sending**: Send multiple messages with customizable delays
- 📱 **WhatsApp Integration**: Automated messaging to phone numbers or groups
- 🎨 **Modern UI**: Cyberpunk-themed responsive interface
- ⏱️ **Customizable Timing**: Set delays between messages
- 🔑 **Process Control**: Start and stop automation with unique keys
- 📁 **File Upload**: Upload text files containing messages
- 🌐 **Cross-Platform**: Works on desktop and mobile devices

## Installation

### Local Development

1. Clone the repository:
```bash
git clone <your-repo-url>
cd whatsapp_automation
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python src/main.py
```

5. Open your browser and go to `http://localhost:5000`

### Bot Hosting Deployment

This application is ready for deployment on various bot hosting platforms:

#### Heroku
1. Install Heroku CLI
2. Login to Heroku: `heroku login`
3. Create app: `heroku create your-app-name`
4. Deploy: `git push heroku main`

#### Railway
1. Connect your GitHub repository to Railway
2. Deploy automatically from the dashboard

#### Render
1. Connect your GitHub repository to Render
2. Set build command: `pip install -r requirements.txt`
3. Set start command: `python src/main.py`

## Usage

### Starting Automation

1. **Phone Number**: Enter your WhatsApp phone number
2. **Target**: Enter the target phone number or group ID
3. **Haters Name**: Enter a name that will replace `{name}` placeholder in messages
4. **Delay**: Set delay in seconds between messages (minimum 1 second)
5. **Message File**: Upload a `.txt` file containing your messages

### Message File Format

Create a text file with one message per line. Use `{name}` as a placeholder:

```
Hello {name}! How are you today?
{name}, this is an automated message.
Hope you're doing well, {name}!
```

### Stopping Automation

Use the unique stop key provided when starting the automation to stop the process.

## API Endpoints

- `POST /api/connect` - Start automation process
- `POST /api/stop` - Stop automation process
- `GET /api/status/<unique_key>` - Get process status

## File Structure

```
whatsapp_automation/
├── src/
│   ├── static/
│   │   └── index.html          # Frontend interface
│   ├── routes/
│   │   ├── user.py            # User management routes
│   │   └── whatsapp.py        # WhatsApp automation routes
│   ├── models/
│   │   └── user.py            # Database models
│   ├── uploads/               # Uploaded message files
│   └── main.py                # Flask application entry point
├── requirements.txt           # Python dependencies
├── Procfile                   # Process file for deployment
├── runtime.txt               # Python runtime version
├── app.json                  # App configuration for deployment
└── README.md                 # This file
```

## Configuration

### Environment Variables

- `SECRET_KEY`: Flask secret key (auto-generated in deployment)
- `PORT`: Port number (default: 5000)

### File Upload Limits

- Maximum file size: 16MB
- Allowed file types: `.txt`

## Security Notes

⚠️ **Important**: This is a demonstration application. For production use:

1. Implement proper WhatsApp API integration
2. Add user authentication and authorization
3. Implement rate limiting
4. Add input validation and sanitization
5. Use environment variables for sensitive configuration
6. Implement proper error handling and logging

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is for educational purposes. Please ensure compliance with WhatsApp's Terms of Service and local regulations when using automation tools.

## Disclaimer

This tool is for educational and demonstration purposes only. Users are responsible for complying with WhatsApp's Terms of Service and applicable laws. The developers are not responsible for any misuse of this application.

