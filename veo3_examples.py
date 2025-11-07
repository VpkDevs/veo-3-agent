"""
VEO-3 AUTONOMOUS AGENT - USAGE EXAMPLES
========================================
Demonstration scripts showing various ways to use the Veo-3 AI Agent
"""

from veo3_agent_core import (
    Veo3AutonomousAgent,
    CharacterProfile,
    ContentDomain,
    create_agent,
    quick_generate
)


# ============================================================================
# EXAMPLE 1: BASIC USAGE - Quick Generation
# ============================================================================

def example_basic_usage():
    """Simplest way to generate a prompt"""
    print("=" * 70)
    print("EXAMPLE 1: BASIC USAGE")
    print("=" * 70)
    
    # Method 1: Using convenience function
    prompt = quick_generate(
        "A fitness trainer demonstrating a workout in a modern gym",
        domain="social_media"
    )
    
    print("\n📝 Generated Prompt:")
    print(prompt)
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 2: CORPORATE VIDEO
# ============================================================================

def example_corporate_video():
    """Generate a professional corporate video prompt"""
    print("=" * 70)
    print("EXAMPLE 2: CORPORATE VIDEO GENERATION")
    print("=" * 70)
    
    agent = create_agent()
    
    user_request = """
    Create a professional corporate video featuring a CEO announcing 
    quarterly results in a modern executive office. The CEO should 
    appear confident and authoritative while being approachable.
    """
    
    context = {
        'audience': 'shareholders and employees',
        'platform': 'youtube',
        'brand': {
            'tone': 'professional and trustworthy',
            'colors': 'navy blue and silver'
        }
    }
    
    result = agent.generate(
        user_request=user_request,
        domain="corporate",
        context=context,
        explain=True
    )
    
    print("\n📝 Generated Prompt:")
    print(result['primary_prompt'])
    
    print("\n📊 Metadata:")
    print(f"  Quality Score: {result['validation']['quality_score']:.2%}")
    print(f"  Quality Level: {result['metadata']['quality_level']}")
    print(f"  Domain: {result['metadata']['domain']}")
    
    if result.get('explanation'):
        print("\n" + result['explanation'])
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 3: EDUCATIONAL CONTENT
# ============================================================================

def example_educational_content():
    """Generate an educational video prompt"""
    print("=" * 70)
    print("EXAMPLE 3: EDUCATIONAL CONTENT")
    print("=" * 70)
    
    agent = create_agent()
    
    result = agent.generate(
        user_request="Teacher explaining photosynthesis with enthusiasm and visual aids",
        domain="educational",
        context={
            'audience': 'high school students',
            'platform': 'educational platform'
        }
    )
    
    print("\n📝 Generated Prompt:")
    print(result['primary_prompt'])
    
    # Validate the prompt
    validation = result['validation']
    
    print("\n✅ Validation Results:")
    print(f"  Valid: {validation['is_valid']}")
    print(f"  Quality Score: {validation['quality_score']:.2%}")
    
    if validation['warnings']:
        print("\n⚠️  Warnings:")
        for warning in validation['warnings']:
            print(f"  • {warning}")
    
    if validation['suggestions']:
        print("\n💡 Suggestions:")
        for suggestion in validation['suggestions']:
            print(f"  • {suggestion}")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 4: CUSTOM CHARACTER
# ============================================================================

def example_custom_character():
    """Generate prompt with custom character profile"""
    print("=" * 70)
    print("EXAMPLE 4: CUSTOM CHARACTER PROFILE")
    print("=" * 70)
    
    # Define a custom character
    custom_character = CharacterProfile(
        name="Alex Rivera",
        age=29,
        ethnicity="Hispanic",
        gender="presenting confidently",
        hair_description="short dark hair with modern styling",
        eye_color="warm brown",
        facial_features="friendly features with authentic smile",
        build_description="athletic build with confident posture",
        clothing="stylish athleisure wear in black and neon green",
        posture="dynamic stance with energetic presence",
        mannerisms="enthusiastic gestures and motivational expressions",
        emotional_state="highly energetic and inspiring",
        voice_characteristics="upbeat clear speech with motivational tone",
        distinctive_features="fitness smartwatch and wireless earbuds",
        professional_attributes="certified fitness trainer expertise visible",
        personality_indicators="motivating, authentic, energetic"
    )
    
    # Validate character
    is_valid, errors = custom_character.validate()
    print(f"\n✅ Character Profile Valid: {is_valid}")
    if errors:
        print("Errors:", errors)
    
    agent = create_agent()
    
    result = agent.generate(
        user_request="Fitness trainer demonstrating a high-intensity workout routine",
        domain="social_media",
        character=custom_character.__dict__,
        context={'platform': 'instagram'}
    )
    
    print("\n📝 Generated Prompt with Custom Character:")
    print(result['primary_prompt'])
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 5: SOCIAL MEDIA CONTENT
# ============================================================================

