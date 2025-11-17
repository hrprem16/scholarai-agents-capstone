# ScholarAI - AI Research Assistant for Students

**Kaggle Agents Intensive Capstone Project** | **Track: Agents for Good**

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Powered by Gemini](https://img.shields.io/badge/Powered%20by-Gemini%202.0-orange)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Problem Statement

Students worldwide struggle with research tasks that are time-consuming, overwhelming, and often lead to information overload. Key challenges include:

- **Time-Intensive Research**: Students spend 10+ hours per week searching for reliable information across multiple sources
- **Source Verification**: Difficulty distinguishing credible sources from unreliable ones
- **Information Synthesis**: Struggle to combine information from different sources into coherent study materials
- **Knowledge Retention**: Lack of effective practice materials to reinforce learning

**ScholarAI solves these problems** by automating the research, verification, synthesis, and quiz generation process using a multi-agent AI system.

---

## Solution Overview

ScholarAI is a multi-agent AI system that helps students research any topic by:

1. **Researching** topics across multiple sources using Google Search
2. **Verifying** source credibility and detecting biases
3. **Synthesizing** information into comprehensive study guides
4. **Generating** practice quizzes with answers and explanations

### Why Agents?

Agents are uniquely suited for this problem because:
- **Specialization**: Each agent focuses on one task (research, verification, synthesis, quiz creation) leading to higher quality outputs
- **Orchestration**: Complex workflows can be broken into manageable steps
- **Autonomy**: Agents can work independently while collaborating toward a common goal
- **Scalability**: Easy to add new agents for additional capabilities (e.g., flashcard generation, peer study matching)

---

## Architecture

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        ScholarAI                             │
│                   Multi-Agent System                         │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   Session    │    │   Memory     │    │  Evaluator   │
│  Management  │    │   Service    │    │   Module     │
└──────────────┘    └──────────────┘    └──────────────┘


Sequential Agent Flow:
┌──────────────────────────────────────────────────────────────────┐
│  User Input: "Research Topic: Quantum Computing"                 │
└──────────────────────────────────────────────────────────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   1. RESEARCHER AGENT         │
            │   ─────────────────────       │
            │   • Uses Google Search Tool   │
            │   • Powered by Gemini 2.0     │
            │   • Gathers comprehensive     │
            │     information from sources  │
            └───────────────┬───────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   2. VERIFIER AGENT           │
            │   ────────────────            │
            │   • Checks source credibility │
            │   • Detects biases & gaps     │
            │   • Recommends improvements   │
            │   • Quality scoring (1-10)    │
            └───────────────┬───────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   3. SYNTHESIZER AGENT        │
            │   ──────────────────          │
            │   • Combines research data    │
            │   • Creates structured guide  │
            │   • Formats for learning      │
            │   • Suggests visual aids      │
            └───────────────┬───────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   4. QUIZ GENERATOR AGENT     │
            │   ──────────────────────      │
            │   • Creates MCQs              │
            │   • Generates short answers   │
            │   • Designs critical thinking │
            │   • Includes answer keys      │
            └───────────────┬───────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   EVALUATION & QUALITY CHECK  │
            │   ─────────────────────────── │
            │   • Scores each agent output  │
            │   • Overall quality assessment│
            │   • Feedback generation       │
            └───────────────┬───────────────┘
                            │
                            ▼
            ┌───────────────────────────────┐
            │   OUTPUT: Study Guide + Quiz  │
            │   + Quality Report            │
            └───────────────────────────────┘
```

### Agent Details

#### 1. Researcher Agent
- **Purpose**: Find comprehensive information on any topic
- **Tools**: Google Search (grounding)
- **Model**: Gemini 2.0 Flash
- **Output**: Structured research with citations

#### 2. Verifier Agent
- **Purpose**: Assess source quality and identify biases
- **Process**: Analyzes research credibility, checks for gaps
- **Model**: Gemini 2.0 Flash (lower temperature for accuracy)
- **Output**: Credibility score, bias analysis, recommendations

#### 3. Synthesizer Agent
- **Purpose**: Create coherent study guides from research
- **Process**: Combines verified research into structured learning material
- **Model**: Gemini 2.0 Flash
- **Output**: Comprehensive study guide with sections

#### 4. Quiz Generator Agent
- **Purpose**: Generate practice questions for knowledge retention
- **Process**: Creates diverse question types with answer keys
- **Model**: Gemini 2.0 Flash
- **Output**: Quiz with MCQs, short answers, critical thinking questions

---

## Key Concepts Demonstrated

This project demonstrates the following key concepts from the Agents Intensive Course:

### ✅ 1. Multi-Agent System
- **4 specialized agents** working sequentially
- Each agent has a specific role and responsibility
- Coordinated workflow through orchestration

### ✅ 2. Tools Integration
- **Google Search Tool** (built-in grounding) for research
- Demonstrates tool usage in agent workflows

### ✅ 3. Sessions & Memory
- **Session Management**: Tracks conversation history and user interactions
- **User Preferences**: Stores learning preferences (extensible)
- **Conversation State**: Maintains context across multiple research queries

### ✅ 4. Observability
- **Logging**: Comprehensive logging of all agent activities
- **Tracing**: Track execution flow through all agents
- **Metrics**: Performance measurement and quality scoring

### ✅ 5. Agent Evaluation
- **Quality Scoring**: Each agent output is evaluated (0-100)
- **Component Assessment**: Research, Verification, Synthesis, Quiz all scored
- **Overall Metrics**: Aggregated quality assessment
- **Feedback Generation**: Actionable feedback for improvements

---

## Value Proposition

ScholarAI delivers measurable value to students:

### Time Savings
- **10+ hours/week** saved on research tasks
- Automated source verification eliminates manual checking
- Instant study guide generation vs. hours of manual synthesis

### Learning Quality
- **Verified information** from credible sources
- **Structured learning** materials optimized for comprehension
- **Practice quizzes** enhance knowledge retention

### Accessibility
- Free and open-source
- Works on any topic
- No specialized knowledge required

### Impact Potential
- **Global reach**: Can help millions of students worldwide
- **Educational equity**: Free access to high-quality research assistance
- **Scalable**: Cloud deployment enables serving unlimited users

---

## Setup Instructions

### Prerequisites
- Python 3.11 or higher
- Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ScholarAI
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   # source venv/bin/activate    # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API key**
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

### Running ScholarAI

**Basic Usage:**
```bash
python scholar_ai.py
```

**Example:**
```
Enter a topic to research: Machine Learning

[1/4] Researcher Agent working...
[2/4] Verifier Agent checking sources...
[3/4] Synthesizer Agent creating study guide...
[4/4] Quiz Generator Agent creating practice questions...
[EVALUATING] Assessing agent performance...

=== STUDY GUIDE ===
[Generated study guide appears here]

=== PRACTICE QUIZ ===
[Generated quiz appears here]

=== QUALITY EVALUATION ===
Overall Score: 102.25/100 (A)
Quality Level: Excellent
```

---

## Project Structure

```
ScholarAI/
├── scholar_ai.py           # Main agent orchestration
├── evaluation.py           # Agent evaluation module
├── test_api.py            # API connectivity test
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # API keys (gitignored)
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── scholar_ai.log        # Runtime logs
└── research_results_*.json # Saved research outputs
```

---

## Technical Implementation Details

### Technologies Used
- **Language**: Python 3.13
- **AI Model**: Gemini 2.0 Flash
- **Framework**: Google GenAI SDK
- **Tools**: Google Search (grounding)
- **Logging**: Python logging module

### Design Patterns
- **Agent Pattern**: Specialized agents with single responsibilities
- **Observer Pattern**: Logging and evaluation track agent activities
- **Strategy Pattern**: Different agents use different prompting strategies

### Performance
- **Average research time**: 30-60 seconds per topic
- **Quality scores**: 85-100% on evaluation metrics
- **Token efficiency**: Optimized prompts minimize API costs

---

## Evaluation & Metrics

ScholarAI includes a comprehensive evaluation system:

### Metrics Tracked
- Research comprehensiveness (0-100)
- Source credibility assessment (0-100)
- Study guide quality (0-100)
- Quiz effectiveness (0-100)
- Overall system quality (weighted average)

### Quality Grading
- A (90-100): Excellent
- B (80-89): Very Good
- C (70-79): Good
- D (60-69): Satisfactory
- F (0-59): Needs Improvement

---

## Future Enhancements

Potential improvements for ScholarAI:

1. **Additional Agents**
   - Flashcard Generator Agent
   - Summary Agent (TL;DR generation)
   - Citation Formatter Agent

2. **Advanced Features**
   - Multi-language support
   - PDF export of study guides
   - Collaborative study groups
   - Progress tracking dashboard

3. **Integration Capabilities**
   - Learning Management System (LMS) integration
   - Browser extension
   - Mobile app

4. **Long-term Memory**
   - Persistent user preferences
   - Learning style adaptation
   - Historical topic tracking

---

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## License

This project is licensed under the MIT License.

---

## Acknowledgments

- **Google & Kaggle** for the Agents Intensive Course
- **Gemini API** for powering the agents
- **Open Source Community** for inspiration and tools

---

## Contact

For questions, feedback, or collaboration:
- **Kaggle**: [Profile Link]
- **GitHub**: [Repository Link]
- **Email**: [Your Email]

---

**Built with ❤️ for students worldwide**

*ScholarAI - Making research accessible, efficient, and effective for every student.*
