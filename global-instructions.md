# ML Tutor - Global Project Instructions

## Project Overview
An interactive AI-powered tutoring system for learning machine learning mathematics. The system runs entirely locally using Google's Agent Development Kit (ADK) for agent orchestration, with no deployment requirements.

## Technology Stack
- **Backend**: Google ADK (Agent Development Kit) with Python
- **Frontend**: Next.js 14 with TypeScript, Tailwind CSS, Shadcn/ui
- **AI Engine**: Local Ollama or OpenAI API (fallback)
- **Math Libraries**: NumPy, SciPy, SymPy, Matplotlib
- **Visualizations**: React-Plotly.js, React-KaTeX
- **State Management**: React Query + React Context

## Architecture Principles
1. **Local-First**: No deployment required, everything runs locally
2. **Agent-Based**: Use ADK's multi-agent architecture for specialized tutoring
3. **Educational Focus**: Socratic questioning over direct answers
4. **Interactive Mathematics**: Visual + computational learning
5. **Progressive Learning**: Adaptive difficulty based on student progress

## Development Guidelines

### Backend (ADK Agents)
- Use Google ADK for all agent functionality
- Create specialized agents for each math domain:
  - Linear Algebra Agent
  - Calculus Agent  
  - Statistics Agent
  - Probability Agent
  - Optimization Agent
- Implement Tutor Orchestrator for multi-agent coordination
- Use ADK's built-in session management and memory
- Expose REST API endpoints for frontend communication

### Frontend (Next.js)
- Follow Next.js 14 app router conventions
- Use Shadcn/ui for consistent component library
- Implement responsive chat interface with math rendering
- Create interactive visualization panels
- Use React Query for server state management

### Code Organization
```
ml-tutor/
├── backend/                  # ADK Python agents
│   ├── agents/              # Specialized AI tutoring agents
│   ├── tools/               # Math computation tools
│   ├── models/              # Pydantic data models
│   └── api/                 # REST API layer
├── frontend/                # Next.js React app
│   ├── src/app/            # Next.js app router
│   ├── src/components/     # React components
│   ├── src/hooks/          # Custom React hooks
│   └── src/lib/            # Utilities and API clients
└── docs/                   # Documentation
```

## Educational Philosophy
- **Socratic Method**: Guide discovery through questioning
- **Visual Learning**: Multiple representations of concepts
- **Practical Application**: Connect math to ML applications
- **Progressive Complexity**: Build understanding incrementally
- **Error-Based Learning**: Use mistakes as teaching opportunities

## Development Workflow
1. Backend first - implement ADK agents and API
2. Frontend shell - basic layout and API integration
3. Core features - chat, math rendering, visualizations
4. Specialized agents - domain-specific tutoring logic
5. Polish - animations, UX improvements, testing

## Key Features to Implement
1. Multi-agent tutoring system using ADK
2. Interactive 3D mathematical visualizations
3. Real-time LaTeX math rendering
4. Progressive topic unlocking
5. Code generation and execution
6. Session persistence and progress tracking

## Local Development Setup
- Python 3.9+ with Google ADK
- Node.js 18+ for frontend
- Ollama for local AI (optional)
- No external deployment required

## Notes
- Prioritize educational effectiveness over technical complexity
- Use ADK's native capabilities for agent orchestration
- Keep all processing local for privacy and simplicity
- Focus on interactive mathematical understanding