# ML Tutor System Design

## Overview

An interactive AI-powered tutoring system for learning machine learning mathematics. Runs entirely locally with no deployment requirements.

## Architecture

### Frontend: Next.js React Application

- **Framework**: Next.js 14 with TypeScript
- **Styling**: Tailwind CSS + Shadcn/ui components
- **State Management**: React Query for server state, React Context for UI state
- **Visualizations**: React-Plotly.js for interactive 3D math plots
- **Math Rendering**: React-KaTeX for beautiful equations
- **Animations**: Framer Motion for smooth transitions
- **API Communication**: Simple REST API calls for chat interactions

### Backend: FastAPI Python Server

- **Framework**: FastAPI with async support
- **AI Engine**: Ollama (local) or OpenAI API (fallback)
- **Math Libraries**: NumPy, SciPy, SymPy, Matplotlib
- **REST API**: Simple HTTP endpoints for chat and math operations
- **Data Validation**: Pydantic models
- **CORS**: Enabled for local development

## User Interface Design

### Layout

```
┌─────────────────────────────────────────────────────────┐
│ Header: ML Tutor | Current Topic: Linear Algebra        │
├─────────────────┬───────────────────────────────────────┤
│                 │                                       │
│   Chat Panel    │     Visualization Panel               │
│                 │                                       │
│ - AI messages   │ - Interactive 3D plots               │
│ - User input    │ - Vector operations                   │
│ - Math equations│ - Matrix transformations              │
│ - Step tracking │ - Function graphs                     │
│                 │ - Parameter sliders                   │
│                 │                                       │
├─────────────────┼───────────────────────────────────────┤
│ Topic Selector  │     Code/Calculation Panel            │
│                 │                                       │
│ □ Linear Algebra│ - Generated Python code              │
│ □ Calculus      │ - Step-by-step solutions             │
│ □ Statistics    │ - Interactive examples               │
│ □ Probability   │ - Editable parameters                │
│ □ Optimization  │                                       │
└─────────────────┴───────────────────────────────────────┘
```

### Key Components

#### 1. Chat Interface

- **Conversation Flow**: Socratic questioning approach
- **Message Types**:
  - AI tutor messages with embedded math equations
  - User responses and questions
  - System messages for topic transitions
- **Features**:
  - Message timestamps
  - Conversation history
  - Export chat functionality
  - Loading states during AI responses

#### 2. Interactive Visualization Panel

- **3D Math Plots**: Vector spaces, matrix transformations
- **2D Graphs**: Functions, derivatives, probability distributions
- **Interactive Controls**:
  - Sliders for parameters
  - Click-and-drag for vector manipulation
  - Zoom/pan/rotate for 3D exploration
- **Real-time Updates**: Visualizations update as you learn

#### 3. Code Generation Panel

- **Live Code**: Python snippets generated during tutoring
- **Editable Examples**: Modify parameters and see results
- **Step-by-step Solutions**: Breakdown of complex problems
- **Copy/Export**: Save useful code snippets

#### 4. Topic Navigation

- **Progressive Learning**: Unlock topics as you master previous ones
- **Visual Progress**: Progress bars and completion indicators
- **Quick Access**: Jump between related concepts

## Technical Implementation

### Project Structure