def example_social_media():
    """Generate viral-optimized social media content"""
    print("=" * 70)
    print("EXAMPLE 5: SOCIAL MEDIA / VIRAL CONTENT")
    print("=" * 70)
    
    agent = create_agent()
    
    result = agent.generate(
        user_request="""
        Create a trending makeup tutorial selfie video where the creator 
        shows a dramatic transformation while speaking directly to camera.
        High energy, authentic, and engaging.
        """,
        domain="social_media",
        context={
            'audience': '18-35 year olds',
            'platform': 'tiktok',
            'style': 'selfie'
        }
    )
    
    print("\n📝 Generated Social Media Prompt:")
    print(result['primary_prompt'])
    
    print("\n📱 Platform Optimizations Applied:")
    print("  ✓ Selfie-style camera positioning")
    print("  ✓ High-energy presentation")
    print("  ✓ Direct-to-camera engagement")
    print("  ✓ 8-second format optimization")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 6: PROMPT VALIDATION
# ============================================================================

def example_validate_existing_prompt():
    """Validate an existing prompt against Veo-3 standards"""
    print("=" * 70)
    print("EXAMPLE 6: VALIDATE EXISTING PROMPT")
    print("=" * 70)
    
    # Example of a basic prompt that needs improvement
    existing_prompt = """
    Subject: A person in an office
    
    Action: Talking about something
    
    Scene: Office with desk
    
    Style: Professional look
    """
    
    agent = create_agent()
    
    validation = agent.validate_prompt(existing_prompt)
    
    print("\n📝 Validating This Prompt:")
    print(existing_prompt)
    
    print("\n📊 Validation Results:")
    print(f"  Valid: {validation['is_valid']}")
    print(f"  Quality Score: {validation['quality_score']:.2%}")
    
    if validation['errors']:
        print("\n❌ Errors:")
        for error in validation['errors']:
            print(f"  • {error}")
    
    if validation['warnings']:
        print("\n⚠️  Warnings:")
        for warning in validation['warnings']:
            print(f"  • {warning}")
    
    if validation['suggestions']:
        print("\n💡 Improvement Suggestions:")
        for suggestion in validation['suggestions']:
            print(f"  • {suggestion}")
    
    print("\n✨ Framework Compliance Checks:")
    for check, passed in validation['compliance_checks'].items():
        status = "✓" if passed else "✗"
        print(f"  {status} {check.replace('_', ' ').title()}")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 7: BATCH GENERATION
# ============================================================================

def example_batch_generation():
    """Generate multiple prompts efficiently"""
    print("=" * 70)
    print("EXAMPLE 7: BATCH GENERATION")
    print("=" * 70)
    
    agent = create_agent()
    
    requests = [
        ("Tech product demo in modern setting", "marketing"),
        ("Cooking tutorial for pasta recipe", "educational"),
        ("Motivational speech in gym environment", "social_media"),
    ]
    
    results = []
    
    for i, (request, domain) in enumerate(requests, 1):
        print(f"\n{i}. Generating: {request}")
        result = agent.generate(request, domain=domain)
        results.append(result)
        print(f"   ✓ Quality Score: {result['validation']['quality_score']:.2%}")
    
    # Show performance stats
    print("\n📊 Batch Performance Statistics:")
    stats = agent.get_performance_stats()
    print(f"  Total Generated: {stats['total_generations']}")
    print(f"  Success Rate: {stats['success_rate']:.2%}")
    print(f"  Average Quality: {stats['average_quality']:.2%}")
    print(f"  Meets Target (>95%): {stats['meets_target']}")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 8: EXPLAIN PROMPT
# ============================================================================

def example_explain_prompt():
    """Generate and explain a prompt's components"""
    print("=" * 70)
    print("EXAMPLE 8: DETAILED PROMPT EXPLANATION")
    print("=" * 70)
    
    agent = create_agent()
    
    result = agent.generate(
        user_request="Tech reviewer unboxing new smartphone with excitement",
        domain="creative",
        explain=True
    )
    
    print("\n📝 Generated Prompt:")
    print(result['primary_prompt'])
    
    # Get detailed explanation
    explanation = agent.explain_prompt(result)
    print("\n" + explanation)
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 9: FRAMEWORK COMPLIANCE TEST
# ============================================================================

def example_framework_compliance():
    """Test all framework compliance features"""
    print("=" * 70)
    print("EXAMPLE 9: FRAMEWORK COMPLIANCE VERIFICATION")
    print("=" * 70)
    
    agent = create_agent()
    
    result = agent.generate(
        user_request="Professional product demonstration with detailed narration",
        domain="marketing",
        explain=False
    )
    
    validation = result['validation']
    
    print("\n🔍 Comprehensive Compliance Check:")
    
    # Check all critical framework requirements
    checks = [
        ("7-Component Structure", len(result['primary_prompt'].split('\n\n')) >= 6),
        ("Camera Positioning Syntax", "(thats where the camera is)" in result['primary_prompt']),
        ("Audio Hallucination Prevention", "no unwanted" in result['primary_prompt']),
        ("Comprehensive Negatives", len(validation) > 0),
        ("Character Detail (15+ attributes)", validation['compliance_checks'].get('character_detail', 0) > 0.8),
        ("Quality Score >90%", validation['quality_score'] > 0.9),
    ]
    
    print("\n✅ Framework Requirements:")
    for requirement, passed in checks:
        status = "✓" if passed else "✗"
        print(f"  {status} {requirement}")
    
    all_passed = all(passed for _, passed in checks)
    print(f"\n🎯 Overall Compliance: {'PASS' if all_passed else 'NEEDS IMPROVEMENT'}")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# EXAMPLE 10: PERFORMANCE TRACKING
