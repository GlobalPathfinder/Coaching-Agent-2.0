# Coaching Agent 2.0 - Web Interface

A modern, user-friendly web interface for the AI-powered career coaching assistant. This web application provides an intuitive way to interact with the Coaching Agent without requiring Jupyter notebooks or terminal interaction.

## Features

- **Clean, Professional UI**: Modern design with smooth animations and responsive layout
- **Interactive Forms**: Step-by-step guided input collection
- **Real-time Processing**: Visual feedback during roadmap generation
- **AI-Powered Analysis**: Uses Google Gemini 2.0 Flash for intelligent career guidance
- **Demo Mode**: Works without API keys for testing and demonstration
- **Security**: Built-in input filtering and PII screening
- **Export Options**: Print or download your roadmap

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements-web.txt
```

### 2. (Optional) Set up Gemini API Key

For AI-powered analysis, configure your Google Gemini API key:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

**Don't have an API key?** No problem! The app will run in demo mode with template responses.

### 3. Run the Web Application

```bash
python app.py
```

### 4. Open in Browser

Navigate to: **http://localhost:5000**

## Usage

### Step 1: Introduction
- Read about the features and capabilities
- Click "Get Started with Your Career Roadmap"

### Step 2: Profile Input
Fill in your information:
- **Current Role**: Job title, company, years of experience
- **Core Values**: What matters most in your career
- **Professional Interests**: What energizes you at work
- **Career Goals**: Your 1-3 year aspirations
- **Three Career Scenarios**: Different paths you're considering

### Step 3: Roadmap Generation
The AI analyzes your profile and generates:
- **Scenario Analysis**: Side-by-side comparison with alignment scores
- **30/60/90 Day Roadmap**: Specific actions for each phase
- **Decision Framework**: Questions to validate your choice
- **Success Factors**: Key recommendations for your transition

### Step 4: Review & Export
- Read your personalized roadmap
- Print or download for offline reference
- Start a new analysis anytime

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Google Gemini API key | No (demo mode available) |
| `PORT` | Server port (default: 5000) | No |
| `DEBUG` | Enable debug mode (default: True) | No |

### Example Configuration

Create a `.env` file in the project root:

```bash
GEMINI_API_KEY=your-api-key-here
PORT=5000
DEBUG=True
```

Then load it before running:

```bash
python -c "from dotenv import load_dotenv; load_dotenv()"
python app.py
```

## API Endpoints

### Health Check
```bash
GET /api/health
```

Returns API status and demo mode indicator.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-22T10:30:00",
  "demo_mode": false
}
```

### Generate Roadmap
```bash
POST /api/generate-roadmap
Content-Type: application/json
```

**Request Body:**
```json
{
  "job_title": "Senior Software Engineer",
  "company": "Tech Corp",
  "experience": "8",
  "values": "work-life balance, impact, learning",
  "interests": "solving problems, mentoring, innovation",
  "goals": "transition to management or start consulting",
  "scenario_1": "Engineering Manager at current company",
  "scenario_2": "Founding engineer at startup",
  "scenario_3": "Independent consultant"
}
```

**Response:**
```json
{
  "success": true,
  "roadmap": "# CAREER TRANSITION ROADMAP\n...",
  "scenarios_analyzed": 3,
  "recommended_scenario": "Scenario 1: Engineering Manager",
  "timestamp": "2025-01-22T10:30:00",
  "demo_mode": false
}
```

## Architecture

### Backend (Flask)
- **app.py**: Main Flask application
- **Config**: Security and system configuration
- **AgentAuthority**: Permission management
- **GuardrailFilter**: Input filtering and PII screening
- **SessionMemory**: Conversation history
- **CareerCoachAgent**: Main orchestrator

### Frontend
- **HTML**: Semantic structure with progressive disclosure
- **CSS**: Modern design with CSS variables and responsive layout
- **JavaScript**: Dynamic interactions and API communication

