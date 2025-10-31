#!/usr/bin/env python3
"""
Test script for the improved AI severity detection and classification
"""
import sys
sys.path.insert(0, 'backend')

from ai.severity import detect_severity_with_score
from ai.classify import classify_incident_with_confidence

def test_case(description, expected_severity=None):
    """Test a single case"""
    print("\n" + "="*80)
    print(f"TEST: {description[:100]}...")
    print("="*80)
    
    # Test classification
    result = classify_incident_with_confidence(description)
    category = result['category']
    confidence = result['confidence']
    matched_keywords = result['matches']
    
    print(f"\n📂 CATEGORY: {category}")
    print(f"   Confidence: {confidence:.2f}%")
    print(f"   Matched Keywords: {', '.join(matched_keywords[:10])}")
    
    # Test severity
    severity_result = detect_severity_with_score(description)
    severity = severity_result['severity']
    score = severity_result['score']
    reasoning = severity_result['reasoning']
    
    print(f"\n⚠️  SEVERITY: {severity}")
    print(f"   Score: {score}")
    print(f"   Critical indicators: {severity_result['critical_indicators']}")
    print(f"   High indicators: {severity_result['high_indicators']}")
    print(f"   Reasoning: {reasoning}")
    
    if expected_severity:
        status = "✅ PASS" if severity == expected_severity else "❌ FAIL"
        print(f"\n   Expected: {expected_severity} | Got: {severity} | {status}")
    
    return severity, category

if __name__ == "__main__":
    print("\n" + "🔥"*40)
    print("AIDAR AI TESTING - Severity Detection & Classification")
    print("🔥"*40)
    
    # User's critical test case
    print("\n\n🔥 TEST 1: User's Critical Case (Should be HIGH)")
    test_case(
        "I am in fire and my family is burning, and I am half burnt, please help!",
        expected_severity="High"
    )
    
    print("\n\n🚑 TEST 2: Medical Emergency (Should be HIGH)")
    test_case(
        "My father is having a heart attack, he can't breathe and is unconscious! Please send help NOW!",
        expected_severity="High"
    )
    
    print("\n\n💧 TEST 3: Flood - Medium Severity")
    test_case(
        "Water is entering my house from the street. It's knee-deep now.",
        expected_severity="Medium"
    )
    
    print("\n\n🚗 TEST 4: Minor Accident (Should be LOW)")
    test_case(
        "Small fender bender at the intersection. No injuries, just vehicle damage.",
        expected_severity="Low"
    )
    
    print("\n\n🏚️ TEST 5: Building Collapse with Casualties (Should be HIGH)")
    test_case(
        "The building collapsed! At least 10 people are trapped inside! We need rescue teams immediately!",
        expected_severity="High"
    )
    
    print("\n\n🔥 TEST 6: Spreading Fire (Should be HIGH)")
    test_case(
        "Fire is spreading fast in the apartment building! Multiple families trapped on upper floors! Smoke everywhere!",
        expected_severity="High"
    )
    
    print("\n\n" + "="*80)
    print("Testing Complete!")
    print("="*80 + "\n")
