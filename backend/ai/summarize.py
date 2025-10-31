"""
Text Summarization Module
Generates concise summaries of incident reports for quick overview.
Uses extractive summarization techniques.
"""
import re
from typing import List


def summarize_text(text: str, max_sentences: int = 2) -> str:
    """
    Generate a concise summary of the incident description.
    
    Uses extractive summarization by selecting the most important sentences
    based on keyword density and position.
    
    Args:
        text (str): The full incident description
        max_sentences (int): Maximum number of sentences in summary
        
    Returns:
        str: Summarized text
    """
    if not text or len(text.strip()) == 0:
        return ""
    
    # If text is already short, return as is
    if len(text) < 100:
        return text.strip()
    
    # Split into sentences
    sentences = split_into_sentences(text)
    
    if len(sentences) <= max_sentences:
        return text.strip()
    
    # Score sentences based on importance
    scored_sentences = []
    
    for i, sentence in enumerate(sentences):
        score = calculate_sentence_importance(sentence, i, len(sentences))
        scored_sentences.append((score, sentence))
    
    # Sort by score (descending) and take top sentences
    scored_sentences.sort(reverse=True, key=lambda x: x[0])
    top_sentences = scored_sentences[:max_sentences]
    
    # Sort selected sentences by original order
    top_sentences_with_index = []
    for score, sentence in top_sentences:
        original_index = sentences.index(sentence)
        top_sentences_with_index.append((original_index, sentence))
    
    top_sentences_with_index.sort(key=lambda x: x[0])
    
    # Combine into summary
    summary = ' '.join([sent for _, sent in top_sentences_with_index])
    
    return summary.strip()


def split_into_sentences(text: str) -> List[str]:
    """
    Split text into sentences.
    
    Args:
        text (str): Input text
        
    Returns:
        list: List of sentences
    """
    # Simple sentence splitting (can be improved with NLTK)
    text = text.strip()
    
    # Replace common abbreviations to avoid false splits
    text = text.replace('Dr.', 'Dr')
    text = text.replace('Mr.', 'Mr')
    text = text.replace('Mrs.', 'Mrs')
    text = text.replace('St.', 'Street')
    
    # Split on sentence boundaries
    sentences = re.split(r'[.!?]+', text)
    
    # Clean up and filter empty sentences
    sentences = [s.strip() for s in sentences if s.strip()]
    
    return sentences


def calculate_sentence_importance(sentence: str, position: int, total_sentences: int) -> float:
    """
    Calculate importance score for a sentence.
    
    Factors:
    - Position (first sentences often contain key info)
    - Length (too short or too long might be less informative)
    - Keyword presence (emergency-related terms)
    - Numerical data (casualties, addresses)
    
    Args:
        sentence (str): Sentence to score
        position (int): Position in original text (0-indexed)
        total_sentences (int): Total number of sentences
        
    Returns:
        float: Importance score
    """
    score = 0.0
    sentence_lower = sentence.lower()
    
    # Position score - first and second sentences are usually important
    if position == 0:
        score += 3.0
    elif position == 1:
        score += 2.0
    elif position == total_sentences - 1:
        score += 1.0  # Last sentence might be important too
    
    # Length score - prefer medium-length sentences
    word_count = len(sentence.split())
    if 5 <= word_count <= 20:
        score += 2.0
    elif word_count < 3:
        score -= 1.0  # Too short
    
    # Keyword presence
    important_keywords = [
        'emergency', 'urgent', 'trapped', 'injured', 'fire', 'flood',
        'accident', 'collapse', 'help', 'rescue', 'medical', 'critical',
        'location', 'address', 'street', 'building', 'people', 'casualties'
    ]
    
    for keyword in important_keywords:
        if keyword in sentence_lower:
            score += 1.0
    
    # Numbers (addresses, casualty counts)
    if re.search(r'\d+', sentence):
        score += 1.5
    
    # Location indicators
    location_patterns = [
        r'\b\d+\s+\w+\s+(street|road|avenue|blvd|lane|st|rd|ave)\b',
        r'\bat\s+\w+',
        r'\bnear\s+\w+',
        r'\bin\s+\w+'
    ]
    
    for pattern in location_patterns:
        if re.search(pattern, sentence_lower):
            score += 2.0
            break
    
    # Exclamation marks indicate urgency
    if '!' in sentence:
        score += 1.0
    
    return score


def generate_brief_summary(text: str) -> str:
    """
    Generate an ultra-brief summary (1 sentence).
    
    Args:
        text (str): Input text
        
    Returns:
        str: One-sentence summary
    """
    return summarize_text(text, max_sentences=1)


def extract_key_phrases(text: str) -> List[str]:
    """
    Extract key phrases from the text.
    
    Args:
        text (str): Input text
        
    Returns:
        list: List of key phrases
    """
    text_lower = text.lower()
    
    # Predefined important phrases to look for
    key_patterns = [
        r'at\s+[\w\s]+(?:street|road|avenue|building)',
        r'near\s+[\w\s]+',
        r'\d+\s+(?:people|casualties|injured|trapped)',
        r'fire|flood|accident|collapse|medical emergency',
        r'building\s+\d+',
        r'floor\s+\d+'
    ]
    
    phrases = []
    for pattern in key_patterns:
        matches = re.findall(pattern, text_lower)
        phrases.extend(matches)
    
    return list(set(phrases))  # Remove duplicates


# Optional: Transformer-based summarization (commented out for lightweight setup)
# Uncomment and install transformers library to use
"""
from transformers import pipeline

try:
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
except Exception as e:
    print(f"Could not load summarization model: {e}")
    summarizer = None


def summarize_text_transformer(text: str, max_length: int = 50) -> str:
    '''
    Generate summary using a transformer model (BART).
    More fluent but requires more computational resources.
    '''
    if not summarizer or len(text) < 50:
        return summarize_text(text)
    
    try:
        # BART expects longer input (at least 56 tokens)
        if len(text.split()) < 30:
            return summarize_text(text)
            
        result = summarizer(
            text,
            max_length=max_length,
            min_length=20,
            do_sample=False
        )
        return result[0]['summary_text']
    except Exception as e:
        print(f"Transformer summarization error: {e}")
        return summarize_text(text)  # Fallback
"""
