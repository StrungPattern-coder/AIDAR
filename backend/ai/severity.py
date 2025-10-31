"""
Severity Detection Module
Analyzes incident descriptions to determine severity level (High, Medium, Low).
Uses advanced keyword analysis, context understanding, and urgency indicators.
"""
import re
from typing import Dict


# Critical life-threatening keywords (immediate danger)
CRITICAL_KEYWORDS = {
    'dying': 5,
    'dead': 5,
    'death': 5,
    'killed': 5,
    'burning': 4,
    'burnt': 4,
    'burned': 4,
    'on fire': 5,
    'drowning': 5,
    'trapped': 4,
    'buried': 4,
    'unconscious': 4,
    'not breathing': 5,
    'heart attack': 4,
    'stroke': 4,
    'bleeding heavily': 4,
    'severe bleeding': 4,
    'can\'t breathe': 5,
    'cannot breathe': 5,
    'choking': 4,
    'collapsed': 4,
    'critical': 4,
    'life-threatening': 5,
    'fatality': 5,
    'casualties': 4,
    'explosion': 4,
    'massive fire': 5,
    'building collapse': 5
}

# High urgency keywords
HIGH_SEVERITY_KEYWORDS = {
    'emergency': 3,
    'urgent': 3,
    'immediate': 3,
    'serious': 3,
    'severe': 3,
    'injured': 2,
    'hurt': 2,
    'wounded': 2,
    'bleeding': 3,
    'broken': 2,
    'fractured': 2,
    'spreading': 3,
    'out of control': 3,
    'major': 2,
    'large': 2,
    'multiple': 2,
    'many people': 3,
    'several people': 3,
    'help': 2,
    'please help': 3,
    'need help': 3,
    'save': 3,
    'rescue': 3,
    'quickly': 2,
    'hurry': 2,
    'fast': 2,
    'now': 2,
    'asap': 3
}

LOW_SEVERITY_KEYWORDS = {
    'minor': 3,
    'small': 2,
    'slight': 2,
    'little': 1,
    'manageable': 3,
    'contained': 3,
    'under control': 3,
    'safe': 2,
    'stable': 2,
    'superficial': 2,
    'no injuries': 3,
    'no casualties': 3
}


