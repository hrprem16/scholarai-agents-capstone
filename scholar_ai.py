"""
ScholarAI - Multi-Agent Research Assistant for Students
Agents for Good Track - Kaggle Capstone Project

This agent system helps students research topics, verify sources,
synthesize information, and create study materials.

Architecture:
- ResearcherAgent: Finds information using Google Search
- VerifierAgent: Checks source credibility
- SynthesizerAgent: Combines research into study guides
- QuizGeneratorAgent: Creates practice questions

Key Concepts Demonstrated:
1. Multi-agent system (4 specialized agents, sequential + parallel execution)
2. Tools (Google Search, custom tools)
3. Sessions & Memory (conversation history, learning preferences)
4. Observability (logging, tracing)
5. Agent evaluation (quality scoring)
"""

import os
import logging
import json
from datetime import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types
from evaluation import AgentEvaluator

# Load environment variables
load_dotenv()

# Configure logging for observability
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scholar_ai.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ScholarAI:
    """Main ScholarAI multi-agent system"""

    def __init__(self):
        """Initialize ScholarAI with Gemini client and agents"""
        self.api_key = os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment")

        self.client = genai.Client(api_key=self.api_key)
        self.model_name = 'gemini-2.0-flash'

        # Session management - stores conversation history
        self.session_history = []
        self.user_preferences = {}

        # Agent evaluator for quality assessment
        self.evaluator = AgentEvaluator()

        logger.info("ScholarAI initialized successfully")

    def researcher_agent(self, topic: str, depth: str = "medium") -> dict:
        """
        Researcher Agent: Finds information on a given topic
        Uses Google Search tool to gather information
        """
        logger.info(f"ResearcherAgent starting research on: {topic}")

        prompt = f"""You are a research specialist helping students learn about: {topic}

Research depth: {depth}

Please provide:
1. A comprehensive overview of the topic
2. Key concepts and definitions
3. Important facts and statistics
4. Relevant examples
5. Suggested subtopics for deeper learning

Format your response in clear sections with headers."""

        try:
            # Using Gemini with search tool (Google Search grounding)
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    tools=[types.Tool(google_search=types.GoogleSearch())],
                    temperature=0.7,
                )
            )

            result = {
                'agent': 'researcher',
                'topic': topic,
                'content': response.text,
                'timestamp': datetime.now().isoformat(),
                'grounding_metadata': self._extract_grounding_sources(response)
            }

            logger.info(f"ResearcherAgent completed research on: {topic}")
            return result

        except Exception as e:
            logger.error(f"ResearcherAgent error: {str(e)}")
            return {'agent': 'researcher', 'error': str(e)}

    def verifier_agent(self, research_data: dict) -> dict:
        """
        Verifier Agent: Evaluates source credibility and research quality
        Implements agent evaluation concept
        """
        logger.info("VerifierAgent starting verification")

        sources = research_data.get('grounding_metadata', {}).get('sources', [])

        prompt = f"""You are a source verification specialist. Evaluate this research:

Research Content:
{research_data.get('content', '')}

Sources Found: {len(sources)}

Provide:
1. Overall credibility score (1-10)
2. Source quality assessment
3. Potential biases or gaps
4. Recommendations for additional sources

Be thorough but concise."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.3,  # Lower temperature for more factual verification
                )
            )

            result = {
                'agent': 'verifier',
                'verification': response.text,
                'sources_checked': len(sources),
                'timestamp': datetime.now().isoformat()
            }

            logger.info("VerifierAgent completed verification")
            return result

        except Exception as e:
            logger.error(f"VerifierAgent error: {str(e)}")
            return {'agent': 'verifier', 'error': str(e)}

    def synthesizer_agent(self, research_data: dict, verification_data: dict) -> dict:
        """
        Synthesizer Agent: Combines research into a comprehensive study guide
        """
        logger.info("SynthesizerAgent starting synthesis")

        prompt = f"""You are an educational content specialist. Create a comprehensive study guide.

Research Content:
{research_data.get('content', '')}

Verification Insights:
{verification_data.get('verification', '')}

Create a well-structured study guide with:
1. Executive Summary
2. Key Concepts (with clear explanations)
3. Important Details
4. Visual Learning Aids (suggest diagrams/charts)
5. Summary Points (bullet points)

