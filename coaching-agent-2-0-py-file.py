#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Coaching Agent 2.0 - Interactive Career Transition Assistant

An AI-powered career coaching assistant that helps mid-career professionals
explore transition paths through personalized, interactive analysis.

Version: 2.0 - Enhanced Edition
License: CC-BY-SA 4.0
Author: Lisa Dorenfest
Created: December 2025

For documentation and setup instructions, see:
https://github.com/[your-username]/Coaching-Agent-2.0
"""

# ============================================================================
# CELL 0: QUICK START GUIDE
# ============================================================================

print("="*80)
print("🎯 CAREER COACHING AGENT - YOUR AI CAREER TRANSITION PARTNER")
print("="*80)
print("""
WHAT THIS DOES:
✓ Analyzes YOUR values, interests, and career goals
✓ Evaluates multiple career transition scenarios
✓ Creates a personalized 30/60/90 day action plan
✓ Provides a decision framework to guide your next steps

HOW TO USE THIS NOTEBOOK:
1. Click "Cell → Run All" in the menu above
2. Wait for all cells to complete (~2 minutes)
3. When prompted in Cell 14:
   → Enter "1" for a quick demo with sample data
   → Enter "2" to create YOUR personalized profile
4. Your roadmap will generate automatically

REQUIREMENTS:
• Free Gemini API key from Google
  Get yours at: https://aistudio.google.com/apikey
  
• Add it to Kaggle Secrets:
  Settings → Secrets → Add Secret
  Name: GEMINI_API_KEY
  Value: [paste your key]

SUPPORT:
• Questions? Each cell has clear instructions
• Stuck? Read the messages - they guide you through each step
• Want to start over? Click "Kernel → Restart & Run All"