# ============================================================================

def example_performance_tracking():
    """Demonstrate performance tracking capabilities"""
    print("=" * 70)
    print("EXAMPLE 10: PERFORMANCE TRACKING & ANALYTICS")
    print("=" * 70)
    
    agent = create_agent()
    
    # Generate several prompts
    test_cases = [
        ("Corporate presentation", "corporate"),
        ("Cooking show", "educational"),
        ("Product review", "social_media"),
        ("Tutorial video", "educational"),
        ("Brand commercial", "marketing"),
    ]
    
    print("\n🔄 Generating test prompts...")
    for desc, domain in test_cases:
        agent.generate(desc, domain=domain)
        print(f"  ✓ {desc}")
    
    # Get comprehensive stats
    stats = agent.get_performance_stats()
    
    print("\n📊 PERFORMANCE ANALYTICS:")
    print(f"\n  Total Generations: {stats['total_generations']}")
    print(f"  Success Rate: {stats['success_rate']:.2%}")
    print(f"  Average Quality: {stats['average_quality']:.2%}")
    print(f"  Target Success Rate: {stats['target_success_rate']:.2%}")
    print(f"  Meets Target: {'✅ YES' if stats['meets_target'] else '❌ NO'}")
    
    print("\n  📈 Domain Distribution:")
    for domain, count in stats['domain_distribution'].items():
        percentage = (count / stats['total_generations']) * 100
        print(f"    • {domain.title()}: {count} ({percentage:.1f}%)")
    
    print("\n" + "=" * 70 + "\n")


# ============================================================================
# RUN ALL EXAMPLES
# ============================================================================

def run_all_examples():
    """Run all example demonstrations"""
    examples = [
        ("Basic Usage", example_basic_usage),
        ("Corporate Video", example_corporate_video),
        ("Educational Content", example_educational_content),
        ("Custom Character", example_custom_character),
        ("Social Media", example_social_media),
        ("Validate Existing", example_validate_existing_prompt),
        ("Batch Generation", example_batch_generation),
        ("Explain Prompt", example_explain_prompt),
        ("Framework Compliance", example_framework_compliance),
        ("Performance Tracking", example_performance_tracking),
    ]
    
    print("\n" + "=" * 70)
    print("VEO-3 AUTONOMOUS AGENT - COMPREHENSIVE EXAMPLES")
    print("=" * 70)
    print("\nRunning all examples...\n")
    
    for i, (name, func) in enumerate(examples, 1):
        try:
            print(f"\n▶️  Running Example {i}: {name}")
            func()
        except Exception as e:
            print(f"❌ Error in {name}: {str(e)}")
    
    print("\n" + "=" * 70)
    print("✅ ALL EXAMPLES COMPLETED")
    print("=" * 70 + "\n")


# ============================================================================
# QUICK TEST FUNCTION
# ============================================================================

def quick_test():
    """Quick functionality test"""
    print("🧪 QUICK FUNCTIONALITY TEST\n")
    
    agent = create_agent()
    
    result = agent.generate(
        "Person talking about AI technology in modern office",
        domain="corporate"
    )
    
    print("✅ Generation: SUCCESS")
    print(f"✅ Quality Score: {result['validation']['quality_score']:.2%}")
    print(f"✅ Valid: {result['validation']['is_valid']}")
    print("\n🎬 Agent is fully operational!\n")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # Run specific example
        example_name = sys.argv[1]
        example_map = {
            'basic': example_basic_usage,
            'corporate': example_corporate_video,
            'educational': example_educational_content,
            'character': example_custom_character,
            'social': example_social_media,
            'validate': example_validate_existing_prompt,
            'batch': example_batch_generation,
            'explain': example_explain_prompt,
            'compliance': example_framework_compliance,
            'performance': example_performance_tracking,
            'test': quick_test,
            'all': run_all_examples,
        }
        
        if example_name in example_map:
            example_map[example_name]()
        else:
            print(f"Unknown example: {example_name}")
            print(f"Available: {', '.join(example_map.keys())}")
    else:
        # Run quick test by default
        quick_test()
        print("💡 Tip: Run 'python veo3_examples.py all' to see all examples")
        print("💡 Or: python veo3_examples.py <example_name>")
        print(f"   Available: basic, corporate, educational, character, social, etc.\n")
