# 🏥 MediQ - AI Medical Assistant

**MediQ** is an intelligent medical assistant powered by Google's Gemini AI that helps users understand their health concerns through a two-stage conversational process.

## ✨ Features

- **Smart Symptom Analysis**: Users describe their symptoms
- **Intelligent Follow-up Questions**: Agent A generates relevant follow-up questions to understand the condition better
- **Comprehensive Medical Response**: Agent B provides helpful medical advice based on all information gathered
- **Real-time AI Processing**: Powered by Google Gemini 2.5 Flash model
- **User-friendly Interface**: Beautiful, responsive web interface

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Google Gemini API key ([Get one here](https://ai.google.dev))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/MediQ.git
   cd MediQ
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Add your Gemini API key to `.env`:
     ```
     GEMINI_API_KEY=your_actual_api_key_here
     ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the application**
   - Open your browser and navigate to: `http://localhost:5000`

## 📁 Project Structure

```
MediQ/
├── app.py              # Flask application entry point
├── agents.py           # AI agents (Agent A & B) implementation
├── templates/
│   └── index.html      # Frontend UI
├── .env.example        # Example environment configuration
├── .gitignore          # Git ignore rules
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## 🔧 How It Works

### Architecture

```
User Input (Symptoms)
        ↓
    Agent A (Questioner)
        ↓
    Follow-up Question
        ↓
    User Answer
        ↓
    Agent B (Analyzer)
        ↓
    Medical Advice & Next Steps
```

### Agents

**Agent A - Questioner**
- Receives the initial symptom description
- Generates ONE relevant follow-up question
- Focuses on clarifying the patient's condition

**Agent B - Answerer**
- Receives symptom, follow-up question, and answer
- Provides comprehensive medical response
- Recommends next steps
- Emphasizes consulting a healthcare professional

## 🛡️ Security

⚠️ **IMPORTANT**: Never commit your `.env` file to version control!

- API keys are stored in `.env` (ignored by Git)
- Use `.env.example` as a template
- Always use environment variables for sensitive data

## 📦 Dependencies

- **Flask**: Web framework
- **google-genai**: Google Gemini AI client library
- **python-dotenv**: Environment variable management

See `requirements.txt` for complete list.

## 🧪 Testing

To test the API connection directly:

```bash
python test_api.py
```

## 📝 API Endpoints

### GET `/`
Returns the main HTML interface

### POST `/ask`
**Request:**
```json
{
  "symptom": "I have a headache"
}
```

**Response:**
```json
{
  "followup": "How long have you had this headache?"
}
```

### POST `/respond`
**Request:**
```json
{
  "symptom": "I have a headache",
  "followup": "How long have you had this headache?",
  "answer": "For about 3 hours"
}
```

**Response:**
```json
{
  "response": "Based on your information... [medical advice]"
}
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Your Google Gemini API key | Yes |

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment

For production, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## ⚠️ Disclaimer

**MediQ is for informational purposes only and not a substitute for professional medical advice.**

- Always consult with qualified healthcare professionals
- Do not use for emergency medical situations
- Seek immediate medical attention if experiencing severe symptoms
- This tool is not a diagnostic tool

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙋 Support

For issues or questions:
1. Check existing issues on GitHub
2. Create a new issue with detailed description
3. Include error messages and steps to reproduce

## 🔮 Future Enhancements

- [ ] Multi-language support
- [ ] Chat history persistence
- [ ] User authentication
- [ ] Medical history tracking
- [ ] Integration with real medical databases
- [ ] Mobile app version
- [ ] Advanced analytics dashboard

## 📊 Tech Stack

- **Backend**: Python, Flask
- **AI/ML**: Google Gemini 2.5 Flash
- **Frontend**: HTML, CSS, Tailwind CSS, JavaScript
- **Hosting**: Can be deployed on Heroku, AWS, Google Cloud, etc.

---

**Made with ❤️ for health awareness**

Last Updated: April 2026
