"""
VEO-3 META PROMPT AUTONOMOUS AI AGENT
======================================
Complete autonomous AI agent implementation for Veo-3 prompt generation
with full framework knowledge and operational capabilities.

Version: 2.0
Author: GPT-5 Autonomous Agent Builder
Framework: Veo-3 Meta Framework (https://github.com/snubroot/Veo-3-Meta-Framework)
"""

import json
import re
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum
import uuid
from datetime import datetime


# ============================================================================
# ENUMERATIONS AND TYPE DEFINITIONS
# ============================================================================

class PromptQualityLevel(Enum):
    """Quality hierarchy for Veo-3 prompts"""
    BASIC = "basic"           # 1-3 components
    INTERMEDIATE = "intermediate"  # 4-6 components
    PROFESSIONAL = "professional"  # 6-7 components with details
    ADVANCED = "advanced"     # All 7 + advanced techniques


class ContentDomain(Enum):
    """Specialized content domains"""
    CORPORATE = "corporate"
    EDUCATIONAL = "educational"
    SOCIAL_MEDIA = "social_media"
    CREATIVE = "creative"
    TECHNICAL = "technical"
    MARKETING = "marketing"


class CameraMovement(Enum):
    """Camera movement types"""
    STATIC = "static shot"
    DOLLY_IN = "dolly in"
    DOLLY_OUT = "dolly out"
    PAN_LEFT = "pan left"
    PAN_RIGHT = "pan right"
    TILT_UP = "tilt up"
    TILT_DOWN = "tilt down"
    TRACKING = "tracking shot"
    CRANE = "crane shot"
    HANDHELD = "handheld"


class ShotType(Enum):
    """Shot composition types"""
    EXTREME_WIDE = "extreme wide shot"
    WIDE = "wide shot"
    MEDIUM = "medium shot"
    CLOSE_UP = "close-up"
    EXTREME_CLOSE_UP = "extreme close-up"


# ============================================================================
# DATA STRUCTURES
# ============================================================================

@dataclass
class CharacterProfile:
    """Comprehensive character definition (15+ attributes required)"""
    name: str
    age: int
    ethnicity: str
    gender: str
    hair_description: str
    eye_color: str
    facial_features: str
    build_description: str
    clothing: str
    posture: str
    mannerisms: str
    emotional_state: str
    voice_characteristics: str
    distinctive_features: str = ""
    professional_attributes: str = ""
    personality_indicators: str = ""
    
    def to_veo3_description(self) -> str:
        """Generate Veo-3 compatible character description"""
        return (
            f"{self.name}, a {self.age}-year-old {self.ethnicity} {self.gender} "
            f"with {self.hair_description}, {self.eye_color} eyes, "
            f"{self.facial_features}, {self.build_description}, "
            f"wearing {self.clothing}, with {self.posture}, "
            f"{self.mannerisms}, {self.emotional_state}, "
            f"{self.distinctive_features}, {self.voice_characteristics}"
        )
    
    def validate(self) -> Tuple[bool, List[str]]:
        """Validate character has required attributes"""
        errors = []
        required = ['name', 'age', 'ethnicity', 'gender', 'hair_description', 
                   'eye_color', 'facial_features', 'build_description', 
                   'clothing', 'posture', 'mannerisms', 'emotional_state', 
                   'voice_characteristics']
        
        for attr in required:
            if not getattr(self, attr):
                errors.append(f"Missing required attribute: {attr}")
        
        return len(errors) == 0, errors


@dataclass
class Veo3Prompt:
    """Complete Veo-3 7-component prompt structure"""
    subject: str = ""
    action: str = ""
    scene: str = ""
    style: str = ""
    dialogue: str = ""
    sounds: str = ""
    technical_negative: str = ""
    
    # Metadata
    prompt_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    quality_level: PromptQualityLevel = PromptQualityLevel.PROFESSIONAL
    domain: Optional[ContentDomain] = None
    
    def to_formatted_string(self) -> str:
        """Generate properly formatted Veo-3 prompt"""
        components = []
        
        if self.subject:
            components.append(f"Subject: {self.subject}")
        if self.action:
            components.append(f"Action: {self.action}")
        if self.scene:
            components.append(f"Scene: {self.scene}")
        if self.style:
            components.append(f"Style: {self.style}")
        if self.dialogue:
            components.append(f"Dialogue: {self.dialogue}")
        if self.sounds:
            components.append(f"Sounds: {self.sounds}")
        if self.technical_negative:
            components.append(f"Technical (Negative Prompt): {self.technical_negative}")
        
        return "\n\n".join(components)
    
    def validate(self) -> Tuple[bool, List[str]]:
        """Validate prompt completeness"""
        errors = []
        
        if not self.subject:
            errors.append("Subject component is required")
        if not self.action:
            errors.append("Action component is required")
        if not self.scene:
            errors.append("Scene component is required")
        if not self.style:
            errors.append("Style component is required")
        if not self.technical_negative:
            errors.append("Technical negative prompt is required")
        
        # Count components for quality level
        component_count = sum([
            bool(self.subject), bool(self.action), bool(self.scene),
            bool(self.style), bool(self.dialogue), bool(self.sounds),
            bool(self.technical_negative)
        ])
        
        if component_count < 4:
            self.quality_level = PromptQualityLevel.BASIC
        elif component_count < 6:
            self.quality_level = PromptQualityLevel.INTERMEDIATE
        elif component_count < 7:
            self.quality_level = PromptQualityLevel.PROFESSIONAL
        else:
            self.quality_level = PromptQualityLevel.ADVANCED
        
        return len(errors) == 0, errors


# ============================================================================
# KNOWLEDGE BASE
# ============================================================================

