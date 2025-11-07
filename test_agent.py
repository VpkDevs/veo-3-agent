#!/usr/bin/env python3
"""
VEO-3 AUTONOMOUS AGENT - TEST SUITE
====================================
Comprehensive test suite for validating agent functionality
"""

import unittest
from veo3_agent_core import (
    Veo3AutonomousAgent,
    CharacterProfile,
    Veo3Prompt,
    Veo3KnowledgeBase,
    Veo3Validator,
    ContentDomain,
    PromptQualityLevel
)


class TestCharacterProfile(unittest.TestCase):
    """Test character profile creation and validation"""
    
    def test_character_creation(self):
        """Test creating a valid character profile"""
        char = CharacterProfile(
            name="Test Character",
            age=30,
            ethnicity="diverse",
            gender="presenting",
            hair_description="styled hair",
            eye_color="blue",
            facial_features="symmetrical",
            build_description="athletic",
            clothing="professional attire",
            posture="confident",
            mannerisms="expressive",
            emotional_state="enthusiastic",
            voice_characteristics="clear speech"
        )
        
        is_valid, errors = char.validate()
        self.assertTrue(is_valid)
        self.assertEqual(len(errors), 0)
    
    def test_character_validation_failure(self):
        """Test character validation with missing attributes"""
        char = CharacterProfile(
            name="Incomplete",
            age=0,  # Missing most attributes
            ethnicity="",
            gender="",
            hair_description="",
            eye_color="",
            facial_features="",
            build_description="",
            clothing="",
            posture="",
            mannerisms="",
            emotional_state="",
            voice_characteristics=""
        )
        
        is_valid, errors = char.validate()
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)
    
    def test_character_to_veo3_description(self):
        """Test character description generation"""
        char = CharacterProfile(
            name="Alex",
            age=25,
            ethnicity="diverse",
            gender="presenting",
            hair_description="short hair",
            eye_color="brown",
            facial_features="friendly",
            build_description="average",
            clothing="casual",
            posture="relaxed",
            mannerisms="animated",
            emotional_state="happy",
            voice_characteristics="warm"
        )
        
        description = char.to_veo3_description()
        self.assertIn("Alex", description)
        self.assertIn("25", description)
        self.assertIn("brown", description)


class TestVeo3Prompt(unittest.TestCase):
    """Test Veo-3 prompt structure and validation"""
    
    def test_prompt_creation(self):
        """Test creating a prompt"""
        prompt = Veo3Prompt(
            subject="A person",
            action="walking",
            scene="office",
            style="professional",
            technical_negative="no artifacts"
        )
        
        self.assertIsNotNone(prompt.prompt_id)
        self.assertEqual(prompt.subject, "A person")
    
    def test_prompt_validation_complete(self):
        """Test validation of complete prompt"""
        prompt = Veo3Prompt(
            subject="Detailed character description",
            action="specific actions",
            scene="detailed environment",
            style="camera and lighting",
            dialogue="character speech",
            sounds="audio design",
            technical_negative="comprehensive negatives"
        )
        
        is_valid, errors = prompt.validate()
        self.assertTrue(is_valid)
        self.assertEqual(prompt.quality_level, PromptQualityLevel.ADVANCED)
    
    def test_prompt_validation_incomplete(self):
        """Test validation of incomplete prompt"""
        prompt = Veo3Prompt(
            subject="Person"
            # Missing required components
        )
        
        is_valid, errors = prompt.validate()
        self.assertFalse(is_valid)
        self.assertGreater(len(errors), 0)
    
    def test_prompt_formatting(self):
        """Test formatted string output"""
        prompt = Veo3Prompt(
            subject="Test Subject",
            action="Test Action",
            scene="Test Scene"
        )
        
        formatted = prompt.to_formatted_string()
        self.assertIn("Subject:", formatted)
        self.assertIn("Test Subject", formatted)


