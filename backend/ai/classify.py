"""
Text Classification Module
Automatically categorizes incident reports into predefined emergency types.
Uses enhanced keyword-based classification with context awareness.
"""
import re
from typing import Dict, List, Any


# Enhanced emergency category keywords with context
CATEGORY_KEYWORDS = {
    'Fire': [
        # Direct fire words
        'fire', 'flame', 'flames', 'smoke', 'smoking', 'burning', 'burnt', 'burned',
        'blaze', 'combustion', 'ignition', 'ignited',
        # Fire-related emergencies
        'explosion', 'exploded', 'gas leak', 'smoke detector', 'fire alarm',
        # Fire damage
        'charred', 'scorched', 'ashes', 'engulfed', 'ablaze', 'on fire',
        # Fire spread
        'spreading fire', 'out of control fire', 'wildfire', 'house fire', 'building fire'
    ],
    'Flood': [
        # Water disasters
        'flood', 'flooding', 'flooded', 'water', 'rain', 'heavy rain', 'rainfall',
        'storm', 'overflow', 'overflowing', 'submerged', 'waterlogged', 'underwater',
        # Water sources
        'drainage', 'river', 'tsunami', 'deluge', 'inundation', 'dam breach',
        'burst pipe', 'water leak', 'sewage',
        # Water levels
        'rising water', 'water level', 'knee-deep', 'waist-deep', 'chest-deep'
    ],
    'Medical': [
        # Injuries
        'injured', 'hurt', 'pain', 'painful', 'ache', 'bleeding', 'blood',
        'wound', 'wounded', 'cut', 'laceration', 'bruise', 'broken bone', 'fracture',
        # Medical emergencies
        'unconscious', 'fainted', 'collapsed', 'seizure', 'convulsion',
        'heart attack', 'cardiac', 'stroke', 'chest pain',
        'breathing', 'can\'t breathe', 'difficulty breathing', 'shortness of breath',
        'choking', 'suffocating',
        # Medical response
        'ambulance', 'medical', 'hospital', 'doctor', 'nurse', 'paramedic',
        'sick', 'ill', 'casualty', 'victim', 'patient',
        # Specific conditions
        'overdose', 'poisoning', 'allergic reaction', 'diabetic', 'asthma attack'
    ],
    'Accident': [
        # General accidents
        'accident', 'crash', 'crashed', 'collision', 'collided', 'hit',
        'impact', 'smash', 'wreck', 'wrecked',
        # Vehicle types
        'vehicle', 'car', 'truck', 'bus', 'van', 'bike', 'bicycle', 'motorcycle',
        'scooter', 'train', 'tram',
        # Accident types
        'overturned', 'rolled over', 'derailed', 'head-on', 'rear-end',
        'side-swipe', 'pedestrian', 'hit and run'
    ],
    'Collapse': [
        # Structure collapse
        'collapse', 'collapsed', 'collapsing', 'building collapse', 'structure collapse',
        'fallen', 'falling', 'crumbled', 'crumbling', 'caved in',
        # Structures
        'building', 'structure', 'wall', 'roof', 'ceiling', 'floor', 'bridge',
        # Collapse results
        'rubble', 'debris', 'wreckage', 'destroyed', 'damaged severely',
        # Causes
        'earthquake', 'landslide', 'mudslide', 'sinkhole',
        # Victims
        'trapped', 'trapped under', 'buried', 'buried under', 'pinned', 'stuck'
    ],
    'Other': []  # Default category
}