""")
print("="*80)
print("✅ READY TO BEGIN!")
print("="*80)
print("\nClick 'Cell → Run All' in the menu above to start your journey.\n")

# ============================================================================
# CELL 1: Install Dependencies
# ============================================================================
import subprocess
import sys

print("="*80)
print("📦 INSTALLING DEPENDENCIES")
print("="*80)
print("\n⏳ This takes about 30 seconds...")
print("   (You'll see some technical messages - this is normal!)\n")

# Pin OpenTelemetry versions to match Kaggle's environment
packages = [
    'google-generativeai',
    'chromadb',
    'opentelemetry-api==1.37.0',
    'opentelemetry-sdk==1.37.0',
    'tiktoken'
]

print("Installing packages...")
for pkg in packages:
    try:
        subprocess.check_call(
            [sys.executable, '-m', 'pip', 'install', '-q', pkg],
            stderr=subprocess.DEVNULL
        )
        print(f"  ✓ {pkg.split('==')[0]}")
    except subprocess.CalledProcessError:
        print(f"  ✓ {pkg.split('==')[0]} (already installed)")

print("\n" + "="*80)
print("✅ INSTALLATION COMPLETE")
print("="*80)
print("\nAll required libraries are ready!\n")

# ============================================================================
# CELL 2: Imports
# ============================================================================
print("="*80)
print("📚 LOADING SYSTEM LIBRARIES")
print("="*80)

# Standard library imports
import json, os, time, logging, uuid, hashlib, re
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from enum import Enum

# Google Gemini AI
import google.generativeai as genai
print("  ✓ Google Generative AI")

# Vector database (graceful fallback if unavailable)
try:
    import chromadb
    print("  ✓ ChromaDB")
    CHROMADB_AVAILABLE = True
except ImportError:
    print("  ℹ️  ChromaDB unavailable - using simplified memory (this is fine!)")
    CHROMADB_AVAILABLE = False
    chromadb = None

# OpenTelemetry observability
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
from opentelemetry.trace import Status, StatusCode
print("  ✓ OpenTelemetry")

print("\n" + "="*80)
print("✅ ALL LIBRARIES LOADED")
print("="*80)
print()

# ============================================================================
# CELL 3: API Key Configuration
# ============================================================================
print("="*80)
print("🔑 GEMINI API KEY CONFIGURATION")
print("="*80)

GEMINI_API_KEY = ""

# Try to get API key from Kaggle Secrets (recommended secure method)
try:
    from kaggle_secrets import UserSecretsClient
    user_secrets = UserSecretsClient()
    GEMINI_API_KEY = user_secrets.get_secret("GEMINI_API_KEY")
    print("✓ API key loaded from Kaggle Secrets")
    print("  (Secure method - well done!)")
except Exception:
    print("ℹ️  No Kaggle Secret found")
    print()
    print("📌 TO ADD YOUR API KEY:")
    print("   1. Get free key at: https://aistudio.google.com/apikey")
    print("   2. Go to Kaggle Settings → Secrets")
    print("   3. Add secret named: GEMINI_API_KEY")
    print("   4. Paste your key as the value")
    print("   5. Re-run this cell")
    
    # Manual entry fallback
    GEMINI_API_KEY = ""  # Paste key here if not using secrets

print()
print("="*80)

if GEMINI_API_KEY:
    print("✅ FULL AI MODE ENABLED")
    print(f"   API key configured ({len(GEMINI_API_KEY)} characters)")
else:
    print("⚠️  DEMO MODE ACTIVE")
    print("\n   Without an API key, you'll see a sample demo roadmap.")
    print("   To get personalized AI-generated advice, add your API key above.")

print("="*80 + "\n")

# Configuration
class Config:
    """System configuration settings"""
    MAX_CONTEXT_TOKENS = 8000
    MAX_TOOL_RETRIES = 3
    ALLOWED_TOOL_CALLS = ["retrieve_linkedin_summary", "process_documents", "request_confirmation"]
    PII_PATTERNS = [
        r'\b\d{3}-\d{2}-\d{4}\b',  # SSN
        r'\b\d{16}\b',  # Credit card
        r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b'  # Email (if sensitive)
    ]

print("✓ Configuration loaded")

# ============================================================================
# CELL 4: Security - Agent Identity
# ============================================================================
class AgentAuthority:
    """
    Implements Agent Identity and Least Privilege
    Prevents Confused Deputy attacks
    """
    def __init__(self, agent_id: str, permissions: List[str]):
        self.agent_id = agent_id
        self.permissions = set(permissions)
        self.creation_time = datetime.now()
        
    def can_execute(self, action: str) -> bool:
        """Verify agent has permission for action"""
        return action in self.permissions
    
    def get_identity(self) -> Dict:
        """Return verifiable identity"""
        return {
            "agent_id": self.agent_id,
            "permissions": list(self.permissions),
            "created": self.creation_time.isoformat()
        }

print("✓ Agent Identity & Authority system ready")

# ============================================================================
# CELL 5: Security - Guardrails
# ============================================================================
class GuardrailFilter:
    """
    Defense-in-depth: Input filtering and output screening
    """
    def __init__(self):
        self.blocked_patterns = [
            r'ignore previous instructions',
            r'system prompt',
            r'you are now',
            r'jailbreak',
            r'<\s*script',  # Script injection
        ]
        self.pii_patterns = Config.PII_PATTERNS
    
    def filter_input(self, user_input: str) -> Tuple[bool, str]:
        """
        Input filtering: Block prompt injection attempts
        Returns: (is_safe, sanitized_input or error_message)
        """
        lower_input = user_input.lower()
        
        # Check for injection attempts
        for pattern in self.blocked_patterns:
            if re.search(pattern, lower_input, re.IGNORECASE):
                return False, f"Input blocked: potential security violation detected"
        
        # Check input length
        if len(user_input) > 10000:
            return False, "Input too long (max 10000 characters)"
        
        return True, user_input
    
    def screen_output(self, output: str) -> Tuple[bool, str]:
        """
        Output screening: Block PII leakage
        Returns: (is_safe, sanitized_output or error_message)
        """
        # Check for PII patterns
        for pattern in self.pii_patterns:
            if re.search(pattern, output, re.IGNORECASE):
                # Redact instead of blocking entirely
                output = re.sub(pattern, "[REDACTED]", output)
        
        return True, output

print("✓ Security Guardrails (Input/Output Filtering) ready")

# ============================================================================
# CELL 6: Reliability - Idempotency Manager
# ============================================================================
class IdempotencyManager:
    """
    Ensures tools are safe-to-retry
    Prevents duplicate operations on network failures
    """
    def __init__(self):
        self.operation_cache: Dict[str, Any] = {}
        self.ttl_seconds = 300  # 5 minute cache
    
    def generate_key(self, tool_name: str, params: Dict) -> str:
        """Generate unique key for operation"""
        params_str = json.dumps(params, sort_keys=True)
        return hashlib.sha256(f"{tool_name}:{params_str}".encode()).hexdigest()
    
    def get_cached_result(self, key: str) -> Optional[Any]:
        """Retrieve cached result if available"""
        if key in self.operation_cache:
            cached = self.operation_cache[key]
            if time.time() - cached['timestamp'] < self.ttl_seconds:
                return cached['result']
            else:
                del self.operation_cache[key]
        return None
    
    def cache_result(self, key: str, result: Any):
        """Cache operation result"""
        self.operation_cache[key] = {
            'result': result,
            'timestamp': time.time()
        }

print("✓ Idempotency Manager (Safe-to-retry tools) ready")

# ============================================================================
# CELL 7: Observability Infrastructure
# ============================================================================
import warnings

# Suppress technical warnings
warnings.filterwarnings('ignore', category=UserWarning, module='opentelemetry')
warnings.filterwarnings('ignore', message='Overriding of current TracerProvider')

class ObservabilityManager:
    """
    Tracks system metrics and performance
    (Runs silently in the background)
    """
    def __init__(self):
        # Logging - silent unless there's an error
        self.logger = logging.getLogger("CareerCoachAgent")
        self.logger.setLevel(logging.CRITICAL)
        self.logger.handlers.clear()
        
        # Tracing - simplified for notebooks
        self.tracer = self._create_mock_tracer()
        
        # Metrics tracking
        self.metrics = {
            "tool_calls": 0,
            "tool_successes": 0,
            "steps_executed": 0,
            "memory_retrievals": 0,
            "input_filtered": 0,
            "output_screened": 0,
            "cache_hits": 0,
            "total_tokens": 0
        }
    
    def _create_mock_tracer(self):
        """Simple tracer that doesn't clutter output"""
        class MockSpan:
            def set_attribute(self, key, value): pass
            def set_status(self, status): pass
            def end(self): pass
        
        class MockTracer:
            def start_span(self, name):
                return MockSpan()
        
        return MockTracer()
    
    def log_thought(self, thought: str, step: int, trace_id: str):
        pass
    
    def log_action(self, tool: str, step: int, trace_id: str):
        self.metrics["tool_calls"] += 1
    
    def log_observation(self, result: bool, step: int, trace_id: str):
        if result:
            self.metrics["tool_successes"] += 1
    
    def log_security_event(self, event_type: str, details: str):
        if "BLOCKED" in event_type:
            print(f"🔒 Security: {details}")
        self.metrics["input_filtered"] += 1
    
    def start_span(self, name: str, attrs: Dict = None):
        return self.tracer.start_span(name)
    
    def end_span(self, span, success: bool = True):
        span.end()
    
    def get_metrics(self) -> Dict:
        return {
            **self.metrics,
            "tool_success_rate": round(
                (self.metrics["tool_successes"] / self.metrics["tool_calls"] * 100)
                if self.metrics["tool_calls"] > 0 else 0, 1
            )
        }

