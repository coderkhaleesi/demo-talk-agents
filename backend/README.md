# ML Tutor Backend

AI-powered Socratic tutor for machine learning mathematics using Google ADK.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up your API key (choose one):
```bash
# For Google AI Studio (easiest)
export GOOGLE_API_KEY=your_api_key

# OR for Vertex AI
export GOOGLE_CLOUD_PROJECT=your_project_id
export GOOGLE_CLOUD_LOCATION=us-central1
```

## Usage

### Web Interface (Recommended)
```bash
adk web
```
Then select "ml-tutor" from the dropdown.

### Command Line
```bash
adk run root_agent
```

## Example Questions

- "What is a vector in machine learning?"
- "How does gradient descent work?"
- "Explain Bayes' theorem and its applications in ML"
- "What are eigenvalues and why do we need them in PCA?"

The tutor uses the Socratic method - it will ask you guiding questions to help you discover the answers!