def detect_severity(description: str) -> str:
    """
    Detect the severity level of an incident based on description text.
    
    Uses advanced scoring system with context awareness:
    - Critical keywords = immediate High severity
    - Multiple high-urgency indicators = High
    - Emotional language analysis (fear, panic, desperation)
    - Family/children mentions increase urgency
    
    Args:
        description (str): The incident description text
        
    Returns:
        str: One of ['High', 'Medium', 'Low']
    """
    if not description:
        return 'Medium'
    
    text = description.lower().strip()
    original_text = description.strip()
    
    # Check for vague/invalid reports (too short or generic)
    word_count = len(text.split())
    if word_count <= 2:
        # Very short description - likely not a real emergency
        # Unless it contains critical keywords
        has_critical = any(keyword in text for keyword in ['fire', 'dying', 'dead', 'drowning', 'trapped', 'bleeding'])
        if not has_critical:
            return 'Low'
    
    # Check for generic/vague descriptions
    generic_phrases = ['help', 'please', 'need help', 'assistance', 'hi', 'hello', 'test']
    if text in generic_phrases or (word_count <= 3 and text in ' '.join(generic_phrases)):
        return 'Low'
    
    # Calculate severity scores
    critical_score = 0
    high_score = 0
    low_score = 0
    
    # Check for CRITICAL life-threatening keywords (auto High if found)
    for keyword, weight in CRITICAL_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            critical_score += matches * weight
    
    # Check for high severity indicators
    for keyword, weight in HIGH_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        high_score += matches * weight
    
    # Check for low severity indicators
    for keyword, weight in LOW_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        low_score += matches * weight
    
    # CONTEXT-AWARE HEURISTICS
    
    # 1. Exclamation marks indicate panic/urgency
    exclamation_count = text.count('!')
    if exclamation_count >= 3:
        high_score += 4  # Multiple exclamations = very urgent
    elif exclamation_count >= 1:
        high_score += 2
    
    # 2. ALL CAPS words indicate extreme urgency/panic
    caps_words = re.findall(r'\b[A-Z]{3,}\b', original_text)
    if len(caps_words) >= 2:
        high_score += 4
    elif len(caps_words) >= 1:
        high_score += 2
    
    # 3. Family/children mentions increase urgency
    family_keywords = ['family', 'child', 'children', 'baby', 'kid', 'mother', 'father', 'son', 'daughter', 'wife', 'husband', 'parent']
    for keyword in family_keywords:
        if keyword in text:
            high_score += 3
            break  # Count once
    
    # 4. Personal pronouns (I, me, my) with danger words = immediate threat
    if re.search(r'\b(i am|i\'m|me|my)\b', text):
        danger_words = ['dying', 'burning', 'trapped', 'drowning', 'hurt', 'injured', 'bleeding']
        for danger in danger_words:
            if danger in text:
                high_score += 4
                break
    
    # 5. Desperation phrases
    desperation_phrases = [
        'please help', 'help me', 'save me', 'going to die', 
        'can\'t breathe', 'help us', 'save us', 'desperate'
    ]
    for phrase in desperation_phrases:
        if phrase in text:
            high_score += 3
    
    # 6. Numbers indicating casualties/victims
    numbers = re.findall(r'\b(\d+)\s*(people|person|victims?|casualties|injured|dead|trapped)', text)
    if numbers:
        for num_str, _ in numbers:
            num = int(num_str)
            if num >= 10:
                high_score += 5
            elif num >= 5:
                high_score += 4
            elif num >= 2:
                high_score += 3
    
    # 7. Time-sensitive language
    time_urgent = ['now', 'immediately', 'right now', 'asap', 'urgent', 'quickly', 'fast', 'hurry']
    time_count = sum(1 for word in time_urgent if word in text)
    high_score += time_count * 2
    
    # 8. Negation of safety ("not safe", "no escape", "can't get out")
    negation_patterns = [
        r'no\s+(escape|exit|way\s+out)',
        r'can\'?t\s+(escape|get\s+out|breathe)',
        r'not\s+safe',
        r'nowhere\s+to\s+go'
    ]
    for pattern in negation_patterns:
        if re.search(pattern, text):
            high_score += 4
    
    # SEVERITY DETERMINATION
    
    # Critical score threshold - automatic High severity
    if critical_score >= 5:
        return 'High'
    
    # Calculate net score
    net_score = (critical_score * 2) + high_score - low_score
    
    # If description is very short (< 5 words) and has low net score, classify as Low
    if word_count < 5 and net_score < 6:
        return 'Low'
    
    # More aggressive High severity detection
    if net_score >= 8:
        return 'High'
    elif net_score >= 4 and low_score == 0:
        return 'High'  # If no low indicators and moderate high score
    elif net_score <= -4 or (net_score <= 0 and word_count < 5):
        return 'Low'
    else:
        return 'Medium'


