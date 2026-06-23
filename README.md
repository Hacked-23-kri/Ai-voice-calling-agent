# AI Voice Calling Agent

An intelligent AI-powered Voice Calling Agent that automates phone conversations using Large Language Models (LLMs), Speech Recognition, Text-to-Speech synthesis, and Twilio telephony services.

The system can initiate and receive calls, understand user speech, generate contextual AI responses, convert them to natural speech, and maintain conversation transcripts for analytics and monitoring.

---

## Features

### AI Conversation Engine
- OpenAI GPT integration
- Context-aware conversations
- Multiple agent personalities
- Customer support workflows
- Sales and technical support modes

### Speech Processing
- Speech-to-Text using OpenAI Whisper
- Alternative Google Speech Recognition support
- Text-to-Speech using OpenAI TTS
- Real-time audio processing

### Telephony Integration
- Outbound calling
- Inbound call handling
- Twilio Voice API integration
- Human agent transfer support
- Call lifecycle management

### Call Analytics
- Conversation transcript storage
- Call duration tracking
- Call quality metrics
- Sentiment analysis support
- Follow-up tracking

### Web Dashboard
- Real-time monitoring
- Active call management
- Transcript viewer
- Agent settings panel
- System statistics dashboard

---

## System Architecture
Frontend (React + Vite)
│
├── Dashboard
├── Call Controls
├── Transcript Viewer
└── Settings

↓

Backend (FastAPI)
│
├── API Endpoints
├── AI Agent Service
├── Speech Processing Service
├── Telephony Service
└── Database Layer

↓

External Services
│
├── OpenAI GPT
├── OpenAI Whisper
├── OpenAI TTS
└── Twilio


---

## Tech Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- React Router
- Axios
- Lucide Icons

### Backend
- FastAPI
- SQLAlchemy
- Python

### AI & Speech
- OpenAI GPT
- OpenAI Whisper
- OpenAI Text-to-Speech

### Telephony
- Twilio Voice API

### Database
- SQLite
- PostgreSQL (optional)

---

## Project Structure
voice-calling-agent-main/

├── frontend/
│ ├── src/
│ │ ├── components/
│ │ │ ├── Dashboard.jsx
│ │ │ ├── CallControls.jsx
│ │ │ ├── TranscriptViewer.jsx
│ │ │ └── Settings.jsx
│ │ └── api/
│ └── package.json
│
├── backend/
│ ├── main.py
│ ├── ai_agent.py
│ ├── speech.py
│ ├── telephony.py
│ ├── models.py
│ └── config.py
│
└── README.md