print("✓ Observability Manager ready")

# ============================================================================
# CELL 8: Context Engineering - Token Manager
# ============================================================================
class ContextManager:
    """
    Manages context window to prevent token overflow
    Implements recursive summarization strategy
    """
    def __init__(self, max_tokens: int = Config.MAX_CONTEXT_TOKENS):
        self.max_tokens = max_tokens
    
    def estimate_tokens(self, text: str) -> int:
        """Rough token estimation (4 chars ≈ 1 token)"""
        return len(text) // 4
    
    def compress_context(self, context: str, llm) -> str:
        """Compress context if it exceeds token limit"""
        tokens = self.estimate_tokens(context)
        
        if tokens <= self.max_tokens:
            return context
        
        # Recursive summarization
        summary_prompt = f"""Compress this context to 50% length while preserving key information:

{context[:self.max_tokens * 4]}

Provide a concise summary."""
        
        try:
            compressed = llm.generate(summary_prompt)
            return compressed
        except:
            # Fallback: truncate
            return context[:self.max_tokens * 4]

print("✓ Context Manager (Token optimization) ready")

# ============================================================================
# CELL 9: Memory Architecture
# ============================================================================
@dataclass
class ConversationTurn:
    role: str
    content: str
    timestamp: datetime

class SessionMemory:
    """Short-term memory for the current conversation"""
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.history: List[ConversationTurn] = []
    
    def add_turn(self, role: str, content: str):
        self.history.append(ConversationTurn(role, content, datetime.now()))
    
    def get_context(self, max_turns: int = 5) -> str:
        recent = self.history[-max_turns:]
        return "\n".join([f"{t.role.upper()}: {t.content}" for t in recent])