def detect_severity_with_score(description: str) -> Dict[str, object]:
    """
    Detect severity and return detailed scoring information.
    
    Args:
        description (str): The incident description text
        
    Returns:
        dict: {
            'severity': str,
            'score': int,
            'critical_indicators': int,
            'high_indicators': int,
            'low_indicators': int,
            'confidence': str,
            'reasoning': str
        }
    """
    if not description:
        return {
            'severity': 'Medium',
            'score': 0,
            'critical_indicators': 0,
            'high_indicators': 0,
            'low_indicators': 0,
            'confidence': 'Low',
            'reasoning': 'No description provided'
        }
    
    text = description.lower().strip()
    
    critical_score = 0
    high_score = 0
    low_score = 0
    critical_indicators = 0
    high_indicators = 0
    low_indicators = 0
    
    # Critical keywords
    for keyword, weight in CRITICAL_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            critical_indicators += matches
            critical_score += matches * weight
    
    # High severity keywords
    for keyword, weight in HIGH_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            high_indicators += matches
            high_score += matches * weight
    
    # Low severity keywords
    for keyword, weight in LOW_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            low_indicators += matches
            low_score += matches * weight
    
    # Determine severity
    severity = detect_severity(description)
    net_score = (critical_score * 2) + high_score - low_score
    
    # Generate reasoning
    reasoning_parts = []
    if critical_indicators > 0:
        reasoning_parts.append(f"{critical_indicators} life-threatening indicator(s)")
    if high_indicators > 0:
        reasoning_parts.append(f"{high_indicators} high-urgency indicator(s)")
    if low_indicators > 0:
        reasoning_parts.append(f"{low_indicators} low-priority indicator(s)")
    
    reasoning = ", ".join(reasoning_parts) if reasoning_parts else "No clear indicators"
    
    # Determine confidence
    total_indicators = critical_indicators + high_indicators + low_indicators
    if total_indicators >= 5 or critical_indicators >= 2:
        confidence = 'High'
    elif total_indicators >= 2:
        confidence = 'Medium'
    else:
        confidence = 'Low'
    
    return {
        'severity': severity,
        'score': net_score,
        'critical_indicators': critical_indicators,
        'high_indicators': high_indicators,
        'low_indicators': low_indicators,
        'confidence': confidence,
        'reasoning': reasoning
    }
    """
    Detect severity and return detailed scoring information.
    
    Args:
        description (str): The incident description text
        
    Returns:
        dict: {
            'severity': str,
            'score': int,
            'high_indicators': int,
            'low_indicators': int,
            'confidence': str
        }
    """
    if not description:
        return {
            'severity': 'Medium',
            'score': 0,
            'high_indicators': 0,
            'low_indicators': 0,
            'confidence': 'Low'
        }
    
    text = description.lower().strip()
    
    high_score = 0
    low_score = 0
    high_indicators = 0
    low_indicators = 0
    
    # High severity keywords
    for keyword, weight in HIGH_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            high_indicators += matches
            high_score += matches * weight
    
    # Low severity keywords
    for keyword, weight in LOW_SEVERITY_KEYWORDS.items():
        pattern = r'\b' + re.escape(keyword) + r'\b'
        matches = len(re.findall(pattern, text))
        if matches > 0:
            low_indicators += matches
            low_score += matches * weight
    
    # Additional heuristics
    exclamation_count = text.count('!')
    if exclamation_count > 2:
        high_score += 2
        high_indicators += 1
    
    caps_words = re.findall(r'\b[A-Z]{3,}\b', description)
    if caps_words:
        high_score += len(caps_words)
        high_indicators += len(caps_words)
    
    # Determine severity
    net_score = high_score - low_score
    
    if net_score >= 5:
        severity = 'High'
    elif net_score <= -3:
        severity = 'Low'
    else:
        severity = 'Medium'
    
    # Determine confidence based on number of indicators
    total_indicators = high_indicators + low_indicators
    if total_indicators >= 5:
        confidence = 'High'
    elif total_indicators >= 2:
        confidence = 'Medium'
    else:
        confidence = 'Low'
    
    return {
        'severity': severity,
        'score': net_score,
        'high_indicators': high_indicators,
        'low_indicators': low_indicators,
        'confidence': confidence
    }


def get_severity_explanation(description: str) -> str:
    """
    Generate a human-readable explanation of why a severity was assigned.
    
    Args:
        description (str): The incident description text
        
    Returns:
        str: Explanation of severity determination
    """
    result = detect_severity_with_score(description)
    severity = result['severity']
    high_ind = result['high_indicators']
    low_ind = result['low_indicators']
    
    if severity == 'High':
        return f"High severity: {high_ind} urgency indicators detected. Immediate response required."
    elif severity == 'Low':
        return f"Low severity: {low_ind} low-priority indicators detected. Standard response appropriate."
    else:
        return f"Medium severity: Balanced indicators ({high_ind} high, {low_ind} low). Normal response protocol."