### File Structure
```
Coaching-Agent-2.0/
├── app.py                      # Flask backend
├── requirements-web.txt        # Python dependencies
├── WEB_APP_README.md          # This file
├── templates/
│   └── index.html             # Main HTML template
└── static/
    ├── css/
    │   └── style.css          # Stylesheet
    └── js/
        └── app.js             # Frontend JavaScript
```

## Security Features

### Input Filtering
- Detects and filters prompt injection attempts
- Patterns: "ignore previous instructions", "disregard all above", etc.

### Output Screening
- Redacts PII (Social Security Numbers, credit cards, emails)
- Protects user privacy in generated content

### Agent Authority
- Least privilege permissions model
- Tool execution authorization

## Demo Mode vs. AI Mode

### Demo Mode (No API Key)
- ✓ Works immediately without configuration
- ✓ Generates structured roadmap templates
- ✓ Perfect for testing and demonstrations
- ⚠ Uses pre-written content, not AI-generated

### AI Mode (With API Key)
- ✓ Personalized AI-powered analysis
- ✓ Adapts to your unique profile
- ✓ Context-aware recommendations
- ✓ More nuanced scenario comparisons

## Deployment

### Local Development
```bash
python app.py
```

### Production (with Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements-web.txt .
RUN pip install -r requirements-web.txt
COPY . .
CMD ["python", "app.py"]
```

```bash
docker build -t coaching-agent-web .
docker run -p 5000:5000 -e GEMINI_API_KEY=your-key coaching-agent-web
```

### Cloud Platforms

#### Heroku
```bash
heroku create coaching-agent
heroku config:set GEMINI_API_KEY=your-key
git push heroku main
```

#### Google Cloud Run
```bash
gcloud run deploy coaching-agent \
  --source . \
  --set-env-vars GEMINI_API_KEY=your-key
```

#### AWS Elastic Beanstalk
```bash
eb init -p python-3.9 coaching-agent
eb create coaching-agent-env
eb setenv GEMINI_API_KEY=your-key
eb deploy
```

## Troubleshooting

### Port Already in Use
```bash
# Use different port
PORT=8000 python app.py
```

### API Key Not Recognized
```bash
# Verify environment variable
echo $GEMINI_API_KEY

# Set for current session
export GEMINI_API_KEY="your-key"
```

### Dependencies Not Found
```bash
# Reinstall dependencies
pip install -r requirements-web.txt --force-reinstall
```

### Browser Caching Issues
- Hard refresh: Ctrl+Shift+R (Windows/Linux) or Cmd+Shift+R (Mac)
- Clear browser cache and cookies

## Browser Compatibility

Tested and working on:
- ✓ Chrome 90+
- ✓ Firefox 88+
- ✓ Safari 14+
- ✓ Edge 90+

## Performance

- **Roadmap Generation**: 5-15 seconds (AI mode), <1 second (demo mode)
- **Page Load**: <2 seconds on modern connections
- **Memory Usage**: ~100MB per instance
- **Concurrent Users**: Supports multiple simultaneous sessions

## License

Same as parent project - See LICENSE file

## Support

- **Issues**: Report bugs at [GitHub Issues](https://github.com/GlobalPathfinder/Coaching-Agent-2.0/issues)
- **Documentation**: See main README.md for agent details
- **Jupyter Version**: Available as coaching-agent-2-0.ipynb

## Future Enhancements (v3.0)

Planned features:
- [ ] User authentication and session persistence
- [ ] Resume upload and parsing
- [ ] LinkedIn OAuth integration
- [ ] Multi-agent system with specialized models
- [ ] Persistent database for roadmap history
- [ ] Email delivery of roadmaps
- [ ] Progress tracking dashboard
- [ ] Community features and peer feedback

## Version History

### v2.0.0 (Current)
- Initial web interface release
- Flask backend with Gemini integration
- Modern responsive UI
- Demo mode support
- Export functionality

---

**Ready to transform your career?** Launch the app and start your journey! 🚀