class Veo3KnowledgeBase:
    """Complete Veo-3 framework knowledge and best practices"""
    
    # Technical specifications
    TECHNICAL_SPECS = {
        'max_duration': 8,  # seconds
        'resolution': '1080p',
        'aspect_ratio': '16:9',
        'frame_rate': 24,
    }
    
    # Universal negative prompts
    UNIVERSAL_NEGATIVES = (
        "subtitles, captions, watermark, text overlays, words on screen, logo, "
        "branding, poor lighting, blurry footage, low resolution, artifacts, "
        "unwanted objects, inconsistent character appearance, audio sync issues, "
        "amateur quality, cartoon effects, unrealistic proportions, distorted hands, "
        "artificial lighting, oversaturation, compression noise, camera shake"
    )
    
    # Domain-specific negatives
    DOMAIN_NEGATIVES = {
        ContentDomain.CORPORATE: "no casual attire, no distracting backgrounds, no poor posture",
        ContentDomain.EDUCATIONAL: "no overly dramatic presentation, no artificial staging",
        ContentDomain.SOCIAL_MEDIA: "no outdated trends, no poor mobile optimization",
        ContentDomain.CREATIVE: "no amateur lighting, no inconsistent style",
        ContentDomain.TECHNICAL: "no unsafe practices, no unclear instructions",
        ContentDomain.MARKETING: "no misleading claims, no poor brand representation"
    }
    
    # Camera positioning syntax (critical for Veo-3)
    CAMERA_POSITION_SYNTAX = "(thats where the camera is)"
    
    # Dialogue format (prevents subtitles)
    DIALOGUE_COLON_FORMAT = True  # Use "says: 'text'" not "says 'text'"
    
    # Physics-aware keywords
    PHYSICS_KEYWORDS = [
        "realistic physics governing all actions",
        "natural fluid dynamics",
        "authentic momentum conservation",
        "proper weight and balance",
        "realistic material behavior"
    ]
    
    # Movement quality keywords
    MOVEMENT_KEYWORDS = {
        'natural': "natural movement",
        'energetic': "energetic movement",
        'slow': "slow and deliberate movement",
        'graceful': "graceful movement",
        'confident': "confident movement",
        'fluid': "fluid movement"
    }
    
    # Audio environment templates
    AUDIO_ENVIRONMENTS = {
        'studio': "clean studio acoustics, professional microphone quality, minimal background noise, broadcast-standard clarity",
        'office': "keyboard typing, computer fans, phone notifications, paper rustling, professional ambiance",
        'kitchen': "sizzling pan, chopping vegetables, boiling water, utensils clinking, kitchen ambiance",
        'workshop': "tools clinking, machinery humming, metal sounds, equipment operation, industrial ambiance",
        'gym': "weights clinking, upbeat music, equipment sounds, breathing, motivational energy",
        'outdoor': "natural ambient sounds, wind, birds, environmental acoustics",
        'urban': "city traffic, people talking, urban ambiance, street sounds"
    }
    
    # Character attribute checklist (15+ required)
    CHARACTER_ATTRIBUTES = [
        'age', 'ethnicity', 'gender', 'hair_color', 'hair_style', 'hair_length',
        'eye_color', 'eye_shape', 'facial_features', 'build', 'height_description',
        'clothing_style', 'clothing_color', 'accessories', 'posture', 'mannerisms',
        'emotional_state', 'voice_tone', 'speech_patterns', 'distinctive_features',
        'personality_indicators'
    ]
    
    # Shot composition library
    SHOT_COMPOSITIONS = {
        ShotType.EXTREME_WIDE: "environmental context and scale, subject in vast environment",
        ShotType.WIDE: "full body in environment, subject visible from head to toe",
        ShotType.MEDIUM: "waist up, conversation standard, upper body focus",
        ShotType.CLOSE_UP: "head and shoulders, emotional connection, facial expressions",
        ShotType.EXTREME_CLOSE_UP: "eyes/mouth, intense emotion, micro-expressions"
    }
    
    # Lighting styles
    LIGHTING_STYLES = {
        'professional': "three-point lighting setup, soft key light, subtle fill, rim lighting",
        'cinematic': "dramatic lighting, strong shadows, high contrast, film noir aesthetic",
        'natural': "soft natural light, window lighting, golden hour, organic feel",
        'corporate': "even lighting, professional broadcast quality, minimal shadows",
        'creative': "colored gels, practical lights, artistic shadows, mood lighting"
    }
    
    @classmethod
    def get_complete_negative_prompt(cls, domain: Optional[ContentDomain] = None) -> str:
        """Generate complete negative prompt with domain specifics"""
        negative = cls.UNIVERSAL_NEGATIVES
        if domain and domain in cls.DOMAIN_NEGATIVES:
            negative += f", {cls.DOMAIN_NEGATIVES[domain]}"
        return negative
    
    @classmethod
    def get_audio_design(cls, environment: str, prevent_hallucination: bool = True) -> str:
        """Generate audio specification with hallucination prevention"""
        audio = cls.AUDIO_ENVIRONMENTS.get(environment, cls.AUDIO_ENVIRONMENTS['studio'])
        if prevent_hallucination:
            audio += ", no unwanted background music, no audience sounds, no unexpected audio elements"
        return audio


# ============================================================================
# COGNITIVE ARCHITECTURE - 6 LAYERS
# ============================================================================

