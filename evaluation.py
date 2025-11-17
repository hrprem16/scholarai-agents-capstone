"""
Agent Evaluation Module for ScholarAI
Demonstrates agent evaluation key concept

Evaluates the quality of:
- Research comprehensiveness
- Source credibility
- Study guide quality
- Quiz effectiveness
"""

import logging
from typing import Dict, List

logger = logging.getLogger(__name__)


class AgentEvaluator:
    """Evaluates agent performance and output quality"""

    def __init__(self):
        self.metrics = {
            'research_scores': [],
            'verification_scores': [],
            'synthesis_scores': [],
            'quiz_scores': [],
            'overall_scores': []
        }

    def evaluate_research(self, research_data: dict) -> dict:
        """
        Evaluate quality of research output
        Returns quality score and feedback
        """
        score = 0
        feedback = []

        # Check if research has content
        content = research_data.get('content', '')
        if len(content) > 100:
            score += 25
            feedback.append("+ Comprehensive content")
        else:
            feedback.append("- Content too brief")

        # Check if sources were used
        sources = research_data.get('grounding_metadata', {}).get('sources', [])
        if len(sources) > 0:
            score += 25
            feedback.append(f"+ Used {len(sources)} sources")
        else:
            feedback.append("- No verifiable sources")

        # Check content structure
        if any(header in content.lower() for header in ['overview', 'key concepts', 'examples']):
            score += 25
            feedback.append("+ Well-structured content")
        else:
            feedback.append("- Could improve structure")

        # Check depth
        if len(content) > 500:
            score += 25
            feedback.append("+ In-depth analysis")
        elif len(content) > 200:
            score += 15
            feedback.append("+ Good depth")
        else:
            feedback.append("- Could be more detailed")

        result = {
            'score': score,
            'max_score': 100,
            'percentage': score,
            'feedback': feedback,
            'grade': self._get_grade(score)
        }

        self.metrics['research_scores'].append(score)
        logger.info(f"Research evaluation: {score}/100 ({result['grade']})")

        return result

    def evaluate_verification(self, verification_data: dict) -> dict:
        """Evaluate quality of source verification"""
        score = 0
        feedback = []

        verification_text = verification_data.get('verification', '')

        # Check for credibility assessment
        if 'credibility' in verification_text.lower() or 'score' in verification_text.lower():
            score += 30
            feedback.append("+ Includes credibility assessment")
        else:
            feedback.append("- Missing credibility scoring")

        # Check for bias detection
        if 'bias' in verification_text.lower() or 'gap' in verification_text.lower():
            score += 30
            feedback.append("+ Identifies potential biases/gaps")
        else:
            feedback.append("- Could analyze biases better")

        # Check for recommendations
        if 'recommend' in verification_text.lower() or 'suggest' in verification_text.lower():
            score += 20
            feedback.append("+ Provides recommendations")
        else:
            feedback.append("- Missing recommendations")

        # Check completeness
        if len(verification_text) > 100:
            score += 20
            feedback.append("+ Thorough verification")
        else:
            feedback.append("- Brief verification")

        result = {
            'score': score,
            'max_score': 100,
            'percentage': score,
            'feedback': feedback,
            'grade': self._get_grade(score)
        }

        self.metrics['verification_scores'].append(score)
        logger.info(f"Verification evaluation: {score}/100 ({result['grade']})")

        return result

    def evaluate_study_guide(self, study_guide_data: dict) -> dict:
        """Evaluate quality of synthesized study guide"""
        score = 0
        feedback = []

        guide_text = study_guide_data.get('study_guide', '')

        # Check for required sections
        required_sections = ['summary', 'key concepts', 'details', 'visual', 'points']
        found_sections = sum(1 for section in required_sections if section in guide_text.lower())

        section_score = (found_sections / len(required_sections)) * 40
        score += section_score
        feedback.append(f"+ Found {found_sections}/{len(required_sections)} key sections")

        # Check structure and formatting
        if any(marker in guide_text for marker in ['##', '###', '*', '-']):
            score += 20
            feedback.append("+ Well-formatted with headers")
        else:
            feedback.append("- Could improve formatting")

        # Check for examples
        if 'example' in guide_text.lower():
            score += 20
            feedback.append("+ Includes examples")
        else:
            feedback.append("- Missing examples")

        # Check comprehensiveness
        if len(guide_text) > 1000:
            score += 20
            feedback.append("+ Comprehensive guide")
        elif len(guide_text) > 500:
            score += 10
            feedback.append("+ Good detail level")
        else:
            feedback.append("- Could be more comprehensive")

        result = {
            'score': score,
            'max_score': 100,
            'percentage': score,
            'feedback': feedback,
            'grade': self._get_grade(score)
        }

        self.metrics['synthesis_scores'].append(score)
        logger.info(f"Study guide evaluation: {score}/100 ({result['grade']})")

        return result

    def evaluate_quiz(self, quiz_data: dict) -> dict:
        """Evaluate quality of generated quiz"""
        score = 0
        feedback = []

        quiz_text = quiz_data.get('quiz', '')

        # Check for question variety
        has_mcq = 'multiple choice' in quiz_text.lower() or 'a)' in quiz_text
        has_short = 'short answer' in quiz_text.lower()
        has_critical = 'critical thinking' in quiz_text.lower()

        variety_score = sum([has_mcq, has_short, has_critical]) * 15
        score += variety_score
        feedback.append(f"+ Question variety: MCQ={has_mcq}, Short={has_short}, Critical={has_critical}")

        # Check for answer keys
        if 'answer' in quiz_text.lower():
            score += 25
            feedback.append("+ Includes answer keys")
        else:
            feedback.append("- Missing answer keys")

        # Check for explanations
        if 'explanation' in quiz_text.lower():
            score += 25
            feedback.append("+ Provides explanations")
        else:
            feedback.append("- Missing explanations")

        # Check comprehensiveness
        question_count = quiz_text.lower().count('**')  # Rough estimate
        if question_count > 10:
            score += 20
            feedback.append("+ Comprehensive question set")
        elif question_count > 5:
            score += 10
            feedback.append("+ Good number of questions")
        else:
            feedback.append("- Could include more questions")

        # Format check
        if '```' in quiz_text or '##' in quiz_text:
            score += 15
            feedback.append("+ Well-formatted quiz")
        else:
            feedback.append("- Could improve formatting")

        result = {
            'score': score,
            'max_score': 100,
            'percentage': score,
            'feedback': feedback,
            'grade': self._get_grade(score)
        }

        self.metrics['quiz_scores'].append(score)
        logger.info(f"Quiz evaluation: {score}/100 ({result['grade']})")

        return result

    def evaluate_overall(self, all_results: dict) -> dict:
        """Calculate overall quality score across all agents"""

        # Get individual scores
        research_score = self.metrics['research_scores'][-1] if self.metrics['research_scores'] else 0
        verification_score = self.metrics['verification_scores'][-1] if self.metrics['verification_scores'] else 0
        synthesis_score = self.metrics['synthesis_scores'][-1] if self.metrics['synthesis_scores'] else 0
        quiz_score = self.metrics['quiz_scores'][-1] if self.metrics['quiz_scores'] else 0

        # Weighted average
        overall_score = (
            research_score * 0.30 +
            verification_score * 0.20 +
            synthesis_score * 0.35 +
            quiz_score * 0.15
        )

        result = {
            'overall_score': round(overall_score, 2),
            'max_score': 100,
            'component_scores': {
                'research': research_score,
                'verification': verification_score,
                'synthesis': synthesis_score,
                'quiz': quiz_score
            },
            'grade': self._get_grade(overall_score),
            'quality_level': self._get_quality_level(overall_score)
        }

        self.metrics['overall_scores'].append(overall_score)
        logger.info(f"Overall evaluation: {overall_score}/100 ({result['grade']}) - {result['quality_level']}")

        return result

    def _get_grade(self, score: float) -> str:
        """Convert numeric score to letter grade"""
        if score >= 90:
            return 'A'
        elif score >= 80:
            return 'B'
        elif score >= 70:
            return 'C'
        elif score >= 60:
            return 'D'
        else:
            return 'F'

    def _get_quality_level(self, score: float) -> str:
        """Get quality level description"""
        if score >= 90:
            return 'Excellent'
        elif score >= 80:
            return 'Very Good'
        elif score >= 70:
            return 'Good'
        elif score >= 60:
            return 'Satisfactory'
        else:
            return 'Needs Improvement'

    def get_metrics_summary(self) -> dict:
        """Get summary of all evaluation metrics"""
        def avg(scores): return sum(scores) / len(scores) if scores else 0

        return {
            'total_evaluations': len(self.metrics['overall_scores']),
            'average_scores': {
                'research': round(avg(self.metrics['research_scores']), 2),
                'verification': round(avg(self.metrics['verification_scores']), 2),
                'synthesis': round(avg(self.metrics['synthesis_scores']), 2),
                'quiz': round(avg(self.metrics['quiz_scores']), 2),
                'overall': round(avg(self.metrics['overall_scores']), 2)
            },
            'all_scores': self.metrics
        }