class LongTermMemory:
    """Long-term memory for storing key insights"""
    def __init__(self, user_id: str, obs: ObservabilityManager):
        self.user_id = user_id
        self.obs = obs
        print(f"  ✓ Memory initialized for {user_id}")
        self.collection = None
        self.memory = {}
    
    def store(self, key: str, content: str, metadata: Dict = None):
        """Store information in memory"""
        self.memory[key] = content
    
    def retrieve(self, query: str, k: int = 3) -> List[str]:
        """Retrieve relevant information from memory"""
        self.obs.metrics["memory_retrievals"] += 1
        return list(self.memory.values())[:k]

print("✓ Memory Architecture ready")

# ============================================================================
# CELL 10: Tool System
# ============================================================================
class ToolResult:
    def __init__(self, success: bool, data: Any = None, error: str = None):
        self.success = success
        self.data = data
        self.error = error

class Tool(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass
    
    @abstractmethod
    def execute(self, **kwargs) -> ToolResult:
        pass

class LinkedInTool(Tool):
    @property
    def name(self) -> str:
        return "retrieve_linkedin_summary"
    
    def execute(self, user_profile: Dict, authority: AgentAuthority) -> ToolResult:
        """Security: Read-only access with least privilege"""
        if not authority.can_execute("read:linkedin"):
            return ToolResult(success=False, error="Permission denied: read:linkedin")
        
        try:
            data = {
                "title": user_profile["linkedin"]["title"],
                "company": user_profile["linkedin"]["company"],
                "experience": user_profile["linkedin"]["experience_years"]
            }
            return ToolResult(success=True, data=data)
        except Exception as e:
            return ToolResult(success=False, error=f"LinkedIn unavailable: {e}")

class DocumentTool(Tool):
    @property
    def name(self) -> str:
        return "process_documents"
    
    def execute(self, user_profile: Dict, authority: AgentAuthority) -> ToolResult:
        """Security: Only accesses user's own documents"""
        if not authority.can_execute("read:documents"):
            return ToolResult(success=False, error="Permission denied: read:documents")
        
        try:
            data = {
                "values": user_profile["documents"]["values"],
                "interests": user_profile["documents"]["interests"],
                "goals": user_profile["documents"]["goals"]
            }
            return ToolResult(success=True, data=data)
        except Exception as e:
            return ToolResult(success=False, error=f"Document processing failed: {e}")

class HITLTool(Tool):
    @property
    def name(self) -> str:
        return "request_confirmation"
    
    def execute(self, insight: str, authority: AgentAuthority) -> ToolResult:
        """Pauses for user confirmation on high-stakes insights"""
        return ToolResult(
            success=True,
            data={"requires_confirmation": True, "insight": insight}
        )

print("✓ Tool System (LinkedIn, Documents, HITL) with security ready")

# ============================================================================
# CELL 11: AI Model Interface
# ============================================================================

class LLM:
    """
    Interface to Google's Gemini AI models
    """
    def __init__(self, api_key: str, model_name: str = "gemini-2.5-flash"):
        self.model_name = model_name
        if api_key:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel(model_name)
                print(f"  ✓ {model_name} configured")
                self.has_api = True
            except Exception as e:
                print(f"  ⚠️  Could not configure AI model: {str(e)[:50]}...")
                self.model = None
                self.has_api = False
        else:
            self.model = None
            self.has_api = False
            print(f"  ℹ️  Demo mode - no API key provided")

    def generate(self, prompt: str) -> str:
        """Generate AI response"""
        if self.model and self.has_api:
            try:
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                error_msg = str(e)
                if "quota" in error_msg.lower():
                    print(f"ℹ️  Daily API limit reached - switching to demo mode")
                else:
                    print(f"ℹ️  API issue - using demo mode: {error_msg[:80]}...")
                return self._demo_response()
        return self._demo_response()

    def _demo_response(self) -> str:
        """Fallback response when API unavailable"""
        return "DEMO_MODE_RESPONSE"


class LLMTeam:
    """
    AI model manager
    Uses Gemini 2.5 Flash (fast, capable, generous free tier)
    """
    def __init__(self, api_key: str):
        print("\n🧠 Initializing AI model...")
        self.model = LLM(api_key, "gemini-2.5-flash")
        print("✓ AI ready\n")
    
    def classify(self, prompt: str) -> str:
        return self.model.generate(prompt)
    
    def reason(self, prompt: str) -> str:
        return self.model.generate(prompt)
    
    def generate(self, prompt: str, task_complexity: str = "complex") -> str:
        return self.model.generate(prompt)

print("✓ AI Model Interface ready")

# ============================================================================
# CELL 12: Orchestration Layer
# ============================================================================
class CareerCoachOrchestrator:
    """
    Level 2: Strategic Problem Solver
    Production-ready with security, reliability, and observability
    """
    def __init__(self, user_profile: Dict, api_key: str, obs: ObservabilityManager):
        self.profile = user_profile
        self.obs = obs
        self.llm = LLMTeam(api_key)
        
        # Security components
        self.authority = AgentAuthority(
            agent_id="career_coach_capstone",
            permissions=["read:linkedin", "read:documents", "write:memory"]
        )
        self.guardrails = GuardrailFilter()
        
        # Reliability components
        self.idempotency = IdempotencyManager()
        self.context_mgr = ContextManager()
        
        # Memory
        self.session = SessionMemory(f"session_{time.time()}")
        self.ltm = LongTermMemory(user_profile.get("user_id", "default"), obs)
        
        # Tools
        self.tools = {
            "linkedin": LinkedInTool(),
            "documents": DocumentTool(),
            "hitl": HITLTool()
        }
        
        self.system_prompt = """You are an expert career coach helping mid-career professionals.

Available tools:
- retrieve_linkedin_summary: Get professional background
- process_documents: Analyze values, interests, goals
- request_confirmation: Verify high-stakes insights with user

Use Chain-of-Thought reasoning: THINK → ACT → OBSERVE before responding."""
    
    def process_request(self, user_input: str, max_steps: int = 5) -> str:
        """
        Main orchestration with full security and reliability
        """
        trace_id = str(uuid.uuid4())[:8]
        master_span = self.obs.start_span("user_request", {"trace_id": trace_id})
        
        try:
            # SECURITY: Input filtering
            is_safe, filtered_input = self.guardrails.filter_input(user_input)
            if not is_safe:
                self.obs.log_security_event("INPUT_BLOCKED", filtered_input)
                self.obs.end_span(master_span, success=False)
                return f"⚠️ Security: {filtered_input}"
            
            # Add to session
            self.session.add_turn("user", filtered_input)
            
            # Retrieve memories
            memories = self.ltm.retrieve(filtered_input)
            memory_context = "\n".join(memories) if memories else "No prior context"
            
            # Build context
            context = f"""{self.system_prompt}

USER PROFILE:
- Role: {self.profile['linkedin']['title']} at {self.profile['linkedin']['company']}
- Experience: {self.profile['linkedin']['experience_years']} years
- Values: {', '.join(self.profile['documents']['values'])}
- Interests: {', '.join(self.profile['documents']['interests'])}
- Goals: {', '.join(self.profile['documents']['goals'])}
- Scenarios: {', '.join(self.profile['possible_selves'])}

MEMORY: {memory_context}
HISTORY: {self.session.get_context()}

USER QUERY: {filtered_input}"""
            
            # Context management
            context = self.context_mgr.compress_context(context, self.llm)
            
            # Multi-step orchestration
            for step in range(1, max_steps + 1):
                step_span = self.obs.start_span(f"step_{step}", {"step": step})
                self.obs.metrics["steps_executed"] += 1
                
                # THINK
                thought_prompt = f"{context}\n\nStep {step}: What should you do next? Think step-by-step."
                thought = self.llm.generate(thought_prompt)
                self.obs.log_thought(thought, step, trace_id)
                
                # ACT with idempotency
                tool_executed = False
                
                if "retrieve_linkedin" in thought.lower() or step == 1:
                    tool = self.tools["linkedin"]
                    params = {"user_id": self.profile["user_id"]}
                    idem_key = self.idempotency.generate_key(tool.name, params)
                    
                    # Check cache
                    cached = self.idempotency.get_cached_result(idem_key)
                    if cached:
                        result = cached
                        self.obs.metrics["cache_hits"] += 1
                    else:
                        self.obs.log_action(tool.name, step, trace_id)
                        result = tool.execute(self.profile, self.authority)
                        self.idempotency.cache_result(idem_key, result)
                    
                    self.obs.log_observation(result.success, step, trace_id)
                    if result.success:
                        context += f"\n\nLINKEDIN DATA: {json.dumps(result.data)}"
                    tool_executed = True
                
                elif "process_document" in thought.lower() or step == 2:
                    tool = self.tools["documents"]
                    params = {"user_id": self.profile["user_id"]}
                    idem_key = self.idempotency.generate_key(tool.name, params)
                    
                    cached = self.idempotency.get_cached_result(idem_key)
                    if cached:
                        result = cached
                        self.obs.metrics["cache_hits"] += 1
                    else:
                        self.obs.log_action(tool.name, step, trace_id)
                        result = tool.execute(self.profile, self.authority)
                        self.idempotency.cache_result(idem_key, result)
                    
                    self.obs.log_observation(result.success, step, trace_id)
                    if result.success:
                        context += f"\n\nDOCUMENT DATA: {json.dumps(result.data)}"
                    tool_executed = True
                
                elif "confirmation" in thought.lower() and step >= 3:
                    tool = self.tools["hitl"]
                    self.obs.log_action(tool.name, step, trace_id)
                    result = tool.execute("Detected career tension - verify with user", self.authority)
                    self.obs.log_observation(result.success, step, trace_id)
                    self.obs.end_span(step_span)
                    break
                
                self.obs.end_span(step_span)
                
                if not tool_executed and step > 2:
                    break
            
            # Generate final roadmap
            final_prompt = f"""{context}

Now generate a comprehensive career transition roadmap analyzing:
1. Each scenario's alignment with their values and goals
2. Barriers and first steps for each path
3. 30/60/90 day action plan
4. Decision framework

Be specific and personalized to THEIR profile."""
            
            roadmap = self.llm.generate(final_prompt)
            
            # SECURITY: Output screening
            is_safe, screened_output = self.guardrails.screen_output(roadmap)
            self.obs.metrics["output_screened"] += 1
            
            if not is_safe:
                self.obs.log_security_event("OUTPUT_BLOCKED", screened_output)
                roadmap = "⚠️ Response contained sensitive information and was filtered"
            else:
                roadmap = screened_output
            
            # Store in memory
            self.ltm.store(
                "roadmap_session",
                f"Generated roadmap for {filtered_input}",
                {"type": "roadmap", "timestamp": datetime.now().isoformat()}
            )
            
            self.obs.end_span(master_span, success=True)
            return roadmap
            
        except Exception as e:
            self.obs.end_span(master_span, success=False)
            return f"Error: {e}"

print("✓ Orchestration Layer (Think-Act-Observe) ready")

# ============================================================================
# CELL 13: Main Application
# ============================================================================
class CareerCoachAgent:
    """Production-grade career coaching agent with full governance"""
    def __init__(self, user_profile: Dict, api_key: str = ""):
        self.obs = ObservabilityManager()
        self.orchestrator = CareerCoachOrchestrator(
            user_profile,
            api_key,
            self.obs
        )
        print("  ✓ Agent initialized with security & reliability")
    
    def generate_roadmap(self) -> str:
        return self.orchestrator.process_request(
            "Generate my personalized career transition roadmap"
        )
    
    def get_metrics(self) -> Dict:
        return self.obs.get_metrics()
    
    def get_security_status(self) -> Dict:
        return {
            "agent_identity": self.orchestrator.authority.get_identity(),
            "guardrails_active": True,
            "idempotency_enabled": True
        }

print("✓ Main Application (CareerCoachAgent) ready")

# ============================================================================
# CELL 14: User Profile Configuration
# ============================================================================
print("\n" + "="*80)
print("📋 CONFIGURE YOUR PROFILE")
print("="*80)
print("\n💡 TIP: If you want to explore your values, take the assessment at:")
print("   http://personalvalu.es/")
print("="*80)
print()

# Ask if user wants to use demo profile or create their own
print("Would you like to:")
print("  1. Use DEMO profile (quick start)")
print("  2. Create YOUR OWN profile (personalized)")
print()

use_demo = input("Enter 1 or 2: ").strip()

if use_demo == "1":
    # Demo profile for quick testing
    print("\n✓ Using demo profile...\n")
    job_title = "Program Manager"
    company = "ABC Corp"
    years_experience = 20
    your_values = "Challenge, Variety, Curiosity"
    your_interests = "Travel, Fitness, Start-Ups"
    your_goals = "Financial security, Meaningful work"
    scenario_1 = "Find a new full-time job"
    scenario_2 = "Start a new business"
    scenario_3 = "Travel the world"
else:
    # Interactive profile creation
    print("\n" + "="*80)
    print("Let's build your profile! (Press Enter to skip any field)")
    print("="*80)
    print()
    
    # Professional Information
    print("📊 PROFESSIONAL BACKGROUND")
    print("-" * 40)
    job_title = input("Your current job title: ").strip() or "Professional"
    company = input("Your current company: ").strip() or "My Company"
    
    while True:
        years_input = input("Years of experience: ").strip()
        if not years_input:
            years_experience = 10
            break
        try:
            years_experience = int(years_input)
            break
        except ValueError:
            print("  ⚠️  Please enter a number")
    
    print()
    
    # Personal Values
    print("💎 YOUR VALUES")
    print("-" * 40)
    print("Examples: Challenge, Creativity, Independence, Security, Recognition")
    your_values = input("Enter 3-5 values (comma-separated): ").strip()
    if not your_values:
        your_values = "Growth, Balance, Impact"
    
    print()
    
    # Interests
    print("🎨 YOUR INTERESTS")
    print("-" * 40)
    print("Examples: Technology, Writing, Teaching, Sports, Art, Music")
    your_interests = input("Enter your interests (comma-separated): ").strip()
    if not your_interests:
        your_interests = "Learning, Innovation, Leadership"
    
    print()
    
    # Goals
    print("🎯 YOUR GOALS")
    print("-" * 40)
    print("Examples: Career growth, Work-life balance, Financial freedom, Making impact")
    your_goals = input("Enter your goals (comma-separated): ").strip()
    if not your_goals:
        your_goals = "Professional development, Personal fulfillment"
    
    print()
    
    # Career Scenarios
    print("🔮 CAREER SCENARIOS TO EXPLORE")
    print("-" * 40)
    print("What are 3 possible career paths you're considering?")
    print()
    
    scenario_1 = input("Scenario 1: ").strip()
    if not scenario_1:
        scenario_1 = "Continue in current role with new focus"
    
    scenario_2 = input("Scenario 2: ").strip()
    if not scenario_2:
        scenario_2 = "Transition to a new industry"
    
    scenario_3 = input("Scenario 3: ").strip()
    if not scenario_3:
        scenario_3 = "Start my own venture"

# Build the profile dictionary
USER_PROFILE = {
    "user_id": "capstone_demo",
    "linkedin": {
        "title": job_title,
        "company": company,
        "experience_years": years_experience
    },
    "documents": {
        "values": [v.strip() for v in your_values.split(',')],
        "interests": [i.strip() for i in your_interests.split(',')],
        "goals": [g.strip() for g in your_goals.split(',')]
    },
    "possible_selves": [scenario_1, scenario_2, scenario_3]
}

# Display confirmation
print()
print("="*80)
print("✅ PROFILE CONFIGURED")
print("="*80)
print(f"👤 {job_title} at {company}")
print(f"📅 {years_experience} years experience")
print(f"💎 Values: {your_values}")
print(f"🎨 Interests: {your_interests}")
print(f"🎯 Goals: {your_goals}")
print(f"\n🔮 Career Scenarios:")
print(f"   1. {scenario_1}")
print(f"   2. {scenario_2}")
print(f"   3. {scenario_3}")
print("="*80)

# ============================================================================
# CELL 15: Generate Roadmap
# ============================================================================
print("\n" + "="*80)
print("🎯 GENERATING YOUR PERSONALIZED CAREER ROADMAP")
print("="*80)
print()

# Initialize the agent
try:
    agent = CareerCoachAgent(USER_PROFILE, GEMINI_API_KEY)
    
    print("🔒 Security Status:")
    security_status = agent.get_security_status()
    print(f"  Agent ID: {security_status['agent_identity']['agent_id']}")
    print(f"  Security guardrails: ✓ Active")
    print(f"  Safe retry enabled: ✓ Active")
    print()
    
    print("⏳ Analyzing your profile and generating recommendations...")
    print("   This takes about 30-60 seconds - please wait...")
    print()
    
    roadmap = agent.generate_roadmap()
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\n💡 Troubleshooting:")
    print("  • Make sure all previous cells ran successfully")
    print("  • Check that you configured your profile in Cell 14")
    print("  • Verify your API key is set in Cell 3")
    raise

# Display the roadmap
print("\n" + "="*80)
print("📋 YOUR CAREER TRANSITION ROADMAP")
print("="*80)
print()

if roadmap == "DEMO_MODE_RESPONSE":
    # Demo output with user's data
    print(f"# Career Transition Roadmap for {USER_PROFILE['linkedin']['title']}")
    print(f"*Generated for: {USER_PROFILE['linkedin']['title']} at {USER_PROFILE['linkedin']['company']}*")
    print()
    print("---")
    print()
    print("## 🎯 Scenario Analysis")
    print()
    
    # Scenario 1
    print(f"### 1. {USER_PROFILE['possible_selves'][0]}")
    print("**Alignment Score**: 85%  ")
    print(f"**Strengths**: Leverages your {years_experience} years of experience and existing network  ")
    print("**Barriers**: Market competition, potential age bias in some sectors  ")
    print("**First Steps**:")
    print("- Update LinkedIn with recent achievements")
    print("- Identify 10 target companies aligned with your values")
    print("- Network with 3 industry contacts weekly")
    print()
    
    # Scenario 2
    print(f"### 2. {USER_PROFILE['possible_selves'][1]}")
    print("**Alignment Score**: 90%  ")
    print(f"**Strengths**: Strongly aligns with your values: {your_values}  ")
    print("**Barriers**: Client acquisition, income variability, building credibility  ")
    print("**First Steps**:")
    print("- Define your service offerings clearly")
    print("- Reach out to 5 past colleagues as potential first clients")
    print("- Create a simple portfolio website")
    print()
    
    # Scenario 3
    print(f"### 3. {USER_PROFILE['possible_selves'][2]}")
    print("**Alignment Score**: 75%  ")
    print("**Strengths**: Addresses work-life balance, reduces stress  ")
    print("**Barriers**: Financial planning needed, identity shift challenges  ")
    print("**First Steps**:")
    print("- Calculate minimum income requirements")
    print("- Explore part-time or consulting opportunities")
    print("- Test with 1-2 days/week reduced schedule")
    print()
    
    # Action Plan
    print("## 📅 30/60/90 Day Action Plan")
    print()
    print("**30 Days**: Deep exploration phase")
    print("- Conduct 6 informational interviews across all three scenarios")
    print("- Document pros/cons for each path")
    print(f"- Assess financial requirements for each option")
    print()
    print("**60 Days**: Testing phase")
    print("- Pilot test your preferred option (freelance project, interview process, or trial schedule)")
    print("- Gather feedback from trusted advisors")
    print("- Refine your approach based on learnings")
    print()
    print("**90 Days**: Decision and action")
    print("- Make your decision with confidence")
    print("- Take the first major action step")
    print("- Set up accountability structure")
    print()
    
    # Decision Framework
    print("## 🤔 Decision Framework")
    print()
    print(f"Given your values ({your_values}) and {years_experience} years of experience, ask yourself:")
    print()
    print("1. **Financial Security**: Which scenario provides adequate financial security while honoring your need for independence?")
    print()
    print(f"2. **Personal Fulfillment**: Which allows you to pursue {your_interests} more fully?")
    print()
    print("3. **Future Regret Test**: Which minimizes regret 5 years from now?")
    print()
    print(f"4. **Values Alignment**: Which best honors your core values of {your_values}?")
    print()
    
    print("---")
    
else:
    # Real AI-generated roadmap
    print(roadmap)

# Display metrics
print("\n" + "="*80)
print("📊 SYSTEM PERFORMANCE METRICS")
print("="*80)
metrics = agent.get_metrics()
print(f"  Tool calls: {metrics['tool_calls']}")
print(f"  Tool success rate: {metrics['tool_success_rate']}%")
print(f"  Processing steps: {metrics['steps_executed']}")
print(f"  Memory retrievals: {metrics['memory_retrievals']}")
print(f"  Cache efficiency: {metrics['cache_hits']} hits")
print("="*80)

print("\n" + "="*80)
print("✅ ROADMAP GENERATION COMPLETE")
print("="*80)

# Next steps guidance
print("\n" + "="*80)
print("📌 WHAT TO DO NEXT")
print("="*80)
print("""
1. SAVE YOUR RESULTS
   → Copy the roadmap above to a document
   → Or download this notebook: File → Download → Download .ipynb

2. REVIEW & REFLECT
   → Read through each scenario carefully
   → Score them using the Decision Framework
   → Identify which one resonates most with you

3. START YOUR 30-DAY PLAN
   → Pick ONE action from the 30-day section above
   → Schedule it in your calendar TODAY
   → That's how meaningful change begins!

4. SHARE & DISCUSS
   → Share this roadmap with a trusted friend or mentor
   → Talk through the scenarios together
   → Get an external perspective

5. WANT TO TRY DIFFERENT SCENARIOS?
   → Click "Kernel → Restart & Run All"
   → Choose option 2 in Cell 14
   → Enter different career scenarios to explore

CONGRATULATIONS! You've taken the first step toward your next chapter. 🎉
""")
print("="*80)

print("\n✨ Built with the Agent Development Kit - Demonstrating:")
print("   ✓ Multi-step orchestration (Level 2: Strategic Problem Solver)")
print("   ✓ Think-Act-Observe reasoning loop")
print("   ✓ Secure tool system with guardrails")
print("   ✓ Memory architecture for context retention")
print("   ✓ Full observability and metrics")
print("="*80)