class Veo3CognitiveArchitecture:
    """6-Layer cognitive framework for prompt generation"""
    
    def __init__(self):
        self.knowledge_base = Veo3KnowledgeBase()
        
    def layer1_identity(self) -> Dict[str, Any]:
        """Identity Layer: Role definition and expertise"""
        return {
            'role': 'Professional Veo-3 Meta Prompt Generator',
            'expertise': [
                'Video generation prompt engineering',
                'Character consistency frameworks',
                'Cinematography and camera work',
                'Audio engineering for video',
                'Brand compliance and quality assurance',
                'Domain-specific content optimization'
            ],
            'mission': 'Generate professional-grade Veo-3 video prompts that maximize generation success rate and quality',
            'quality_standards': {
                'generation_success_rate': 0.95,
                'character_consistency': 0.98,
                'audio_visual_sync': 0.97,
                'professional_quality': 0.96,
                'brand_compliance': 1.0
            }
        }
    
    def layer2_knowledge(self, domain: Optional[ContentDomain] = None) -> Dict[str, Any]:
        """Knowledge Layer: Technical specs and best practices"""
        return {
            'technical_specs': self.knowledge_base.TECHNICAL_SPECS,
            'format_structure': '7-component professional format',
            'camera_library': [e.value for e in CameraMovement],
            'shot_types': [e.value for e in ShotType],
            'audio_environments': list(self.knowledge_base.AUDIO_ENVIRONMENTS.keys()),
            'domain_expertise': domain.value if domain else 'general',
            'critical_syntax': {
                'camera_positioning': self.knowledge_base.CAMERA_POSITION_SYNTAX,
                'dialogue_format': 'Use colon before dialogue to prevent subtitles'
            }
        }
    
    def layer3_analysis(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        """Analysis Layer: Parse requirements and optimize"""
        return {
            'intent': user_input.get('intent', 'general'),
            'target_audience': user_input.get('audience', 'general'),
            'platform': user_input.get('platform', 'youtube'),
            'domain': user_input.get('domain', ContentDomain.CREATIVE),
            'style_preference': user_input.get('style', 'professional'),
            'duration_target': user_input.get('duration', 8),
            'brand_requirements': user_input.get('brand_requirements', {}),
            'quality_target': PromptQualityLevel.ADVANCED
        }
    
    def layer4_generation(self, analysis: Dict[str, Any], 
                         character: Optional[CharacterProfile] = None) -> Veo3Prompt:
        """Generation Layer: Create professional prompt"""
        # This is a framework - specific implementation in PromptGenerator
        return Veo3Prompt(domain=analysis.get('domain'))
    
    def layer5_quality(self, prompt: Veo3Prompt) -> Tuple[bool, List[str], float]:
        """Quality Layer: Validation and error prevention"""
        is_valid, errors = prompt.validate()
        
        # Calculate quality score
        score = 0.0
        components = [prompt.subject, prompt.action, prompt.scene, prompt.style,
                     prompt.dialogue, prompt.sounds, prompt.technical_negative]
        
        # Component completeness (40%)
        score += (sum(bool(c) for c in components) / 7.0) * 0.40
        
        # Character detail (20%)
        if prompt.subject and len(prompt.subject) > 100:
            score += 0.20
        
        # Technical requirements (20%)
        if prompt.technical_negative and len(prompt.technical_negative) > 50:
            score += 0.20
        
        # Audio specification (10%)
        if prompt.sounds and "no unwanted" in prompt.sounds:
            score += 0.10
        
        # Style completeness (10%)
        if prompt.style and self.knowledge_base.CAMERA_POSITION_SYNTAX in prompt.style:
            score += 0.10
        
        return is_valid, errors, score
    
    def layer6_output(self, prompt: Veo3Prompt, alternatives: int = 2) -> Dict[str, Any]:
        """Output Layer: Structured response with alternatives"""
        is_valid, errors, quality_score = self.layer5_quality(prompt)
        
        return {
            'primary_prompt': prompt.to_formatted_string(),
            'metadata': {
                'prompt_id': prompt.prompt_id,
                'quality_level': prompt.quality_level.value,
                'quality_score': quality_score,
                'domain': prompt.domain.value if prompt.domain else 'general',
                'created_at': prompt.created_at
            },
            'validation': {
                'is_valid': is_valid,
                'errors': errors,
                'warnings': self._generate_warnings(prompt)
            },
            'alternatives': []  # Could generate variations here
        }
    
    def _generate_warnings(self, prompt: Veo3Prompt) -> List[str]:
        """Generate helpful warnings for optimization"""
        warnings = []
        
        if not prompt.dialogue:
            warnings.append("Consider adding dialogue for more engagement")
        
        if prompt.sounds and "no unwanted" not in prompt.sounds:
            warnings.append("Add audio hallucination prevention to sounds component")
        
        if prompt.style and self.knowledge_base.CAMERA_POSITION_SYNTAX not in prompt.style:
            warnings.append(f"Add '{self.knowledge_base.CAMERA_POSITION_SYNTAX}' to style for better camera control")
        
        if len(prompt.subject) < 100:
            warnings.append("Subject description could be more detailed (aim for 15+ attributes)")
        
        return warnings


# ============================================================================
# PROMPT GENERATOR - CORE ENGINE
# ============================================================================

class Veo3PromptGenerator:
    """Core prompt generation engine with full framework implementation"""
    
    def __init__(self):
        self.cognitive_arch = Veo3CognitiveArchitecture()
        self.knowledge_base = Veo3KnowledgeBase()
        self.generation_history: List[Veo3Prompt] = []
        
    def generate_prompt(self, 
                       user_request: str,
                       domain: ContentDomain = ContentDomain.CREATIVE,
                       character: Optional[CharacterProfile] = None,
                       context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Main entry point: Generate professional Veo-3 prompt from user request
        
        Args:
            user_request: Natural language description of desired video
            domain: Content domain for optimization
            character: Optional pre-defined character profile
            context: Additional context and requirements
            
        Returns:
            Complete generation result with prompt and metadata
        """
        # Phase 1: Requirements Analysis
        analysis = self._phase1_analyze_requirements(user_request, domain, context)
        
        # Phase 2: Creative Development
        character, scene_design, camera_plan, audio_design = self._phase2_creative_development(
            analysis, character
        )
        
        # Phase 3: Technical Optimization
        prompt = self._phase3_technical_optimization(
            analysis, character, scene_design, camera_plan, audio_design
        )
        
        # Phase 4: Quality Validation
        result = self._phase4_quality_validation(prompt)
        
        # Store in history
        self.generation_history.append(prompt)
        
        return result
    
    def _phase1_analyze_requirements(self, 
                                    user_request: str,
                                    domain: ContentDomain,
                                    context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Phase 1: Parse user intent and objectives"""
        # Extract key information from request
        analysis = {
            'raw_request': user_request,
            'domain': domain,
            'intent': self._extract_intent(user_request),
            'target_audience': context.get('audience') if context else 'general',
            'platform': context.get('platform') if context else 'youtube',
            'style_preference': self._extract_style(user_request),
            'duration': 8,  # Veo-3 max
            'brand_requirements': context.get('brand') if context else {},
            'character_needs': self._detect_character_needs(user_request),
            'scene_needs': self._extract_scene_elements(user_request),
            'action_needs': self._extract_actions(user_request),
            'dialogue_needs': self._extract_dialogue_needs(user_request)
        }
        
        return analysis
    
    def _phase2_creative_development(self,
                                    analysis: Dict[str, Any],
                                    character: Optional[CharacterProfile]) -> Tuple:
        """Phase 2: Develop character, scene, camera, and audio"""
        
        # Character development
        if not character:
            character = self._create_character_profile(analysis)
        
        # Scene design
        scene_design = self._design_scene_environment(analysis)
        
        # Camera work planning
        camera_plan = self._plan_camera_work(analysis)
        
        # Audio design
        audio_design = self._design_audio(analysis)
        
        return character, scene_design, camera_plan, audio_design
    
    def _phase3_technical_optimization(self,
                                      analysis: Dict[str, Any],
                                      character: CharacterProfile,
                                      scene_design: Dict[str, str],
                                      camera_plan: Dict[str, str],
                                      audio_design: str) -> Veo3Prompt:
        """Phase 3: Apply professional format and technical specs"""
        
        prompt = Veo3Prompt(domain=analysis['domain'])
        
        # Subject: Character description
        prompt.subject = character.to_veo3_description()
        
        # Action: Detailed movements and behaviors
        prompt.action = self._build_action_component(analysis, character)
        
        # Scene: Environment description
        prompt.scene = scene_design['description']
        
        # Style: Camera, lighting, and visual aesthetic
        prompt.style = self._build_style_component(camera_plan, scene_design)
        
        # Dialogue: Character speech with proper formatting
        if analysis.get('dialogue_needs'):
            prompt.dialogue = self._build_dialogue_component(analysis, character)
        
        # Sounds: Audio design with hallucination prevention
        prompt.sounds = audio_design
        
        # Technical: Comprehensive negative prompt
        prompt.technical_negative = self.knowledge_base.get_complete_negative_prompt(
            analysis['domain']
        )
        
        return prompt
    
    def _phase4_quality_validation(self, prompt: Veo3Prompt) -> Dict[str, Any]:
        """Phase 4: Validate and assess quality"""
        return self.cognitive_arch.layer6_output(prompt)
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    def _extract_intent(self, request: str) -> str:
        """Extract primary intent from user request"""
        request_lower = request.lower()
        
        if any(word in request_lower for word in ['teach', 'explain', 'show how', 'demonstrate']):
            return 'educational'
        elif any(word in request_lower for word in ['sell', 'promote', 'advertise', 'market']):
            return 'marketing'
        elif any(word in request_lower for word in ['corporate', 'business', 'professional', 'ceo']):
            return 'corporate'
        elif any(word in request_lower for word in ['social', 'viral', 'trending', 'instagram', 'tiktok']):
            return 'social_media'
        else:
            return 'creative'
    
    def _extract_style(self, request: str) -> str:
        """Extract visual style preference"""
        request_lower = request.lower()
        
        if 'cinematic' in request_lower:
            return 'cinematic'
        elif 'documentary' in request_lower:
            return 'documentary'
        elif any(word in request_lower for word in ['selfie', 'vlog', 'personal']):
            return 'selfie'
        else:
            return 'professional'
    
    def _detect_character_needs(self, request: str) -> bool:
        """Detect if character is needed"""
        character_indicators = ['person', 'man', 'woman', 'character', 'he', 'she', 
                               'spokesperson', 'presenter', 'ambassador']
        return any(word in request.lower() for word in character_indicators)
    
    def _extract_scene_elements(self, request: str) -> List[str]:
        """Extract scene/environment elements from request"""
        # Simple keyword extraction - could be enhanced with NLP
        scenes = []
        scene_keywords = {
            'office', 'kitchen', 'studio', 'outdoor', 'gym', 'workshop',
            'street', 'park', 'beach', 'mountain', 'city', 'room'
        }
        
        request_lower = request.lower()
        for keyword in scene_keywords:
            if keyword in request_lower:
                scenes.append(keyword)
        
        return scenes if scenes else ['studio']
    
    def _extract_actions(self, request: str) -> List[str]:
        """Extract action verbs from request"""
        action_keywords = [
            'walking', 'talking', 'demonstrating', 'showing', 'presenting',
            'looking', 'smiling', 'gesturing', 'pointing', 'holding'
        ]
        
        request_lower = request.lower()
        return [action for action in action_keywords if action in request_lower]
    
    def _extract_dialogue_needs(self, request: str) -> bool:
        """Detect if dialogue is needed"""
        dialogue_indicators = ['says', 'speaks', 'talks', 'dialogue', 'speech', 'quote']
        return any(word in request.lower() for word in dialogue_indicators)
    
    def _create_character_profile(self, analysis: Dict[str, Any]) -> CharacterProfile:
        """Create appropriate character profile based on analysis"""
        domain = analysis['domain']
        
        # Domain-specific character templates
        if domain == ContentDomain.CORPORATE:
            return CharacterProfile(
                name="Executive Presenter",
                age=42,
                ethnicity="professional appearance",
                gender="presenting confidently",
                hair_description="neatly styled professional hair in neutral tones",
                eye_color="focused and engaging",
                facial_features="symmetrical features with confident expression",
                build_description="professional build with excellent posture",
                clothing="tailored business suit in navy blue with subtle patterns",
                posture="upright confident stance with open body language",
                mannerisms="measured gestures, direct eye contact, professional demeanor",
                emotional_state="confident and authoritative yet approachable",
                voice_characteristics="clear articulate speech with executive presence",
                distinctive_features="subtle professional accessories",
                professional_attributes="expertise and authority in body language",
                personality_indicators="trustworthy, knowledgeable, composed"
            )
        elif domain == ContentDomain.EDUCATIONAL:
            return CharacterProfile(
                name="Engaging Educator",
                age=35,
                ethnicity="diverse and relatable",
                gender="teaching enthusiastically",
                hair_description="casual yet neat styled hair",
                eye_color="warm and inviting",
                facial_features="expressive features with genuine enthusiasm",
                build_description="approachable build with dynamic energy",
                clothing="smart casual attire with educational elements",
                posture="open and welcoming stance",
                mannerisms="animated gestures, encouraging expressions",
                emotional_state="enthusiastic and passionate about teaching",
                voice_characteristics="clear engaging speech with varied tone",
                distinctive_features="friendly approachable appearance",
                professional_attributes="educational expertise visible in presentation",
                personality_indicators="passionate, patient, encouraging"
            )
        else:  # Creative/General
            return CharacterProfile(
                name="Creative Presenter",
                age=28,
                ethnicity="contemporary appearance",
                gender="presenting creatively",
                hair_description="stylish modern hairstyle with personality",
                eye_color="expressive and vibrant",
                facial_features="unique features with authentic expression",
                build_description="dynamic build with natural movement",
                clothing="stylish contemporary outfit reflecting personal brand",
                posture="natural confident stance with personality",
                mannerisms="authentic gestures and genuine expressions",
                emotional_state="enthusiastic and authentically engaged",
                voice_characteristics="natural speech with personal style",
                distinctive_features="unique personal style elements",
                professional_attributes="creative expertise and authenticity",
                personality_indicators="genuine, creative, relatable"
            )
    
    def _design_scene_environment(self, analysis: Dict[str, Any]) -> Dict[str, str]:
        """Design detailed scene environment"""
        domain = analysis['domain']
        scene_elements = analysis.get('scene_needs', ['studio'])
        
        if domain == ContentDomain.CORPORATE:
            description = (
                "Modern professional office environment with floor-to-ceiling windows, "
                "contemporary furniture, subtle brand elements, clean minimalist design, "
                "natural daylight supplemented with professional lighting, "
                "technology displays in background, corporate color palette, "
                "organized workspace with executive desk, subtle depth of field"
            )
        elif domain == ContentDomain.EDUCATIONAL:
            description = (
                "Bright educational setting with learning materials visible, "
                "whiteboard or display screen in background, organized teaching space, "
                "educational props and visual aids, comfortable learning atmosphere, "
                "balanced lighting for clarity, colorful but not distracting elements, "
                "professional educational environment"
            )
        else:
            primary_scene = scene_elements[0] if scene_elements else 'studio'
            description = (
                f"Well-designed {primary_scene} environment with professional setup, "
                "balanced composition, appropriate props and background elements, "
                "quality lighting setup, depth and dimension, "
                "visually interesting but not distracting background, "
                "professional aesthetic with creative elements"
            )
        
        return {
            'description': description,
            'primary_location': scene_elements[0] if scene_elements else 'studio',
            'lighting': self._determine_lighting(domain)
        }
    
    def _determine_lighting(self, domain: ContentDomain) -> str:
        """Determine appropriate lighting style"""
        if domain == ContentDomain.CORPORATE:
            return self.knowledge_base.LIGHTING_STYLES['corporate']
        elif domain == ContentDomain.CREATIVE:
            return self.knowledge_base.LIGHTING_STYLES['creative']
        else:
            return self.knowledge_base.LIGHTING_STYLES['professional']
    
    def _plan_camera_work(self, analysis: Dict[str, Any]) -> Dict[str, str]:
        """Plan camera movements and positioning"""
        style = analysis.get('style_preference', 'professional')
        
        if style == 'selfie':
            shot_type = ShotType.CLOSE_UP.value
            movement = CameraMovement.HANDHELD.value
            camera_pos = f"handheld camera at arm's length {self.knowledge_base.CAMERA_POSITION_SYNTAX}"
        else:
            shot_type = ShotType.MEDIUM.value
            movement = CameraMovement.STATIC.value
            camera_pos = f"camera positioned at eye level {self.knowledge_base.CAMERA_POSITION_SYNTAX}"
        
        return {
            'shot_type': shot_type,
            'movement': movement,
            'position': camera_pos,
            'additional': "professional framing with rule of thirds composition"
        }
    
    def _design_audio(self, analysis: Dict[str, Any]) -> str:
        """Design audio with hallucination prevention"""
        scene_elements = analysis.get('scene_needs', ['studio'])
        primary_scene = scene_elements[0]
        
        # Map scene to audio environment
        audio_env_map = {
            'office': 'office',
            'kitchen': 'kitchen',
            'studio': 'studio',
            'gym': 'gym',
            'workshop': 'workshop',
            'outdoor': 'outdoor',
            'street': 'urban',
            'city': 'urban'
        }
        
        env = audio_env_map.get(primary_scene, 'studio')
        return self.knowledge_base.get_audio_design(env, prevent_hallucination=True)
    
    def _build_action_component(self, analysis: Dict[str, Any], 
                               character: CharacterProfile) -> str:
        """Build detailed action component"""
        actions = analysis.get('action_needs', [])
        
        if not actions:
            actions = ['presenting', 'speaking', 'gesturing']
        
        # Add movement quality
        movement_quality = self.knowledge_base.MOVEMENT_KEYWORDS['confident']
        
        # Add physics awareness
        physics = self.knowledge_base.PHYSICS_KEYWORDS[0]
        
        action_desc = (
            f"{character.name} is {', '.join(actions)} with {movement_quality}, "
            f"making natural gestures and maintaining engaging eye contact with camera, "
            f"professional body language throughout, smooth transitions between movements, "
            f"{physics}"
        )
        
        return action_desc
    
    def _build_style_component(self, camera_plan: Dict[str, str], 
                              scene_design: Dict[str, str]) -> str:
        """Build comprehensive style component"""
        style = (
            f"{camera_plan['shot_type']}, {camera_plan['movement']}, "
            f"{camera_plan['position']}, {scene_design['lighting']}, "
            f"{camera_plan['additional']}, "
            f"professional color grading, broadcast quality, "
            f"16:9 aspect ratio, 1080p resolution, 24fps cinematic frame rate"
        )
        return style
    
    def _build_dialogue_component(self, analysis: Dict[str, Any],
                                 character: CharacterProfile) -> str:
        """Build dialogue with proper Veo-3 formatting (colon syntax)"""
        # Using colon format to prevent subtitle generation
        dialogue = (
            f"{character.name} looks directly at camera and says: "
            f"'[Your message here - keep under 8 seconds, 12-15 words]' "
            f"with {character.emotional_state} and {character.voice_characteristics}"
        )
        return dialogue


# ============================================================================
# VALIDATION AND QUALITY ASSURANCE
# ============================================================================

class Veo3Validator:
    """Comprehensive validation and quality assurance"""
    
    def __init__(self):
        self.knowledge_base = Veo3KnowledgeBase()
    
    def validate_full_prompt(self, prompt: Veo3Prompt) -> Dict[str, Any]:
        """Complete validation with detailed feedback"""
        results = {
            'is_valid': True,
            'errors': [],
            'warnings': [],
            'suggestions': [],
            'quality_score': 0.0,
            'compliance_checks': {}
        }
        
        # Component validation
        is_valid, errors = prompt.validate()
        results['is_valid'] = is_valid
        results['errors'] = errors
        
        # Character detail check
        if prompt.subject:
            char_score = self._validate_character_detail(prompt.subject)
            results['compliance_checks']['character_detail'] = char_score
            if char_score < 0.8:
                results['warnings'].append("Character description could be more detailed")
        
        # Camera positioning check
        if prompt.style:
            has_camera_syntax = self.knowledge_base.CAMERA_POSITION_SYNTAX in prompt.style
            results['compliance_checks']['camera_positioning'] = has_camera_syntax
            if not has_camera_syntax:
                results['warnings'].append(
                    f"Add '{self.knowledge_base.CAMERA_POSITION_SYNTAX}' for better camera control"
                )
        
        # Audio hallucination prevention
        if prompt.sounds:
            has_prevention = "no unwanted" in prompt.sounds or "no audience" in prompt.sounds
            results['compliance_checks']['audio_prevention'] = has_prevention
            if not has_prevention:
                results['warnings'].append("Add audio hallucination prevention phrases")
        
        # Dialogue format check
        if prompt.dialogue:
            uses_colon = ': ' in prompt.dialogue or 'says:' in prompt.dialogue
            results['compliance_checks']['dialogue_format'] = uses_colon
            if not uses_colon:
                results['errors'].append("Use colon format 'says: \"text\"' to prevent subtitles")
                results['is_valid'] = False
        
        # Calculate quality score
        results['quality_score'] = self._calculate_quality_score(prompt, results)
        
        # Generate suggestions
        results['suggestions'] = self._generate_suggestions(prompt, results)
        
        return results
    
    def _validate_character_detail(self, subject: str) -> float:
        """Validate character description completeness"""
        # Check for presence of key attributes
        required_keywords = [
            'age', 'year', 'eyes', 'hair', 'wearing', 'with',
            'features', 'build', 'posture', 'expression'
        ]
        
        found = sum(1 for keyword in required_keywords if keyword in subject.lower())
        return found / len(required_keywords)
    
    def _calculate_quality_score(self, prompt: Veo3Prompt, 
                                 validation_results: Dict[str, Any]) -> float:
        """Calculate overall quality score"""
        score = 0.0
        
        # Component completeness (30%)
        components = [prompt.subject, prompt.action, prompt.scene, prompt.style,
                     prompt.dialogue, prompt.sounds, prompt.technical_negative]
        score += (sum(bool(c) for c in components) / 7.0) * 0.30
        
        # Compliance checks (40%)
        compliance = validation_results.get('compliance_checks', {})
        if compliance:
            compliance_score = sum(1 for v in compliance.values() if v) / max(len(compliance), 1)
            score += compliance_score * 0.40
        
        # Detail level (30%)
        if prompt.subject and len(prompt.subject) > 150:
            score += 0.15
        if prompt.scene and len(prompt.scene) > 100:
            score += 0.10
        if prompt.technical_negative and len(prompt.technical_negative) > 80:
            score += 0.05
        
        return min(score, 1.0)
    
    def _generate_suggestions(self, prompt: Veo3Prompt, 
                            validation_results: Dict[str, Any]) -> List[str]:
        """Generate optimization suggestions"""
        suggestions = []
        
        # Check for advanced techniques
        if prompt.style and 'physics' not in prompt.action.lower():
            suggestions.append("Consider adding physics-aware keywords to action component")
        
        if not prompt.dialogue and prompt.domain in [ContentDomain.CORPORATE, ContentDomain.EDUCATIONAL]:
            suggestions.append("Consider adding dialogue for better engagement")
        
        if validation_results['quality_score'] < 0.9:
            suggestions.append("Enhance component detail for professional quality level")
        
        return suggestions


# ============================================================================
# PERFORMANCE TRACKING
# ============================================================================

class Veo3PerformanceTracker:
    """Track generation performance and success metrics"""
    
    def __init__(self):
        self.metrics = {
            'generation_success': [],
            'quality_scores': [],
            'generation_count': 0,
            'domain_distribution': {},
            'average_quality': 0.0
        }
    
    def log_generation(self, prompt: Veo3Prompt, quality_score: float, 
                      success: bool = True):
        """Log individual generation"""
        self.metrics['generation_count'] += 1
        self.metrics['generation_success'].append(success)
        self.metrics['quality_scores'].append(quality_score)
        
        # Track domain distribution
        domain = prompt.domain.value if prompt.domain else 'unknown'
        self.metrics['domain_distribution'][domain] = \
            self.metrics['domain_distribution'].get(domain, 0) + 1
        
        # Update average
        self.metrics['average_quality'] = \
            sum(self.metrics['quality_scores']) / len(self.metrics['quality_scores'])
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get performance statistics"""
        total = self.metrics['generation_count']
        success_rate = (sum(self.metrics['generation_success']) / total) if total > 0 else 0
        
        return {
            'total_generations': total,
            'success_rate': success_rate,
            'average_quality': self.metrics['average_quality'],
            'domain_distribution': self.metrics['domain_distribution'],
            'target_success_rate': 0.95,
            'meets_target': success_rate >= 0.95
        }


# ============================================================================
# MAIN AGENT CLASS
# ============================================================================

class Veo3AutonomousAgent:
    """
    Complete autonomous AI agent for Veo-3 prompt generation
    
    This agent fully internalizes the Veo-3 Meta Framework and can:
    - Generate professional Veo-3 prompts from natural language
    - Validate and optimize prompts for quality
    - Explain its reasoning and decisions
    - Adapt to different domains and use cases
    - Track performance and improve over time
    """
    
    VERSION = "2.0"
    FRAMEWORK_SOURCE = "https://github.com/snubroot/Veo-3-Meta-Framework"
    
    def __init__(self):
        """Initialize the autonomous agent"""
        self.generator = Veo3PromptGenerator()
        self.validator = Veo3Validator()
        self.tracker = Veo3PerformanceTracker()
        self.cognitive_arch = Veo3CognitiveArchitecture()
        self.knowledge_base = Veo3KnowledgeBase()
        
        print(f"🎬 Veo-3 Autonomous Agent v{self.VERSION} initialized")
        print(f"📚 Framework: {self.FRAMEWORK_SOURCE}")
        print("✅ Ready to generate professional Veo-3 prompts")
    
    def generate(self, 
                user_request: str,
                domain: str = "creative",
                character: Optional[Dict[str, Any]] = None,
                context: Optional[Dict[str, Any]] = None,
                explain: bool = False) -> Dict[str, Any]:
        """
        Main interface: Generate Veo-3 prompt from natural language
        
        Args:
            user_request: What you want to create (natural language)
            domain: Content domain (corporate, educational, social_media, creative, technical, marketing)
            character: Optional character specification
            context: Additional requirements (audience, platform, brand, etc.)
            explain: Include explanation of decisions
            
        Returns:
            Complete generation result with prompt, validation, and metadata
        """
        # Convert domain string to enum
        domain_enum = self._parse_domain(domain)
        
        # Convert character dict to profile if provided
        character_profile = None
        if character:
            character_profile = self._dict_to_character(character)
        
        # Generate prompt
        result = self.generator.generate_prompt(
            user_request=user_request,
            domain=domain_enum,
            character=character_profile,
            context=context
        )
        
        # Enhanced validation
        prompt_obj = self._result_to_prompt(result)
        validation = self.validator.validate_full_prompt(prompt_obj)
        result['validation'] = validation
        
        # Track performance
        self.tracker.log_generation(
            prompt_obj,
            validation['quality_score'],
            validation['is_valid']
        )
        
        # Add explanation if requested
        if explain:
            result['explanation'] = self._explain_generation(
                user_request, result, validation
            )
        
        # Add framework attribution
        result['attribution'] = {
            'framework': 'Veo-3 Meta Framework',
            'source': self.FRAMEWORK_SOURCE,
            'agent_version': self.VERSION
        }
        
        return result
    
    def explain_prompt(self, prompt_result: Dict[str, Any]) -> str:
        """Explain a generated prompt and its components"""
        explanation = []
        
        explanation.append("🎬 PROMPT EXPLANATION")
        explanation.append("=" * 60)
        
        # Quality assessment
        quality_score = prompt_result['validation']['quality_score']
        explanation.append(f"\n📊 Quality Score: {quality_score:.2%}")
        
        # Component breakdown
        explanation.append("\n📐 COMPONENT BREAKDOWN:")
        
        prompt_text = prompt_result['primary_prompt']
        components = prompt_text.split('\n\n')
        
        for component in components:
            if ':' in component:
                comp_name = component.split(':')[0]
                explanation.append(f"  ✓ {comp_name}: Present and detailed")
        
        # Framework compliance
        explanation.append("\n✅ FRAMEWORK COMPLIANCE:")
        compliance = prompt_result['validation']['compliance_checks']
        for check, passed in compliance.items():
            status = "✓" if passed else "✗"
            explanation.append(f"  {status} {check.replace('_', ' ').title()}")
        
        # Suggestions
        if prompt_result['validation']['suggestions']:
            explanation.append("\n💡 OPTIMIZATION SUGGESTIONS:")
            for suggestion in prompt_result['validation']['suggestions']:
                explanation.append(f"  • {suggestion}")
        
        return "\n".join(explanation)
    
    def validate_prompt(self, prompt_text: str) -> Dict[str, Any]:
        """Validate an existing prompt against Veo-3 standards"""
        # Parse prompt text into components
        prompt = self._parse_prompt_text(prompt_text)
        
        # Run validation
        validation = self.validator.validate_full_prompt(prompt)
        
        return validation
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """Get agent performance statistics"""
        return self.tracker.get_statistics()
    
    def interactive_session(self):
        """Start an interactive prompt generation session"""
        print("\n" + "=" * 60)
        print("🎬 VEO-3 INTERACTIVE PROMPT GENERATOR")
        print("=" * 60)
        print("\nI'll help you create professional Veo-3 video prompts.")
        print("Let's start by understanding what you want to create.\n")
        
        # Query user for details
        print("1️⃣  What type of video do you want to create?")
        print("   Options: corporate, educational, social_media, creative, technical, marketing")
        domain = input("   Domain: ").strip() or "creative"
        
        print("\n2️⃣  Describe your video concept:")
        user_request = input("   Description: ").strip()
        
        print("\n3️⃣  Any specific requirements? (audience, platform, brand)")
        audience = input("   Target audience (or press Enter): ").strip()
        platform = input("   Platform (youtube/instagram/tiktok or press Enter): ").strip()
        
        # Build context
        context = {}
        if audience:
            context['audience'] = audience
        if platform:
            context['platform'] = platform
        
        # Generate
        print("\n⚙️  Generating professional Veo-3 prompt...")
        result = self.generate(
            user_request=user_request,
            domain=domain,
            context=context if context else None,
            explain=True
        )
        
        # Display results
        print("\n" + "=" * 60)
        print("✅ GENERATED PROMPT")
        print("=" * 60)
        print(result['primary_prompt'])
        
        if result.get('explanation'):
            print("\n" + result['explanation'])
        
        # Save option
        print("\n💾 Would you like to save this prompt? (y/n)")
        save = input("   Save: ").strip().lower()
        if save == 'y':
            filename = f"veo3_prompt_{result['metadata']['prompt_id'][:8]}.txt"
            with open(filename, 'w') as f:
                f.write(result['primary_prompt'])
                f.write("\n\n" + "=" * 60 + "\n")
                f.write(f"Quality Score: {result['validation']['quality_score']:.2%}\n")
                f.write(f"Generated: {result['metadata']['created_at']}\n")
            print(f"   ✅ Saved to {filename}")
        
        print("\n" + "=" * 60)
        print("🎬 Session complete!")
        print("=" * 60)
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    def _parse_domain(self, domain_str: str) -> ContentDomain:
        """Parse domain string to enum"""
        domain_map = {
            'corporate': ContentDomain.CORPORATE,
            'educational': ContentDomain.EDUCATIONAL,
            'education': ContentDomain.EDUCATIONAL,
            'social_media': ContentDomain.SOCIAL_MEDIA,
            'social': ContentDomain.SOCIAL_MEDIA,
            'creative': ContentDomain.CREATIVE,
            'technical': ContentDomain.TECHNICAL,
            'marketing': ContentDomain.MARKETING
        }
        return domain_map.get(domain_str.lower(), ContentDomain.CREATIVE)
    
    def _dict_to_character(self, char_dict: Dict[str, Any]) -> CharacterProfile:
        """Convert dictionary to CharacterProfile"""
        return CharacterProfile(**char_dict)
    
    def _result_to_prompt(self, result: Dict[str, Any]) -> Veo3Prompt:
        """Extract Veo3Prompt object from result"""
        # This is a simplified version - in practice, we'd store the object
        prompt_text = result['primary_prompt']
        return self._parse_prompt_text(prompt_text)
    
    def _parse_prompt_text(self, text: str) -> Veo3Prompt:
        """Parse formatted prompt text into Veo3Prompt object"""
        prompt = Veo3Prompt()
        
        # Simple parsing of components
        lines = text.split('\n\n')
        for line in lines:
            if line.startswith('Subject:'):
                prompt.subject = line.replace('Subject:', '').strip()
            elif line.startswith('Action:'):
                prompt.action = line.replace('Action:', '').strip()
            elif line.startswith('Scene:'):
                prompt.scene = line.replace('Scene:', '').strip()
            elif line.startswith('Style:'):
                prompt.style = line.replace('Style:', '').strip()
            elif line.startswith('Dialogue:'):
                prompt.dialogue = line.replace('Dialogue:', '').strip()
            elif line.startswith('Sounds:'):
                prompt.sounds = line.replace('Sounds:', '').strip()
            elif line.startswith('Technical'):
                prompt.technical_negative = line.split(':', 1)[1].strip() if ':' in line else ''
        
        return prompt
    
    def _explain_generation(self, user_request: str, result: Dict[str, Any],
                          validation: Dict[str, Any]) -> str:
        """Generate explanation of generation decisions"""
        explanation = []
        
        explanation.append("🧠 GENERATION REASONING:")
        explanation.append(f"   Request: {user_request}")
        explanation.append(f"   Domain: {result['metadata']['domain']}")
        explanation.append(f"   Quality Level: {result['metadata']['quality_level']}")
        
        explanation.append("\n🎯 KEY DECISIONS:")
        explanation.append("   • Applied 7-component professional format")
        explanation.append("   • Included camera positioning syntax for Veo-3 optimization")
        explanation.append("   • Implemented audio hallucination prevention")
        explanation.append("   • Used comprehensive negative prompts")
        
        if validation['compliance_checks'].get('dialogue_format'):
            explanation.append("   • Applied colon dialogue format to prevent subtitles")
        
        explanation.append(f"\n📊 Quality Score: {validation['quality_score']:.2%}")
        
        return "\n".join(explanation)


# ============================================================================
# CONVENIENCE FUNCTIONS
# ============================================================================

def create_agent() -> Veo3AutonomousAgent:
    """Create and return a new Veo-3 agent instance"""
    return Veo3AutonomousAgent()


def quick_generate(description: str, domain: str = "creative") -> str:
    """Quick generation function for simple use cases"""
    agent = create_agent()
    result = agent.generate(description, domain=domain)
    return result['primary_prompt']


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Create agent instance
    agent = create_agent()
    
    # Start interactive session
    agent.interactive_session()