class TestVeo3KnowledgeBase(unittest.TestCase):
    """Test knowledge base and framework knowledge"""
    
    def test_technical_specs(self):
        """Test technical specifications"""
        kb = Veo3KnowledgeBase()
        
        self.assertEqual(kb.TECHNICAL_SPECS['max_duration'], 8)
        self.assertEqual(kb.TECHNICAL_SPECS['resolution'], '1080p')
        self.assertEqual(kb.TECHNICAL_SPECS['frame_rate'], 24)
    
    def test_negative_prompts(self):
        """Test negative prompt generation"""
        kb = Veo3KnowledgeBase()
        
        universal = kb.UNIVERSAL_NEGATIVES
        self.assertIn("subtitles", universal)
        self.assertIn("watermark", universal)
        
        corporate = kb.get_complete_negative_prompt(ContentDomain.CORPORATE)
        self.assertIn("no casual attire", corporate)
    
    def test_audio_environments(self):
        """Test audio environment templates"""
        kb = Veo3KnowledgeBase()
        
        audio = kb.get_audio_design('studio', prevent_hallucination=True)
        self.assertIn("clean studio acoustics", audio)
        self.assertIn("no unwanted", audio)
    
    def test_camera_syntax(self):
        """Test critical camera syntax"""
        kb = Veo3KnowledgeBase()
        
        self.assertEqual(kb.CAMERA_POSITION_SYNTAX, "(thats where the camera is)")


class TestVeo3Validator(unittest.TestCase):
    """Test validation system"""
    
    def setUp(self):
        self.validator = Veo3Validator()
    
    def test_validate_complete_prompt(self):
        """Test validation of complete prompt"""
        prompt = Veo3Prompt(
            subject="Detailed character with over 150 words describing physical attributes, clothing, mannerisms, emotional state, and more specific details",
            action="Specific actions with physics-aware keywords and realistic movement descriptions",
            scene="Comprehensive scene with over 100 words including environment, lighting, props, and detailed background elements",
            style="Professional camera work with (thats where the camera is) positioning and complete technical specifications",
            dialogue="Character says: 'Properly formatted dialogue using colon syntax'",
            sounds="Audio design with specific environment sounds, no unwanted background music, no audience sounds",
            technical_negative="Comprehensive negative prompt with subtitles, captions, watermark, text overlays, and many other quality control elements"
        )
        
        validation = self.validator.validate_full_prompt(prompt)
        
        self.assertTrue(validation['is_valid'])
        self.assertGreater(validation['quality_score'], 0.8)
        self.assertTrue(validation['compliance_checks']['camera_positioning'])
        self.assertTrue(validation['compliance_checks']['dialogue_format'])
    
    def test_validate_incomplete_prompt(self):
        """Test validation of incomplete prompt"""
        prompt = Veo3Prompt(
            subject="Brief description",
            action="Simple action"
        )
        
        validation = self.validator.validate_full_prompt(prompt)
        
        self.assertFalse(validation['is_valid'])
        self.assertLess(validation['quality_score'], 0.5)


