"""
VEO-3 AGENT - QUICK START SCRIPT
=================================
Fastest way to get started with the Veo-3 Agent
"""

from veo3_agent_core import create_agent

def main():
    print("=" * 70)
    print("🎬 VEO-3 AUTONOMOUS AGENT - QUICK START")
    print("=" * 70)
    print("\nInitializing agent...\n")
    
    # Create agent
    agent = create_agent()
    
    # Example 1: Simple generation
    print("📝 Example 1: Simple Corporate Video")
    print("-" * 70)
    
    result = agent.generate(
        user_request="A CEO announcing company achievements in a modern office",
        domain="corporate"
    )
    
    print(result['primary_prompt'])
    print(f"\n✅ Quality Score: {result['validation']['quality_score']:.2%}\n")
    
    # Example 2: Social Media
    print("\n📱 Example 2: Social Media Content")
    print("-" * 70)
    
    result = agent.generate(
        user_request="Fitness trainer showing workout moves with high energy",
        domain="social_media"
    )
    
    print(result['primary_prompt'])
    print(f"\n✅ Quality Score: {result['validation']['quality_score']:.2%}\n")
    
    # Show options
    print("\n" + "=" * 70)
    print("🚀 NEXT STEPS:")
    print("=" * 70)
    print("\n1. Interactive Mode:")
    print("   python veo3_agent_core.py")
    print("\n2. Run All Examples:")
    print("   python veo3_examples.py all")
    print("\n3. Start API Server:")
    print("   python veo3_api.py")
    print("\n4. Run Tests:")
    print("   python test_agent.py")
    print("\n5. Create Custom Prompt:")
    
    print("""
    from veo3_agent_core import create_agent
    
    agent = create_agent()
    result = agent.generate(
        user_request="Your video description here",
        domain="corporate"  # or educational, social_media, creative, etc.
    )
    print(result['primary_prompt'])
    """)
    
    print("\n" + "=" * 70)
    print("📚 Documentation: See README.md")
    print("🌐 Framework: https://github.com/snubroot/Veo-3-Meta-Framework")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()