def classify_incident(description: str) -> str:
    """
    Classify an incident description into one of the predefined categories.
    
    Uses enhanced keyword matching with context awareness:
    - Prioritizes exact phrase matches
    - Considers surrounding context
    - Handles compound emergencies (e.g., "fire and explosion")
    
    Args:
        description (str): The incident description text
        
    Returns:
        str: One of ['Fire', 'Flood', 'Medical', 'Accident', 'Collapse', 'Other']
    """
    if not description:
        return 'Other'
    
    # Normalize text
    text = description.lower().strip()
    
    # Score each category
    category_scores = {}
    
    for category, keywords in CATEGORY_KEYWORDS.items():
        if category == 'Other':
            continue
            
        score = 0
        matched_keywords = []
        
        for keyword in keywords:
            # Use word boundaries for single words, exact matching for phrases
            if ' ' in keyword:
                # Phrase match
                if keyword in text:
                    score += 3  # Phrases are more specific
                    matched_keywords.append(keyword)
            else:
                # Single word match with boundaries
                pattern = r'\b' + re.escape(keyword) + r'\b'
                matches = re.findall(pattern, text)
                if matches:
                    score += len(matches)
                    matched_keywords.append(keyword)
        
        # Bonus for multiple different keywords (indicates stronger category match)
        if len(set(matched_keywords)) >= 3:
            score += 2
        
        category_scores[category] = score
    
    # Special handling for compound emergencies
    # If multiple categories score high, choose the most critical one
    if category_scores:
        max_score = max(category_scores.values())
        
        if max_score > 0:
            # Get all categories with max score
            top_categories = [cat for cat, score in category_scores.items() if score == max_score]
            
            # Priority order for compound emergencies (most critical first)
            priority = ['Fire', 'Collapse', 'Medical', 'Flood', 'Accident']
            
            for priority_cat in priority:
                if priority_cat in top_categories:
                    return priority_cat
            
            # If not in priority list, return first match
            return top_categories[0]
    
    # Default to 'Other' if no keywords matched
    return 'Other'


def classify_incident_with_confidence(description: str) -> Dict[str, Any]:
    """
    Classify incident and return confidence scores for all categories.
    
    Args:
        description (str): The incident description text
        
    Returns:
        dict: {
            'category': str,
            'confidence': float,
            'scores': dict of all category scores,
            'matches': list of matched keywords
        }
    """
    if not description:
        return {
            'category': 'Other',
            'confidence': 0.0,
            'scores': {},
            'matches': []
        }
    
    text = description.lower().strip()
    category_scores = {}
    category_matches = {}
    
    # Calculate raw scores
    for category, keywords in CATEGORY_KEYWORDS.items():
        if category == 'Other':
            continue
            
        score = 0
        matches = []
        
        for keyword in keywords:
            if ' ' in keyword:
                if keyword in text:
                    score += 3
                    matches.append(keyword)
            else:
                pattern = r'\b' + re.escape(keyword) + r'\b'
                found = re.findall(pattern, text)
                if found:
                    score += len(found)
                    matches.append(keyword)
        
        # Bonus for diversity
        if len(set(matches)) >= 3:
            score += 2
            
        category_scores[category] = score
        category_matches[category] = matches
    
    # Calculate total and normalize
    total_score = sum(category_scores.values())
    
    if total_score > 0:
        # Normalize scores to percentages
        normalized_scores = {
            cat: round((score / total_score) * 100, 2)
            for cat, score in category_scores.items()
        }
        
        # Find best category
        best_category = max(normalized_scores, key=lambda x: normalized_scores[x])
        confidence = normalized_scores[best_category]
        
        return {
            'category': best_category,
            'confidence': confidence,
            'scores': normalized_scores,
            'matches': category_matches[best_category]
        }
    
    return {
        'category': 'Other',
        'confidence': 0.0,
        'scores': category_scores,
        'matches': []
    }


def get_category_keywords(category: str) -> List[str]:
    """
    Get the list of keywords associated with a category.
    
    Args:
        category (str): Category name
        
    Returns:
        list: List of keywords for the category
    """
    return CATEGORY_KEYWORDS.get(category, [])


# Optional: Transformer-based classification (commented out for lightweight setup)
# Uncomment and install transformers library to use
"""
from transformers import pipeline

# Initialize classifier (runs once)
try:
    classifier = pipeline(
        "zero-shot-classification",
        model="facebook/bart-large-mnli"
    )
except Exception as e:
    print(f"Could not load transformer model: {e}")
    classifier = None


def classify_incident_transformer(description: str) -> str:
    '''
    Classify incident using a transformer model (BART).
    More accurate but requires more computational resources.
    '''
    if not classifier:
        # Fallback to keyword-based classification
        return classify_incident(description)
    
    categories = ['Fire', 'Flood', 'Medical', 'Accident', 'Collapse', 'Other']
    
    try:
        result = classifier(description, candidate_labels=categories)
        return result['labels'][0]  # Return highest confidence category
    except Exception as e:
        print(f"Transformer classification error: {e}")
        return classify_incident(description)  # Fallback
"""