class TestVeo3Agent(unittest.TestCase):
    """Test main agent functionality"""
    
    def setUp(self):
        self.agent = Veo3AutonomousAgent()
    
    def test_agent_initialization(self):
        """Test agent initializes correctly"""
        self.assertIsNotNone(self.agent.generator)
        self.assertIsNotNone(self.agent.validator)
        self.assertIsNotNone(self.agent.tracker)
    
    def test_basic_generation(self):
        """Test basic prompt generation"""
        result = self.agent.generate(
            user_request="A person talking in an office",
            domain="corporate"
        )
        
        self.assertIn('primary_prompt', result)
        self.assertIn('validation', result)
        self.assertIn('metadata', result)
        self.assertTrue(result['validation']['is_valid'])
    
    def test_domain_parsing(self):
        """Test domain string parsing"""
        domains = [
            ("corporate", ContentDomain.CORPORATE),
            ("educational", ContentDomain.EDUCATIONAL),
            ("social_media", ContentDomain.SOCIAL_MEDIA),
            ("creative", ContentDomain.CREATIVE),
        ]
        
        for domain_str, expected_enum in domains:
            parsed = self.agent._parse_domain(domain_str)
            self.assertEqual(parsed, expected_enum)
    
    def test_validation(self):
        """Test prompt validation"""
        prompt_text = """
        Subject: A professional presenter
        Action: Speaking to camera
        Scene: Modern office
        Style: Professional lighting
        Technical (Negative Prompt): no artifacts
        """
        
        validation = self.agent.validate_prompt(prompt_text)
        
        self.assertIn('is_valid', validation)
        self.assertIn('quality_score', validation)
    
    def test_performance_tracking(self):
        """Test performance tracking"""
        # Generate a few prompts
        for i in range(3):
            self.agent.generate(f"Test request {i}", domain="creative")
        
        stats = self.agent.get_performance_stats()
        
        self.assertEqual(stats['total_generations'], 3)
        self.assertGreater(stats['success_rate'], 0)
        self.assertIn('domain_distribution', stats)
    
    def test_custom_character_generation(self):
        """Test generation with custom character"""
        character = {
            'name': 'Test Character',
            'age': 30,
            'ethnicity': 'diverse',
            'gender': 'presenting',
            'hair_description': 'styled',
            'eye_color': 'blue',
            'facial_features': 'friendly',
            'build_description': 'athletic',
            'clothing': 'professional',
            'posture': 'confident',
            'mannerisms': 'expressive',
            'emotional_state': 'enthusiastic',
            'voice_characteristics': 'clear'
        }
        
        result = self.agent.generate(
            user_request="Presenter demonstrating product",
            domain="marketing",
            character=character
        )
        
        self.assertTrue(result['validation']['is_valid'])
        self.assertIn('Test Character', result['primary_prompt'])


class TestFrameworkCompliance(unittest.TestCase):
    """Test framework compliance and critical features"""
    
    def setUp(self):
        self.agent = Veo3AutonomousAgent()
    
    def test_camera_positioning_syntax(self):
        """Test camera positioning syntax is included"""
        result = self.agent.generate(
            user_request="Person presenting",
            domain="corporate"
        )
        
        self.assertIn("(thats where the camera is)", result['primary_prompt'])
    
    def test_dialogue_colon_format(self):
        """Test dialogue uses colon format"""
        result = self.agent.generate(
            user_request="Person speaking about technology",
            domain="educational"
        )
        
        # Should include dialogue component
        prompt = result['primary_prompt']
        if 'Dialogue:' in prompt:
            self.assertIn('says:', prompt.lower())
    
    def test_audio_hallucination_prevention(self):
        """Test audio includes hallucination prevention"""
        result = self.agent.generate(
            user_request="Tutorial video",
            domain="educational"
        )
        
        self.assertIn("no unwanted", result['primary_prompt'])
    
    def test_comprehensive_negatives(self):
        """Test comprehensive negative prompts"""
        result = self.agent.generate(
            user_request="Product demo",
            domain="marketing"
        )
        
        prompt = result['primary_prompt']
        self.assertIn("subtitles", prompt)
        self.assertIn("watermark", prompt)
        self.assertIn("Technical (Negative Prompt):", prompt)
    
    def test_quality_scoring(self):
        """Test quality scoring system"""
        result = self.agent.generate(
            user_request="Professional presentation",
            domain="corporate"
        )
        
        quality_score = result['validation']['quality_score']
        self.assertGreaterEqual(quality_score, 0.0)
        self.assertLessEqual(quality_score, 1.0)
        self.assertGreater(quality_score, 0.7)  # Should be reasonably high


def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestCharacterProfile))
    suite.addTests(loader.loadTestsFromTestCase(TestVeo3Prompt))
    suite.addTests(loader.loadTestsFromTestCase(TestVeo3KnowledgeBase))
    suite.addTests(loader.loadTestsFromTestCase(TestVeo3Validator))
    suite.addTests(loader.loadTestsFromTestCase(TestVeo3Agent))
    suite.addTests(loader.loadTestsFromTestCase(TestFrameworkCompliance))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    exit(0 if success else 1)
