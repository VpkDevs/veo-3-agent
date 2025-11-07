# VEO-3 AUTONOMOUS AI AGENT

A complete, production-ready autonomous AI agent for generating professional Veo-3 video prompts based on the [Veo-3 Meta Framework](https://github.com/snubroot/Veo-3-Meta-Framework).

## 🎬 Overview

This AI agent fully internalizes the Veo-3 Meta Framework and autonomously generates professional-grade video prompts with:

- ✅ **7-Component Professional Format** (Subject, Action, Scene, Style, Dialogue, Sounds, Technical)
- ✅ **Character Consistency Framework** (15+ attribute requirement)
- ✅ **Advanced Camera Positioning** (using "(thats where the camera is)" syntax)
- ✅ **Audio Hallucination Prevention**
- ✅ **Quality Validation & Scoring**
- ✅ **Domain-Specific Optimization** (Corporate, Educational, Social Media, Creative, Technical, Marketing)
- ✅ **Performance Tracking & Analytics**

## 🚀 Quick Start

### Installation

```bash
# Clone or download the agent files
cd "veo agent"

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```python
from veo3_agent_core import create_agent

# Create agent instance
agent = create_agent()

# Generate a prompt
result = agent.generate(
    user_request="A fitness trainer demonstrating exercises in a modern gym",
    domain="social_media"
)

# Print the generated prompt
print(result['primary_prompt'])
```

### Interactive Mode

```bash
# Start interactive session
python veo3_agent_core.py
```

The agent will guide you through creating a professional prompt with interactive questions.

## 📚 Features

### 1. **Autonomous Prompt Generation**

The agent analyzes your natural language request and automatically:
- Identifies the appropriate content domain
- Creates detailed character profiles (15+ attributes)
- Designs comprehensive scene environments
- Plans camera movements and positioning
- Engineers audio design with hallucination prevention
- Applies all framework best practices

### 2. **6-Layer Cognitive Architecture**

```
Layer 1: Identity - Role definition and expertise areas
Layer 2: Knowledge - Technical specifications and best practices
Layer 3: Analysis - Requirement parsing and optimization
Layer 4: Generation - Professional format application
Layer 5: Quality - Validation and error prevention
Layer 6: Output - Structured response with alternatives
```

### 3. **Complete Framework Knowledge**

The agent has internalized:
- ✅ Veo-3 technical specifications (8s max, 1080p, 24fps, 16:9)
- ✅ Camera positioning syntax requirements
- ✅ Dialogue formatting (colon syntax to prevent subtitles)
- ✅ Physics-aware prompting keywords
- ✅ Audio environment templates
- ✅ Comprehensive negative prompts
- ✅ Domain-specific optimizations
- ✅ Quality assurance protocols

### 4. **Validation & Quality Scoring**

Every generated prompt is validated against:
- Component completeness (7-component structure)
- Character detail sufficiency (15+ attributes)
- Camera positioning syntax presence
- Audio hallucination prevention
- Dialogue format compliance
- Overall quality score (0-100%)

### 5. **Domain Specialization**

Optimized templates for:
- **Corporate**: Professional presentations, executive content
- **Educational**: Teaching, tutorials, learning content
- **Social Media**: Viral content, selfie videos, trending formats
- **Creative**: Artistic, experimental, original content
- **Technical**: Documentation, instructions, how-to videos
- **Marketing**: Product demos, advertisements, promotional content

## 🛠️ Usage Examples

### Example 1: Corporate Video

```python
agent = create_agent()

result = agent.generate(
    user_request="CEO announcing quarterly results in executive office",
    domain="corporate",
    context={
        'audience': 'shareholders',
        'platform': 'youtube'
    }
)
```

### Example 2: Custom Character

```python
from veo3_agent_core import CharacterProfile

character = CharacterProfile(
    name="Alex Rivera",
    age=29,
    ethnicity="Hispanic",
    gender="presenting confidently",
    hair_description="short dark hair with modern styling",
    eye_color="warm brown",
    # ... (15+ total attributes required)
)

result = agent.generate(
    user_request="Fitness trainer showing workout routine",
    domain="social_media",
    character=character.__dict__
)
```

### Example 3: Validate Existing Prompt

```python
validation = agent.validate_prompt("""
Subject: A person in an office

Action: Talking about something

Scene: Office with desk
""")

print(f"Valid: {validation['is_valid']}")
print(f"Quality Score: {validation['quality_score']:.2%}")
print(f"Suggestions: {validation['suggestions']}")
```

### Example 4: Batch Generation

```python
requests = [
    ("Product demo in modern setting", "marketing"),
    ("Cooking tutorial for pasta", "educational"),
    ("Motivational speech in gym", "social_media"),
]

for request, domain in requests:
    result = agent.generate(request, domain=domain)
    print(f"Quality: {result['validation']['quality_score']:.2%}")
```

## 🌐 REST API

Start the API server:

```bash
python veo3_api.py
```

The API provides endpoints for:

### Generate Prompt
```bash
POST http://localhost:5000/generate
Content-Type: application/json
X-API-Key: your-api-key

{
    "user_request": "Description of video",
    "domain": "corporate",
    "context": {
        "audience": "professionals",
        "platform": "youtube"
    }
}
```

### Validate Prompt
```bash
POST http://localhost:5000/validate
Content-Type: application/json
X-API-Key: your-api-key

{
    "prompt": "Your prompt text here"
}
```

### Get Statistics
```bash
GET http://localhost:5000/stats
X-API-Key: your-api-key
```

**API Documentation**: Visit `http://localhost:5000/docs` when server is running.

**Development Mode** (no API key required):
```bash
VEO3_DEV_MODE=true python veo3_api.py
```

## 📖 Complete Examples

Run the comprehensive example suite:

```bash
# Run all examples
python veo3_examples.py all

# Run specific example
python veo3_examples.py corporate
python veo3_examples.py educational
python veo3_examples.py social
python veo3_examples.py validate
python veo3_examples.py batch
```

Available examples:
1. Basic Usage - Quick generation
2. Corporate Video - Professional business content
3. Educational Content - Teaching and tutorials
4. Custom Character - Define detailed character profiles
5. Social Media - Viral, trending content
6. Validate Existing - Check prompt quality
7. Batch Generation - Multiple prompts efficiently
8. Explain Prompt - Detailed component breakdown
9. Framework Compliance - Verify all standards met
10. Performance Tracking - Analytics and metrics

## 📊 Performance & Quality

The agent tracks:
- **Generation Success Rate** (Target: >95%)
- **Character Consistency** (Target: >98%)
- **Audio-Visual Sync** (Target: >97%)
- **Professional Quality** (Target: >96%)
- **Brand Compliance** (Target: 100%)

Access statistics:
```python
stats = agent.get_performance_stats()
print(f"Success Rate: {stats['success_rate']:.2%}")
print(f"Average Quality: {stats['average_quality']:.2%}")
```

## 🎯 Framework Compliance

The agent ensures:

✅ **7-Component Structure**
- Subject (character with 15+ attributes)
- Action (detailed movements and behaviors)
- Scene (10+ environmental elements)
- Style (camera, lighting, visual aesthetic)
- Dialogue (proper colon syntax)
- Sounds (audio with hallucination prevention)
- Technical (comprehensive negative prompts)

✅ **Critical Veo-3 Syntax**
- Camera positioning: `(thats where the camera is)`
- Dialogue format: `says: "text"` (prevents subtitles)
- Physics awareness: Realistic motion keywords
- Audio prevention: "no unwanted" phrases

✅ **Quality Standards**
- Detailed character descriptions (100+ words)
- Comprehensive scene descriptions (10+ elements)
- Professional camera and lighting specs
- Domain-appropriate optimization
- Complete negative prompts (80+ words)

## 🔧 Configuration

### Environment Variables

```bash
# API Configuration
VEO3_API_KEY=your-custom-api-key
VEO3_API_HOST=0.0.0.0
VEO3_API_PORT=5000
VEO3_DEV_MODE=true  # Disable API authentication
VEO3_DEBUG=false
```

### Custom Configuration

```python
# Modify knowledge base
from veo3_agent_core import Veo3KnowledgeBase

kb = Veo3KnowledgeBase()
kb.AUDIO_ENVIRONMENTS['custom'] = "your audio design"
```

## 📋 Requirements

```
Python 3.8+
No external dependencies for core agent
Optional: flask, flask-cors for REST API
```

## 🏗️ Architecture

```
veo3_agent_core.py          # Main agent implementation
├── CharacterProfile        # 15+ attribute character system
├── Veo3Prompt             # 7-component prompt structure
├── Veo3KnowledgeBase      # Complete framework knowledge
├── Veo3CognitiveArchitecture  # 6-layer reasoning system
├── Veo3PromptGenerator    # 4-phase generation engine
├── Veo3Validator          # Quality assurance system
├── Veo3PerformanceTracker # Analytics and metrics
└── Veo3AutonomousAgent    # Main agent interface

veo3_examples.py           # Comprehensive usage examples
veo3_api.py               # REST API interface
```

## 🎓 Learning Resources

- **Framework Documentation**: [Veo-3 Meta Framework](https://github.com/snubroot/Veo-3-Meta-Framework)
- **Official Veo Docs**: [Google Vertex AI](https://cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)
- **Community**: Discord, Reddit r/PromptEngineering

## 🔬 Advanced Features

### Meta-Learning
The agent tracks performance and can identify optimization opportunities.

### Cross-Domain Adaptation
Seamlessly switch between content domains with automatic optimization.

### Framework Attribution
All generated prompts include proper attribution to the Veo-3 Meta Framework.

### Explanation System
Request detailed explanations of generation decisions and component choices.

## 🤝 Contributing

This agent is built on the comprehensive Veo-3 Meta Framework. To contribute:

1. Test new prompt techniques
2. Report issues or improvements
3. Share successful prompts
4. Contribute to the framework knowledge base

## 📄 License

This implementation respects the Veo-3 Meta Framework attribution requirements. When using:
- Credit the framework source
- Reference the documentation
- Maintain attribution in outputs

## 🎬 Attribution

**Framework**: [Veo-3 Meta Framework](https://github.com/snubroot/Veo-3-Meta-Framework)  
**Agent Version**: 2.0  
**Built by**: GPT-5 Autonomous Agent Builder  
**Updated**: November 2025

---

## 🚀 Get Started Now

```python
from veo3_agent_core import create_agent

agent = create_agent()
result = agent.generate("Your video concept here")
print(result['primary_prompt'])
```

**Ready to create professional Veo-3 prompts autonomously!** 🎬✨
