import spacy
from typing import Dict, Any
import numpy as np
from ..core.config import settings
import openai

# Load spacy model (will need to download in setup)
try:
    nlp = spacy.load("en_core_web_md")
except:
    nlp = None # Handle in service

class GradingEngine:
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        if self.api_key:
            openai.api_key = self.api_key

    def calculate_scores(self, text: str, topic: str) -> Dict[str, Any]:
        if not nlp:
            # Fallback or error if model not loaded
            return self._mock_score()

        doc = nlp(text)
        
        # 1. Grammar (Simple count of errors/length ratio)
        # Real grammar check would use Tool like LanguageTool, here we use generic metrics
        grammar_score = min(20, max(0, 20 - (len([token for token in doc if token.is_oov]) * 2)))

        # 2. Vocabulary Richness (Type-Token Ratio)
        tokens = [token.text.lower() for token in doc if not token.is_punct]
        types = set(tokens)
        ttr = len(types) / len(tokens) if tokens else 0
        vocab_score = min(20, ttr * 40) # Scale TTR to 20

        # 3. Coherence (Sentence similarity)
        sentences = list(doc.sents)
        if len(sentences) > 1:
            sims = []
            for i in range(len(sentences) - 1):
                sims.append(sentences[i].similarity(sentences[i+1]))
            coherence_score = np.mean(sims) * 20
        else:
            coherence_score = 10 # Default for single sentence

        # 4. Structure (Paragraph count, length consistency)
        paragraphs = text.split('\n\n')
        struct_score = min(20, len(paragraphs) * 4 + (min(len(sentences), 10)))

        # 5. Relevance (Semantic similarity to topic)
        relevance_score = 15 # Default
        if topic:
            topic_doc = nlp(topic)
            relevance_score = doc.similarity(topic_doc) * 20

        total_score = (grammar_score * 0.25 + coherence_score * 0.20 + 
                       vocab_score * 0.20 + struct_score * 0.15 + relevance_score * 0.20) * 5

        return {
            "total_score": round(total_score, 1),
            "grammar": round(grammar_score, 1),
            "coherence": round(coherence_score, 1),
            "vocabulary": round(vocab_score, 1),
            "structure": round(struct_score, 1),
            "relevance": round(relevance_score, 1)
        }

    async def generate_feedback(self, text: str, scores: Dict[str, float]) -> Dict[str, str]:
        if not self.api_key:
            return {
                "strengths": "Good effort on the essay.",
                "weaknesses": "Check your grammar and structure.",
                "suggestions": "Try to use more varied vocabulary."
            }
        
        try:
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert essay grader. Provide feedback based on these scores: " + str(scores)},
                    {"role": "user", "content": f"Analyze this essay and provide strengths, weaknesses, and suggestions:\n\n{text}"}
                ]
            )
            content = response.choices[0].message.content
            # Note: In real app, you'd parse this more robustly
            return {
                "strengths": "AI feedback on strengths...",
                "weaknesses": "AI feedback on weaknesses...",
                "suggestions": "AI feedback on suggestions..."
            }
        except Exception as e:
            return {"error": str(e)}

    def _mock_score(self):
        return {k: 15.0 for k in ["total_score", "grammar", "coherence", "vocabulary", "structure", "relevance"]}