```
ml-tutor/
├── frontend/                 # Next.js React app
│   ├── src/
│   │   ├── app/             # Next.js 14 app router
│   │   │   ├── page.tsx     # Main chat interface
│   │   │   ├── layout.tsx   # Root layout
│   │   │   └── globals.css  # Global styles
│   │   ├── components/      # React components
│   │   │   ├── ui/          # Shadcn/ui components
│   │   │   ├── ChatPanel.tsx
│   │   │   ├── VisualizationPanel.tsx
│   │   │   ├── CodePanel.tsx
│   │   │   └── TopicSelector.tsx
│   │   ├── hooks/           # Custom React hooks
│   │   │   ├── useChat.ts
│   │   │   ├── useVisualization.ts
│   │   │   └── useTutorAPI.ts
│   │   ├── lib/             # Utilities
│   │   │   ├── api.ts       # API client
│   │   │   └── math-utils.ts# Math helper functions
│   │   └── types/           # TypeScript types
│   │       ├── chat.ts
│   │       ├── math.ts
│   │       └── api.ts
│   ├── package.json
│   ├── tailwind.config.js
│   ├── next.config.js
│   └── tsconfig.json
├── backend/                  # FastAPI Python server
│   ├── main.py              # FastAPI app entry point
│   ├── agents/              # AI tutoring agents
│   │   ├── __init__.py
│   │   ├── base_agent.py    # Abstract base agent
│   │   ├── linear_algebra_agent.py
│   │   ├── calculus_agent.py
│   │   ├── statistics_agent.py
│   │   └── tutor_orchestrator.py
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── ai_service.py    # Ollama/OpenAI integration
│   │   ├── math_service.py  # Mathematical computations
│   │   └── visualization_service.py # Plot generation
│   ├── models/              # Pydantic models
│   │   ├── __init__.py
│   │   ├── chat.py          # Chat message models
│   │   ├── math.py          # Mathematical object models
│   │   └── visualization.py # Visualization models
│   ├── utils/               # Utility functions
│   │   ├── __init__.py
│   │   ├── math_helpers.py  # NumPy/SciPy utilities
│   │   └── ai_prompts.py    # Prompt templates
│   ├── requirements.txt
│   └── config.py           # Configuration settings
├── docs/                    # Documentation
│   ├── setup.md            # Setup instructions
│   ├── usage.md            # User guide
│   └── development.md      # Development guide
└── README.md               # Project overview
```

### Development Workflow

1. **Backend First**: Set up FastAPI server with basic AI integration
2. **Frontend Shell**: Create Next.js app with basic layout
3. **REST API**: Implement chat endpoints and API integration
4. **Core Features**: Implement chat, visualization, and math rendering
5. **AI Agents**: Add specialized tutoring agents for each topic
6. **Polish**: Add animations, improve UX, optimize performance

### Key Features

#### 1. Adaptive Learning

- **Progress Tracking**: Monitor understanding of each concept
- **Difficulty Adjustment**: Increase complexity as student improves
- **Personalized Paths**: Different learning routes based on background

#### 2. Interactive Mathematics

- **Vector Visualization**: 3D vector operations and transformations
- **Matrix Operations**: Visual representation of matrix multiplication
- **Function Plotting**: Interactive graphs with parameter manipulation
- **Probability Distributions**: Visual exploration of statistical concepts

#### 3. Responsive Interface

- **Smooth Chat**: Clean request/response flow with loading states
- **Synchronized Visualizations**: Plots update based on conversation context
- **Consistent State**: All panels reflect current learning progress

#### 4. Code Integration

- **Generated Examples**: Python code created during tutoring
- **Interactive Examples**: Modify parameters and see updated results
- **Export Functionality**: Save useful snippets and solutions

## Educational Philosophy

### Socratic Method Implementation

- **Guided Discovery**: AI asks leading questions rather than giving answers
- **Progressive Revelation**: Concepts built step-by-step
- **Error-based Learning**: Mistakes become learning opportunities
- **Connection Building**: Links between abstract math and ML applications

### Visual Learning Support

- **Multiple Representations**: Same concept shown algebraically, geometrically, and computationally
- **Interactive Exploration**: Students manipulate parameters to see effects
- **Clear Feedback**: Visual updates show mathematical understanding progress

### Practical Application Focus

- **ML Context**: Every math concept connected to machine learning
- **Real Examples**: Use actual ML algorithms and datasets
- **Implementation Ready**: Code generated is immediately usable

## Getting Started

### Prerequisites

- **Node.js 18+** for frontend development
- **Python 3.9+** for backend development
- **Ollama** (optional, for local AI) or OpenAI API key

### Quick Start Commands

```bash
# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
uvicorn main:app --reload

# Frontend setup (in new terminal)
cd frontend
npm install
npm run dev

# Access application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

This design provides a sophisticated yet approachable platform for learning ML mathematics through interactive AI tutoring, with all the modern React features you wanted while keeping local development simple.