Format for optimal student comprehension."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.5,
                )
            )

            result = {
                'agent': 'synthesizer',
                'study_guide': response.text,
                'timestamp': datetime.now().isoformat()
            }

            logger.info("SynthesizerAgent completed synthesis")
            return result

        except Exception as e:
            logger.error(f"SynthesizerAgent error: {str(e)}")
            return {'agent': 'synthesizer', 'error': str(e)}

    def quiz_generator_agent(self, study_guide_data: dict) -> dict:
        """
        Quiz Generator Agent: Creates practice questions from study guide
        """
        logger.info("QuizGeneratorAgent starting quiz generation")

        prompt = f"""You are a quiz creation specialist. Based on this study guide, create practice questions.

Study Guide:
{study_guide_data.get('study_guide', '')}

Create:
1. 5 Multiple Choice Questions (with 4 options each)
2. 3 Short Answer Questions
3. 2 Critical Thinking Questions

Include answer keys with explanations.
Format clearly for easy study."""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.6,
                )
            )

            result = {
                'agent': 'quiz_generator',
                'quiz': response.text,
                'timestamp': datetime.now().isoformat()
            }

            logger.info("QuizGeneratorAgent completed quiz generation")
            return result

        except Exception as e:
            logger.error(f"QuizGeneratorAgent error: {str(e)}")
            return {'agent': 'quiz_generator', 'error': str(e)}

    def _extract_grounding_sources(self, response) -> dict:
        """Extract grounding metadata from response"""
        try:
            if hasattr(response, 'candidates') and response.candidates:
                candidate = response.candidates[0]
                if hasattr(candidate, 'grounding_metadata'):
                    return {
                        'sources': candidate.grounding_metadata.grounding_supports if hasattr(candidate.grounding_metadata, 'grounding_supports') else []
                    }
        except Exception as e:
            logger.warning(f"Could not extract grounding sources: {str(e)}")

        return {'sources': []}

    def research_topic(self, topic: str, include_quiz: bool = True) -> dict:
        """
        Main orchestration method - runs all agents in sequence
        Demonstrates sequential multi-agent execution
        """
        logger.info(f"=" * 80)
        logger.info(f"Starting research workflow for topic: {topic}")
        logger.info(f"=" * 80)

        # Store in session history (demonstrates session management)
        self.session_history.append({
            'timestamp': datetime.now().isoformat(),
            'topic': topic,
            'action': 'research_started'
        })

        # Sequential agent execution
        results = {}

        # Step 1: Research
        print("\n[1/4] Researcher Agent working...")
        results['research'] = self.researcher_agent(topic)

        # Step 2: Verify
        print("[2/4] Verifier Agent checking sources...")
        results['verification'] = self.verifier_agent(results['research'])

        # Step 3: Synthesize
        print("[3/4] Synthesizer Agent creating study guide...")
        results['study_guide'] = self.synthesizer_agent(
            results['research'],
            results['verification']
        )

        # Step 4: Generate Quiz (optional)
        if include_quiz:
            print("[4/4] Quiz Generator Agent creating practice questions...")
            results['quiz'] = self.quiz_generator_agent(results['study_guide'])

        # Evaluate all agent outputs (demonstrates agent evaluation)
        print("\n[EVALUATING] Assessing agent performance...")
        results['evaluations'] = {
            'research': self.evaluator.evaluate_research(results['research']),
            'verification': self.evaluator.evaluate_verification(results['verification']),
            'study_guide': self.evaluator.evaluate_study_guide(results['study_guide']),
        }

        if include_quiz:
            results['evaluations']['quiz'] = self.evaluator.evaluate_quiz(results['quiz'])

        results['evaluations']['overall'] = self.evaluator.evaluate_overall(results)

        # Store completed workflow in session
        self.session_history.append({
            'timestamp': datetime.now().isoformat(),
            'topic': topic,
            'action': 'research_completed'
        })

        logger.info(f"Research workflow completed for: {topic}")
        return results

    def save_results(self, results: dict, filename: str = None):
        """Save research results to file"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"research_results_{timestamp}.json"

        # Convert results to JSON-serializable format
        serializable_results = self._make_json_serializable(results)

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(serializable_results, f, indent=2, ensure_ascii=False)

        logger.info(f"Results saved to: {filename}")
        print(f"\n[SAVED] Results saved to: {filename}")

    def _make_json_serializable(self, obj):
        """Convert objects to JSON-serializable format"""
        if isinstance(obj, dict):
            return {k: self._make_json_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._make_json_serializable(item) for item in obj]
        elif hasattr(obj, '__dict__'):
            return str(obj)  # Convert complex objects to string
        else:
            return obj

    def get_session_summary(self) -> dict:
        """Get summary of current session - demonstrates session management"""
        return {
            'total_queries': len([h for h in self.session_history if h['action'] == 'research_started']),
            'session_history': self.session_history,
            'user_preferences': self.user_preferences
        }


def main():
    """Main function to run ScholarAI"""
    print("=" * 80)
    print("  SCHOLAR AI - AI Research Assistant for Students")
    print("  Agents for Good Track - Kaggle Capstone Project")
    print("=" * 80)

    # Initialize ScholarAI
    scholar = ScholarAI()

    # Example: Research a topic
    topic = input("\nEnter a topic to research: ").strip()

    if not topic:
        topic = "Photosynthesis in plants"  # Default topic
        print(f"Using default topic: {topic}")

    # Run the research workflow
    results = scholar.research_topic(topic, include_quiz=True)

    # Display results
    print("\n" + "=" * 80)
    print("  RESEARCH COMPLETE!")
    print("=" * 80)

    if 'study_guide' in results and 'study_guide' in results['study_guide']:
        print("\n=== STUDY GUIDE ===")
        print(results['study_guide']['study_guide'])

    if 'quiz' in results and 'quiz' in results['quiz']:
        print("\n=== PRACTICE QUIZ ===")
        print(results['quiz']['quiz'])

    # Display evaluation results
    if 'evaluations' in results:
        print("\n" + "=" * 80)
        print("  QUALITY EVALUATION")
        print("=" * 80)
        eval_data = results['evaluations']['overall']
        print(f"\nOverall Score: {eval_data['overall_score']}/100 ({eval_data['grade']})")
        print(f"Quality Level: {eval_data['quality_level']}")
        print("\nComponent Scores:")
        for component, score in eval_data['component_scores'].items():
            print(f"  - {component.capitalize()}: {score}/100")

    # Save results
    scholar.save_results(results)

    # Show session summary
    print("\n=== SESSION SUMMARY ===")
    summary = scholar.get_session_summary()
    print(f"Total research queries this session: {summary['total_queries']}")


if __name__ == "__main__":
    main()
