# Coaching Agent V3.0 Implementation Plan

**Current Version:** 2.0 - Enhanced Edition
**Target Version:** 3.0 - Production Release
**Planning Date:** December 2025

---

## Executive Summary

This document outlines the incremental development plan to evolve the Coaching Agent from V2.0 (interactive prototype with simulated tools) to V3.0 (production-ready system with real integrations, persistent memory, and comprehensive UI).

**Strategy:** Incremental drops (2.1 → 2.2 → ... → 3.0) where each drop is independently deployable and adds measurable value.

**Total Drops:** 10 releases over 3 phases

**Team Composition:** Claude (AI developer) + Business Analyst, working 2 hours per day

**Development Approach:** Sequential (safe) - each drop fully complete before moving to next

**Historical Context:**
- V1.0 developed in ~10 hours (full Level 2 agent architecture)
- V2.0 developed in ~4 hours (enhanced UX and optimization)
- V3.0 estimated at ~110-170 hours total development time

---

## Table of Contents

1. [Release Overview](#release-overview)
2. [Phase 1: Real Data Sources](#phase-1-real-data-sources)
3. [Phase 2: Persistent Memory](#phase-2-persistent-memory)
4. [Phase 3: Enhanced Output & UI](#phase-3-enhanced-output--ui)
5. [Infrastructure Requirements](#infrastructure-requirements)
6. [Testing Strategy](#testing-strategy)
7. [Risk Management](#risk-management)
8. [Success Metrics](#success-metrics)

---

## Release Overview

| Drop | Focus Area | Key Deliverables | Complexity | Est. Hours | Est. Days @ 2hr/day |
|------|------------|------------------|------------|------------|---------------------|
| **V2.1** | Foundation | OAuth infra, DB setup, config mgmt | Medium | 8-12 | 4-6 days |
| **V2.2** | LinkedIn Integration | OAuth flow, API calls, profile retrieval | High | 12-18 | 6-9 days |
| **V2.3** | Document Processing | File upload, parsing, storage | Medium | 8-14 | 4-7 days |
| **V2.4** | RAG System | Embeddings, vector search, chunking | High | 15-25 | 8-13 days |
| **V2.5** | Persistent Memory | ChromaDB production, multi-session | Medium | 6-10 | 3-5 days |
| **V2.6** | Learning System | Interaction tracking, preferences | Medium | 10-15 | 5-8 days |
| **V2.7** | Output Enhancement | PDF export, email delivery | Low | 5-8 | 3-4 days |
| **V2.8** | Calendar Integration | Google/Outlook APIs, scheduling | Medium | 10-15 | 5-8 days |
| **V2.9** | Web UI Foundation | API server, authentication, basic UI | High | 20-30 | 10-15 days |
| **V3.0** | Production Release | Dashboard, polish, deployment | High | 15-25 | 8-13 days |

**Total Estimated Timeline:** 109-172 hours | 56-88 days | **~3 months** (12 weeks)

**Note:** Calendar days assume consistent 2-hour sessions. External dependencies (API approvals, OAuth verification) may add 1-2 weeks of waiting time not reflected in development hours.

---

## Timeline Methodology

### Team Velocity Analysis

**Historical Performance:**
- **V1.0 (10 hours):** Complete Level 2 agent with security, tools, memory, orchestration, observability
- **V2.0 (4 hours):** Interactive UX, simplified memory, model optimization, enhanced documentation
- **Efficiency Factor:** 8-12x faster than traditional development due to AI-assisted development

**V3.0 Considerations:**
- Real API integrations require actual testing and debugging (slower than pure code generation)
- OAuth flows need validation with live providers
- Database setup and migrations require careful testing
- UI/UX decisions benefit from iteration
- **Conservative efficiency estimate:** 7-8x faster than traditional development

**Time Allocation per 2-hour Session:**
- Code development: ~60-90 minutes
- Testing & validation: ~20-30 minutes
- Documentation: ~10-15 minutes

### Development Approach: Sequential (Safe)

**Why Sequential:**
- Each drop fully tested before proceeding
- Learning from each phase informs next phase
- Reduces risk of compounding errors
- Allows for course correction
- Production-quality at each stage

**Alternative Approaches:**
- **Fast Track (2 months):** Combine drops, accept "good enough" quality, plan V3.1 polish
- **Phased Launch (3.5 months):** Deploy to users after each phase for feedback
- **Current Plan (3 months):** Best balance of speed and quality

### External Dependencies & Blockers

| Dependency | Estimated Wait Time | Mitigation Strategy |
|------------|---------------------|---------------------|
| LinkedIn API app approval | 1-2 weeks | Apply early in V2.1, continue other work |
| OAuth provider verification | 3-5 days | Set up during V2.1 foundation work |
| Cloud infrastructure setup | 1-3 days | Handle during V2.1, reuse for later drops |
| Domain/DNS configuration | 1-2 days | Prepare during V2.8, ready for V2.9 |

**Total potential waiting time:** 2-3 weeks (overlapped with development work where possible)

---

## Phase 1: Real Data Sources

### V2.1 - Foundation for External Integrations

**Objective:** Establish infrastructure for OAuth, database persistence, and secure configuration management.

**Estimated Effort:** 8-12 hours | 4-6 days @ 2hr/day

**Timeline Breakdown:**
- OAuth infrastructure (using Authlib): 2-3 hours
- PostgreSQL + SQLAlchemy setup: 2-3 hours
- Config management: 1-2 hours
- Basic testing: 2-3 hours
- Refactoring existing code: 1-2 hours

#### Deliverables

1. **OAuth Infrastructure**
   - Implement OAuth 2.0 client library wrapper
   - Create token storage and refresh mechanism
   - Add OAuth state management for security
   - Support multiple OAuth providers (LinkedIn, Google, Microsoft)

2. **Database Setup**
   - PostgreSQL for structured data (user profiles, sessions, credentials)
   - ChromaDB for vector storage (initial setup)
   - Database migration system (Alembic)
   - Connection pooling and retry logic

3. **Configuration Management**
   - Environment-based configuration (dev, staging, prod)
   - Secrets management (encryption at rest)
   - Feature flags system for gradual rollout
   - Logging and monitoring configuration

4. **Security Enhancements**
   - Credential encryption (Fernet or similar)
   - API key rotation mechanism
   - Audit logging for sensitive operations
   - Rate limiting foundation

#### Files to Create

```
coaching_agent/
├── config/
│   ├── __init__.py
│   ├── settings.py              # Environment-based config
│   ├── database.py              # DB connection management
│   └── secrets.py               # Secrets encryption/decryption
├── auth/
│   ├── __init__.py
│   ├── oauth_client.py          # Generic OAuth 2.0 client
│   ├── token_manager.py         # Token storage & refresh
│   └── providers.py             # OAuth provider configs
├── database/
│   ├── __init__.py
│   ├── models.py                # SQLAlchemy models
│   ├── session.py               # DB session management
│   └── migrations/              # Alembic migrations
│       └── versions/
└── tests/
    ├── test_oauth.py
    ├── test_database.py
    └── test_config.py
```

#### Files to Modify

- `coaching-agent-2-0-py-file.py` → Refactor into modular structure
  - Extract `Config` class → `config/settings.py`
  - Extract security components → `auth/` module
  - Extract database models → `database/models.py`

#### Dependencies

```python
# New requirements
psycopg2-binary>=2.9.9
sqlalchemy>=2.0.23
alembic>=1.13.0
authlib>=1.3.0           # OAuth client
cryptography>=41.0.7     # Secrets encryption
python-dotenv>=1.0.0     # Environment variables
redis>=5.0.1             # Token caching
```

#### Testing Requirements

- Unit tests for OAuth token lifecycle
- Integration tests for database operations
- Security tests for credential encryption
- Configuration tests for all environments

#### Success Criteria

- [ ] OAuth flow completes successfully (mock provider)
- [ ] Database migrations run without errors
- [ ] Secrets are encrypted at rest
- [ ] All configuration loads from environment
- [ ] 100% test coverage for auth and config modules

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| OAuth complexity | High | Use well-tested library (Authlib), extensive testing |
| Database schema changes | Medium | Alembic migrations with rollback capability |
| Secret leakage | Critical | Code review, secret scanning, audit logs |

---

### V2.2 - LinkedIn Integration

**Objective:** Replace simulated LinkedIn tool with real LinkedIn API integration.

**Estimated Effort:** 12-18 hours | 6-9 days @ 2hr/day

**Timeline Breakdown:**
- LinkedIn OAuth flow: 3-4 hours (includes testing with real LinkedIn)
- API client implementation: 3-4 hours
- Data mapping and validation: 2-3 hours
- Error handling and edge cases: 2-3 hours
- Integration testing: 2-4 hours

**Note:** LinkedIn API app approval may take 1-2 weeks (external dependency). Apply early and continue other work in parallel.

#### Deliverables

1. **LinkedIn OAuth Implementation**
   - LinkedIn OAuth 2.0 authorization flow
   - Scope management (r_liteprofile, r_emailaddress, w_member_social)
   - User consent screen integration
   - Token storage per user

2. **LinkedIn API Client**
   - Profile data retrieval (name, headline, summary)
   - Work experience extraction
   - Education history
   - Skills and endorsements
   - Rate limiting and retry logic

3. **Data Mapping**
   - Map LinkedIn API response to internal profile schema
   - Handle missing/optional fields gracefully
   - Data validation and sanitization
   - PII handling in accordance with privacy policy

4. **Backward Compatibility**
   - Fallback to manual entry if OAuth fails
   - Support for users without LinkedIn
   - Migration path for existing demo profiles

#### Files to Create

```
coaching_agent/
├── integrations/
│   ├── __init__.py
│   ├── linkedin/
│   │   ├── __init__.py
│   │   ├── client.py           # LinkedIn API client
│   │   ├── oauth.py            # LinkedIn OAuth flow
│   │   ├── schemas.py          # Response models
│   │   └── mapper.py           # API → Internal mapping
├── tools/
│   ├── __init__.py
│   ├── base.py                 # Abstract Tool class
│   └── linkedin_tool_v2.py     # Updated LinkedInTool
└── tests/
    ├── integrations/
    │   └── test_linkedin.py
    └── fixtures/
        └── linkedin_responses.json
```

#### Files to Modify

- `LinkedInTool` class → Update to use real API
- `CareerCoachOrchestrator` → Add LinkedIn connection flow
- `Config` → Add LinkedIn OAuth credentials

#### API Integration Details

```python
# LinkedIn API Endpoints
GET /v2/me
GET /v2/me/profile
GET /v2/positions
GET /v2/educations

# OAuth Scopes Required
r_liteprofile    # Basic profile
r_emailaddress   # Email (for user identification)
w_member_social  # Optional: for future features
```

#### Testing Requirements

- Mock LinkedIn API responses
- Test OAuth flow (authorization code, token exchange)
- Test error handling (API down, invalid token, rate limits)
- Test data mapping for various profile types
- Integration test with LinkedIn sandbox (if available)

#### Success Criteria

- [ ] User can connect LinkedIn account via OAuth
- [ ] Profile data retrieved matches LinkedIn profile
- [ ] Token refresh works automatically
- [ ] Graceful degradation if API unavailable
- [ ] No PII leakage in logs

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| LinkedIn API changes | High | Version API calls, monitor LinkedIn changelog |
| Rate limits | Medium | Implement caching, request throttling |
| User privacy concerns | High | Clear consent, data minimization, privacy policy |
| OAuth security | Critical | PKCE flow, state parameter validation |

---

### V2.3 - Document Processing Foundation

**Objective:** Enable users to upload and parse documents (resumes, values assessments, career journals).

**Estimated Effort:** 8-14 hours | 4-7 days @ 2hr/day

**Timeline Breakdown:**
- File upload system: 2-3 hours
- PDF/Word parsing: 2-3 hours
- Resume extraction logic: 2-3 hours
- Storage integration (S3 or local): 1-2 hours
- Testing with various documents: 2-3 hours

#### Deliverables

1. **File Upload System**
   - Secure file upload endpoint (max size, file type validation)
   - Virus scanning integration (ClamAV or cloud service)
   - Temporary storage during processing
   - Permanent storage after processing (S3 or equivalent)

2. **Document Parsing**
   - PDF parsing (PyPDF2, pdfplumber for complex layouts)
   - Word document parsing (python-docx)
   - Plain text processing
   - OCR for scanned documents (Tesseract, optional)

3. **Content Extraction**
   - Resume parser (education, experience, skills)
   - Free-form text extraction (journals, notes)
   - Metadata extraction (creation date, author)
   - Structure preservation where relevant

4. **Document Management**
   - User document library
   - Document versioning
   - Delete/replace functionality
   - Document privacy controls

#### Files to Create

```
coaching_agent/
├── documents/
│   ├── __init__.py
│   ├── upload.py              # File upload handling
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── pdf_parser.py      # PDF extraction
│   │   ├── docx_parser.py     # Word docs
│   │   ├── text_parser.py     # Plain text
│   │   └── resume_parser.py   # Resume-specific
│   ├── storage.py             # Document storage abstraction
│   └── models.py              # Document metadata models
├── tools/
│   └── document_tool_v2.py    # Updated DocumentTool
└── tests/
    ├── documents/
    │   ├── test_parsers.py
    │   └── test_upload.py
    └── fixtures/
        ├── sample_resume.pdf
        ├── sample_journal.docx
        └── sample_values.txt
```

#### Files to Modify

- `DocumentTool` class → Use real document parsing
- `GuardrailFilter` → Add file type validation
- Database models → Add document metadata tables

#### Dependencies

```python
# New requirements
PyPDF2>=3.0.1
pdfplumber>=0.10.3        # Better table/layout extraction
python-docx>=1.1.0
python-magic>=0.4.27      # File type detection
boto3>=1.34.0             # S3 storage (optional)
clamd>=1.0.2              # ClamAV integration (optional)
pytesseract>=0.3.10       # OCR (optional)
```

#### Document Processing Pipeline

```
1. Upload → Validation (type, size, virus scan)
2. Store → Temporary storage
3. Parse → Extract text and structure
4. Analyze → Extract entities (skills, dates, etc.)
5. Store → Permanent storage + metadata in DB
6. Index → Prepare for RAG (V2.4)
```

#### Testing Requirements

- Unit tests for each parser type
- Test with malformed/corrupted files
- Test with various resume formats
- Test upload size limits and file type restrictions
- Security tests for malicious file uploads

#### Success Criteria

- [ ] Upload PDF resume → Extracts work experience correctly
- [ ] Upload Word doc → Parses content accurately
- [ ] Invalid file type → Rejected with clear error
- [ ] Large file → Rejected with size limit error
- [ ] Documents stored securely with user isolation

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Malicious file upload | Critical | Virus scanning, sandboxed parsing, file type validation |
| Parsing errors | Medium | Graceful degradation, manual entry fallback |
| Storage costs | Low | Compression, retention policies, S3 lifecycle rules |
| Privacy concerns | High | Encryption at rest, access controls, audit logs |

---

### V2.4 - RAG (Retrieval Augmented Generation) System

**Objective:** Implement semantic search over user documents to enhance AI recommendations.

**Estimated Effort:** 15-25 hours | 8-13 days @ 2hr/day

**Timeline Breakdown:**
- Chunking implementation: 3-4 hours
- Embedding integration: 2-3 hours
- ChromaDB vector search: 3-4 hours
- Context building: 2-3 hours
- LLM integration: 2-3 hours
- Quality tuning & experimentation: 3-8 hours (iterative process)

**Note:** This is the longest drop in Phase 1 due to quality tuning requirements. Accept "good enough" for 15 hours, or optimize thoroughly for 25 hours.

#### Deliverables

1. **Embedding Generation**
   - Text chunking strategy (semantic, fixed-size, sliding window)
   - Embedding model integration (OpenAI, Sentence-Transformers, or Gemini)
   - Batch processing for efficiency
   - Embedding storage in vector database

2. **Vector Search**
   - ChromaDB collection management per user
   - Semantic similarity search
   - Hybrid search (keyword + semantic)
   - Result ranking and relevance scoring

3. **Context Building**
   - Retrieve relevant chunks for user query
   - Context window management (token limits)
   - Source attribution (which document provided info)
   - Deduplication of similar content

4. **Integration with LLM**
   - Augment prompts with retrieved context
   - Cite sources in responses
   - Handle cases where retrieval returns no results
   - A/B test RAG vs. non-RAG responses

#### Files to Create

```
coaching_agent/
├── rag/
│   ├── __init__.py
│   ├── embeddings.py          # Embedding generation
│   ├── chunking.py            # Text chunking strategies
│   ├── retriever.py           # Vector search
│   ├── context_builder.py     # Build context for LLM
│   └── models.py              # Embedding metadata
├── tools/
│   └── rag_tool.py            # RAG-enabled document tool
└── tests/
    ├── rag/
    │   ├── test_embeddings.py
    │   ├── test_chunking.py
    │   └── test_retrieval.py
    └── fixtures/
        └── sample_documents.json
```

#### Files to Modify

- `DocumentTool` → Add RAG retrieval
- `CareerCoachOrchestrator` → Integrate RAG into reasoning loop
- `LongTermMemory` → Use ChromaDB for storage
- `ContextManager` → Include RAG context in token management

#### Dependencies

```python
# New requirements
sentence-transformers>=2.2.2   # Local embeddings
openai>=1.6.1                  # Optional: OpenAI embeddings
langchain>=0.1.0               # RAG utilities
faiss-cpu>=1.7.4               # Optional: faster vector search
```

#### Chunking Strategy

```python
# Semantic chunking (preferred)
- Split on natural boundaries (paragraphs, sections)
- Max 512 tokens per chunk
- 50 token overlap between chunks

# Metadata per chunk
- Source document ID
- Chunk position
- Section heading (if available)
- Timestamp
```

#### Testing Requirements

- Test chunking with various document types
- Test embedding generation (consistency, quality)
- Test retrieval relevance (precision@k metrics)
- Test with no relevant documents (graceful handling)
- Performance tests (embedding speed, search latency)

#### Success Criteria

- [ ] Documents chunked and embedded successfully
- [ ] Semantic search returns relevant results
- [ ] LLM responses include source citations
- [ ] Search latency < 500ms for typical queries
- [ ] Precision@3 > 80% on test queries

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Poor retrieval quality | High | Test multiple embedding models, tune chunking |
| Embedding costs | Medium | Use open-source models (Sentence-Transformers) |
| Search latency | Medium | Caching, index optimization, result limits |
| Context window overflow | Medium | Smart truncation, prioritize recent/relevant |

---

## Phase 2: Persistent Memory

### V2.5 - Production ChromaDB & Multi-Session Memory

**Objective:** Replace in-memory storage with persistent ChromaDB for long-term context retention across sessions.

**Estimated Effort:** 6-10 hours | 3-5 days @ 2hr/day

**Timeline Breakdown:**
- ChromaDB persistent config: 1-2 hours
- Session management: 2-3 hours
- Memory hierarchy (working/short/long-term): 2-3 hours
- Migration and testing: 1-2 hours

**Note:** Building on V2.4's ChromaDB work makes this mostly refactoring with clear requirements.

#### Deliverables

1. **ChromaDB Production Setup**
   - Persistent storage configuration (disk-based)
   - Collection management per user
   - Index optimization for performance
   - Backup and restore procedures

2. **Multi-Session Support**
   - Session tracking (start, end, resume)
   - Conversation history persistence
   - Session metadata (device, location, duration)
   - Session search and retrieval

3. **Memory Hierarchy**
   - Working memory (current session, Redis cache)
   - Short-term memory (recent sessions, PostgreSQL)
   - Long-term memory (all historical data, ChromaDB)
   - Memory consolidation strategy

4. **Data Migration**
   - Migrate existing in-memory data to ChromaDB
   - Backward compatibility during transition
   - Data validation after migration

#### Files to Create

```
coaching_agent/
├── memory/
│   ├── __init__.py
│   ├── chroma_manager.py      # ChromaDB operations
│   ├── session_manager.py     # Session lifecycle
│   ├── memory_hierarchy.py    # Working/short/long-term
│   └── migration.py           # Data migration scripts
└── tests/
    ├── memory/
    │   ├── test_chroma.py
    │   ├── test_sessions.py
    │   └── test_migration.py
    └── fixtures/
        └── sample_memory.json
```

#### Files to Modify

- `LongTermMemory` class → Use ChromaDB backend
- `SessionMemory` → Add persistence
- `CareerCoachOrchestrator` → Load previous sessions

#### ChromaDB Schema

```python
# Collection per user
collection_name = f"user_{user_id}_memory"

# Document structure
{
    "id": "session_123_turn_5",
    "content": "User discussed career transition...",
    "metadata": {
        "session_id": "session_123",
        "timestamp": "2025-12-21T10:30:00Z",
        "turn_number": 5,
        "role": "user",
        "type": "conversation",
        "tags": ["career", "transition"]
    },
    "embedding": [0.123, 0.456, ...]  # Generated automatically
}
```

#### Testing Requirements

- Test ChromaDB persistence across restarts
- Test session resume functionality
- Test memory retrieval accuracy
- Test concurrent session handling
- Load testing (1000+ sessions per user)

#### Success Criteria

- [ ] ChromaDB data persists after restart
- [ ] User can resume previous conversation
- [ ] Memory retrieval < 200ms
- [ ] Zero data loss during migration
- [ ] Support 100+ concurrent sessions

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Data corruption | Critical | Regular backups, transaction logs, validation |
| Migration failures | High | Dry-run testing, rollback plan, incremental migration |
| Performance degradation | Medium | Index optimization, query caching, sharding |
| Disk space growth | Low | Retention policies, compression, archival |

---

### V2.6 - Learning System & Preference Modeling

**Objective:** Track user interactions and outcomes to improve future recommendations.

**Estimated Effort:** 10-15 hours | 5-8 days @ 2hr/day

**Timeline Breakdown:**
- Event tracking system: 3-4 hours
- Preference modeling: 3-4 hours
- Outcome tracking: 2-3 hours
- Adaptive recommendations: 2-4 hours

**Note:** Simple click tracking = 10 hours; ML-based preference learning = 15 hours.

#### Deliverables

1. **Interaction Tracking**
   - Track which recommendations user viewed/acted on
   - Track time spent on each scenario
   - Track decision outcomes (which path chosen)
   - Track milestone completion

2. **Preference Learning**
   - Implicit preferences (what user explores more)
   - Explicit preferences (ratings, feedback)
   - Value alignment scoring over time
   - Communication style preferences

3. **Outcome Tracking**
   - Track 30/60/90 day plan progress
   - Success metrics per action item
   - Path-to-outcome mapping
   - Aggregate anonymized success patterns

4. **Adaptive Recommendations**
   - Adjust recommendations based on past behavior
   - Personalize communication style
   - Prioritize successful strategies
   - Learn from similar user patterns (privacy-preserving)

#### Files to Create

```
coaching_agent/
├── learning/
│   ├── __init__.py
│   ├── tracker.py             # Event tracking
│   ├── preferences.py         # Preference modeling
│   ├── outcomes.py            # Outcome tracking
│   └── recommender.py         # Adaptive recommendations
├── analytics/
│   ├── __init__.py
│   ├── user_analytics.py      # Per-user insights
│   └── aggregate_analytics.py # Anonymous patterns
└── tests/
    └── learning/
        ├── test_tracker.py
        ├── test_preferences.py
        └── test_recommender.py
```

#### Files to Modify

- `CareerCoachOrchestrator` → Track interactions
- `LLMTeam.generate()` → Incorporate preferences
- Database models → Add interaction/outcome tables

#### Event Tracking Schema

```python
# Events to track
{
    "event_type": "scenario_viewed",
    "user_id": "user_123",
    "session_id": "session_456",
    "timestamp": "2025-12-21T10:30:00Z",
    "metadata": {
        "scenario_id": "scenario_1",
        "scenario_name": "Start consulting business",
        "duration_seconds": 120,
        "interactions": ["expanded", "saved"]
    }
}

# Outcome tracking
{
    "outcome_type": "action_completed",
    "user_id": "user_123",
    "action_id": "action_789",
    "action_name": "Schedule informational interview",
    "planned_date": "2025-12-25",
    "completed_date": "2025-12-26",
    "success": true,
    "feedback": "Very helpful"
}
```

#### Testing Requirements

- Test event capture accuracy
- Test preference inference accuracy
- Test recommendation adaptation
- Privacy tests (no PII in analytics)
- A/B test adaptive vs. static recommendations

#### Success Criteria

- [ ] 100% of user interactions tracked
- [ ] Preferences converge within 3 sessions
- [ ] Adaptive recommendations show 20% improvement in engagement
- [ ] All analytics anonymized and GDPR-compliant
- [ ] User can view/delete their interaction history

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Privacy violations | Critical | Anonymization, consent, data minimization, audit |
| Biased recommendations | Medium | Diverse training data, fairness metrics, human review |
| Over-personalization | Low | Exploration/exploitation balance, serendipity factor |
| Data drift | Medium | Regular model retraining, performance monitoring |

---

## Phase 3: Enhanced Output & UI

### V2.7 - PDF Export & Email Delivery

**Objective:** Enable users to receive professional PDF roadmaps via email.

**Estimated Effort:** 5-8 hours | 3-4 days @ 2hr/day

**Timeline Breakdown:**
- PDF generation with templates: 2-3 hours
- Email integration (SendGrid): 1-2 hours
- Template system: 1-2 hours
- Testing: 1 hour

**Note:** Well-established libraries make this straightforward.

#### Deliverables

1. **PDF Generation**
   - Professional template design
   - Markdown to PDF conversion
   - Brand customization (logo, colors)
   - Table of contents, page numbers
   - Interactive links (in digital version)

2. **Email Integration**
   - SMTP configuration (SendGrid, AWS SES, Mailgun)
   - Email templates (HTML + plain text)
   - Attachment handling
   - Delivery tracking (opened, clicked)

3. **Template System**
   - Jinja2 templates for flexibility
   - Multiple themes (professional, creative, minimal)
   - User customization options
   - Template preview before sending

4. **Delivery Options**
   - Immediate delivery
   - Scheduled delivery
   - Recurring summaries (weekly progress)
   - Share with others (mentors, advisors)

#### Files to Create

```
coaching_agent/
├── export/
│   ├── __init__.py
│   ├── pdf_generator.py       # PDF creation
│   ├── email_sender.py        # Email delivery
│   └── templates/
│       ├── roadmap_template.html
│       ├── email_template.html
│       └── styles.css
├── templates/
│   ├── professional/
│   ├── creative/
│   └── minimal/
└── tests/
    └── export/
        ├── test_pdf.py
        └── test_email.py
```

#### Files to Modify

- `CareerCoachAgent` → Add export methods
- Main execution flow → Offer export after generation

#### Dependencies

```python
# New requirements
reportlab>=4.0.7           # PDF generation
weasyprint>=60.1           # HTML to PDF (alternative)
jinja2>=3.1.2              # Templating
sendgrid>=6.11.0           # Email (option 1)
boto3>=1.34.0              # AWS SES (option 2)
premailer>=3.10.0          # Inline CSS for email
```

#### PDF Template Structure

```
┌─────────────────────────────────────┐
│  Career Transition Roadmap          │
│  Generated for: [User Name]         │
│  Date: [Generation Date]            │
├─────────────────────────────────────┤
│  Table of Contents                  │
│  1. Executive Summary               │
│  2. Scenario Analysis               │
│  3. 30/60/90 Day Action Plan        │
│  4. Decision Framework              │
│  5. Resources & Next Steps          │
├─────────────────────────────────────┤
│  [Content sections...]              │
├─────────────────────────────────────┤
│  Footer: Page X of Y | Generated by │
│  Coaching Agent v3.0                │
└─────────────────────────────────────┘
```

#### Testing Requirements

- Test PDF generation with various content lengths
- Test email delivery (success, bounce, spam)
- Test template rendering across email clients
- Test with/without attachments
- Test delivery tracking

#### Success Criteria

- [ ] PDF generated within 5 seconds
- [ ] Email delivered within 60 seconds
- [ ] 95%+ email deliverability rate
- [ ] PDF renders correctly in all major PDF readers
- [ ] User can customize template before export

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Email spam filters | Medium | Proper SPF/DKIM/DMARC, warm up IPs, engagement tracking |
| PDF rendering issues | Low | Test across readers, fallback to simple template |
| Delivery failures | Medium | Retry logic, delivery status tracking, error notifications |
| Attachment size limits | Low | Compression, size warnings, web link fallback |

---

### V2.8 - Calendar Integration

**Objective:** Automatically schedule action items from roadmaps into user calendars.

**Estimated Effort:** 10-15 hours | 5-8 days @ 2hr/day

**Timeline Breakdown:**
- Google Calendar OAuth + API: 3-4 hours
- Microsoft Graph API: 3-4 hours
- Smart scheduling logic: 2-3 hours
- Reminder system: 1-2 hours
- Testing: 1-2 hours

**Note:** OAuth setup is fast with existing V2.1 infrastructure. API integration is straightforward with good documentation.

#### Deliverables

1. **Google Calendar Integration**
   - OAuth 2.0 for Google Calendar API
   - Event creation (with reminders)
   - Event updates and cancellations
   - Calendar selection (personal, work, etc.)

2. **Microsoft Outlook Integration**
   - OAuth 2.0 for Microsoft Graph API
   - Event creation via Graph API
   - Support for Office 365 and Outlook.com
   - Time zone handling

3. **Smart Scheduling**
   - Respect user's available time slots
   - Avoid conflicts with existing events
   - Suggest optimal times based on action type
   - Batch scheduling (entire 30/60/90 plan)

4. **Reminder System**
   - Pre-event reminders (1 day, 1 hour)
   - Progress check-ins
   - Milestone celebrations
   - Overdue task alerts

#### Files to Create

```
coaching_agent/
├── integrations/
│   ├── google_calendar/
│   │   ├── __init__.py
│   │   ├── client.py          # Google Calendar API
│   │   └── oauth.py
│   ├── microsoft_calendar/
│   │   ├── __init__.py
│   │   ├── client.py          # Microsoft Graph API
│   │   └── oauth.py
├── scheduling/
│   ├── __init__.py
│   ├── scheduler.py           # Smart scheduling logic
│   └── reminders.py           # Reminder management
└── tests/
    └── integrations/
        ├── test_google_calendar.py
        └── test_microsoft_calendar.py
```

#### Files to Modify

- `CareerCoachAgent` → Add calendar scheduling option
- OAuth infrastructure → Support Google/Microsoft

#### Calendar Event Structure

```python
# Action item from roadmap → Calendar event
{
    "summary": "Informational interview with industry contact",
    "description": "30-Day Action Plan: Conduct informational interview\n\n"
                   "Goal: Learn about consulting business\n"
                   "Preparation: Prepare 5 questions",
    "start": {
        "dateTime": "2025-12-28T14:00:00",
        "timeZone": "America/Los_Angeles"
    },
    "end": {
        "dateTime": "2025-12-28T15:00:00",
        "timeZone": "America/Los_Angeles"
    },
    "reminders": {
        "useDefault": False,
        "overrides": [
            {"method": "email", "minutes": 1440},  # 1 day before
            {"method": "popup", "minutes": 60}      # 1 hour before
        ]
    },
    "colorId": "9"  # Blue for career actions
}
```

#### Testing Requirements

- Test OAuth flow for both providers
- Test event creation, update, delete
- Test time zone conversions
- Test conflict detection
- Mock API for integration tests

#### Success Criteria

- [ ] User can connect calendar in < 30 seconds
- [ ] All 30/60/90 day actions scheduled correctly
- [ ] Reminders delivered on time
- [ ] No duplicate events created
- [ ] Graceful handling of API failures

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| OAuth token expiry | Medium | Automatic refresh, user notification if fails |
| API rate limits | Medium | Request throttling, batch operations |
| Time zone issues | Low | Use user's preferred time zone, test edge cases |
| Calendar pollution | Low | Batch confirmation, allow preview before scheduling |

---

### V2.9 - Web UI Foundation

**Objective:** Create a web-based interface with API backend for browser access.

**Estimated Effort:** 20-30 hours | 10-15 days @ 2hr/day

**Timeline Breakdown:**
- FastAPI backend setup: 4-5 hours (API routes, auth, docs)
- React frontend: 10-15 hours (components, flows, styling)
- Integration & testing: 4-6 hours (E2E tests, bug fixes)
- Deployment setup: 2-4 hours

**Note:** This is the largest single drop. Lower bound (20 hrs) = minimal viable UI; Upper bound (30 hrs) = polished professional UI.

#### Deliverables

1. **FastAPI Backend**
   - RESTful API endpoints
   - WebSocket for real-time updates
   - API authentication (JWT tokens)
   - API documentation (OpenAPI/Swagger)
   - Rate limiting and CORS

2. **React Frontend**
   - Modern responsive UI
   - Profile creation flow
   - Roadmap display
   - Document upload interface
   - Settings and preferences

3. **Authentication System**
   - User registration and login
   - Password reset flow
   - OAuth social login (Google, LinkedIn)
   - Session management
   - Multi-factor authentication (optional)

4. **Core Features**
   - Interactive roadmap builder
   - Scenario comparison view
   - Progress tracking timeline
   - Document library
   - Settings/preferences

#### Files to Create

```
coaching_agent/
├── api/
│   ├── __init__.py
│   ├── main.py                # FastAPI app
│   ├── routes/
│   │   ├── auth.py            # Authentication endpoints
│   │   ├── profile.py         # User profile
│   │   ├── roadmap.py         # Roadmap generation
│   │   ├── documents.py       # Document upload
│   │   └── integrations.py    # OAuth connections
│   ├── middleware/
│   │   ├── auth.py            # JWT verification
│   │   └── rate_limit.py      # Rate limiting
│   ├── schemas.py             # Pydantic models
│   └── websocket.py           # Real-time updates
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Auth/
│   │   │   ├── Profile/
│   │   │   ├── Roadmap/
│   │   │   ├── Documents/
│   │   │   └── Settings/
│   │   ├── services/
│   │   │   └── api.ts         # API client
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── package.json
│   └── tsconfig.json
└── tests/
    ├── api/
    │   └── test_routes.py
    └── e2e/
        └── test_user_flow.py
```

#### Dependencies

```python
# Backend
fastapi>=0.109.0
uvicorn[standard]>=0.27.0
python-jose[cryptography]>=3.3.0  # JWT
passlib[bcrypt]>=1.7.4            # Password hashing
python-multipart>=0.0.6           # File uploads
slowapi>=0.1.9                    # Rate limiting
```

```json
// Frontend (package.json)
{
  "dependencies": {
    "react": "^18.2.0",
    "react-router-dom": "^6.21.0",
    "axios": "^1.6.5",
    "tailwindcss": "^3.4.1",
    "react-query": "^3.39.3",
    "@headlessui/react": "^1.7.17"
  }
}
```

#### API Endpoints

```
Authentication:
POST   /api/auth/register
POST   /api/auth/login
POST   /api/auth/refresh
POST   /api/auth/logout
POST   /api/auth/password-reset

Profile:
GET    /api/profile
PUT    /api/profile
POST   /api/profile/linkedin/connect
GET    /api/profile/linkedin/status

Roadmap:
POST   /api/roadmap/generate
GET    /api/roadmap/{roadmap_id}
GET    /api/roadmap/list
POST   /api/roadmap/export/pdf
POST   /api/roadmap/export/email

Documents:
POST   /api/documents/upload
GET    /api/documents/list
GET    /api/documents/{document_id}
DELETE /api/documents/{document_id}

Integrations:
POST   /api/integrations/calendar/google/connect
POST   /api/integrations/calendar/schedule

WebSocket:
WS     /ws/roadmap/generate
```

#### UI Wireframes

```
┌─────────────────────────────────────┐
│  [Logo] Career Coach    [Profile ▼] │
├─────────────────────────────────────┤
│  Dashboard                           │
│                                      │
│  ┌─────────────┐  ┌─────────────┐  │
│  │ Current     │  │ Progress    │  │
│  │ Roadmap     │  │ Tracking    │  │
│  │             │  │             │  │
│  └─────────────┘  └─────────────┘  │
│                                      │
│  ┌─────────────┐  ┌─────────────┐  │
│  │ Documents   │  │ Integrations│  │
│  │ 3 uploaded  │  │ LinkedIn ✓  │  │
│  └─────────────┘  └─────────────┘  │
│                                      │
│  [+ Create New Roadmap]              │
└─────────────────────────────────────┘
```

#### Testing Requirements

- API endpoint tests (100% coverage)
- Frontend component tests (React Testing Library)
- E2E tests (Playwright/Cypress)
- Performance tests (load testing with Locust)
- Security tests (OWASP Top 10)

#### Success Criteria

- [ ] User can register and login
- [ ] User can create profile via web UI
- [ ] Roadmap generates and displays in browser
- [ ] All document operations work via UI
- [ ] API response time < 500ms (p95)
- [ ] UI loads in < 2 seconds

#### Risks & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Security vulnerabilities | Critical | Security audit, dependency scanning, HTTPS only |
| Performance issues | Medium | Caching, CDN, code splitting, lazy loading |
| Browser compatibility | Low | Test on all major browsers, polyfills |
| API changes breaking frontend | Medium | API versioning, backward compatibility |

---

### V3.0 - Production Release

**Objective:** Final polish, progress dashboard, model orchestration, and production deployment.

**Estimated Effort:** 15-25 hours | 8-13 days @ 2hr/day

**Timeline Breakdown:**
- Progress dashboard: 4-6 hours (UI components, analytics backend, visualization)
- Model team orchestration: 3-4 hours (router implementation, model integration)
- Production infrastructure: 4-6 hours (Docker = 4 hrs, Kubernetes = 6 hrs)
- Monitoring/logging: 2-3 hours
- Documentation & polish: 2-3 hours
- Final testing: 2-3 hours

**Note:** Infrastructure complexity is the main variable. Docker-only deployment = 15 hours; Full K8s = 25 hours.

#### Deliverables

1. **Progress Dashboard**
   - Visual timeline of career transition
   - Action item checklist with completion tracking
   - Milestone celebrations
   - Analytics and insights (time invested, progress rate)
   - Share progress with accountability partners

2. **Team of AI Models**
   - Strategic planner (Gemini 3 Pro or Claude Opus)
   - Quick responder (Gemini 2.5 Flash)
   - Specialized evaluator (Fine-tuned model for career decisions)
   - Model router (choose model based on task)

3. **Production Infrastructure**
   - Kubernetes deployment (auto-scaling)
   - Load balancer (traffic distribution)
   - CDN for frontend assets
   - Monitoring (Prometheus, Grafana)
   - Error tracking (Sentry)
   - Log aggregation (ELK stack)

4. **Final Polish**
   - Comprehensive documentation
   - Video tutorials
   - Onboarding flow
   - Help system and FAQs
   - Accessibility (WCAG 2.1 AA compliance)
   - Internationalization (i18n) foundation

5. **Compliance & Legal**
   - Privacy policy
   - Terms of service
   - GDPR compliance
   - Data processing agreement
   - Cookie consent

#### Files to Create

```
coaching_agent/
├── dashboard/
│   ├── __init__.py
│   ├── progress_tracker.py    # Progress calculations
│   ├── analytics.py           # User analytics
│   └── visualization.py       # Chart data
├── llm/
│   ├── model_router.py        # Choose model for task
│   ├── team_orchestrator.py   # Coordinate multiple models
│   └── models/
│       ├── strategic_planner.py
│       ├── quick_responder.py
│       └── evaluator.py
├── deployment/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── kubernetes/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── ingress.yaml
│   └── terraform/             # Infrastructure as code
├── docs/
│   ├── user_guide.md
│   ├── api_reference.md
│   ├── deployment_guide.md
│   └── contributing.md
└── legal/
    ├── privacy_policy.md
    ├── terms_of_service.md
    └── data_processing.md
```

#### Model Team Strategy

```python
class ModelRouter:
    def route_task(self, task_type: str, complexity: str) -> str:
        if task_type == "strategic_planning" and complexity == "high":
            return "gemini-3-pro"  # Deep reasoning
        elif task_type == "quick_response":
            return "gemini-2.5-flash"  # Fast, efficient
        elif task_type == "career_evaluation":
            return "career-specialist-ft"  # Fine-tuned model
        else:
            return "gemini-2.5-flash"  # Default
```

#### Dashboard Features

```
┌─────────────────────────────────────┐
│  Career Transition Dashboard         │
├─────────────────────────────────────┤
│  Day 45 of 90                        │
│  [████████████░░░░░░] 50%           │
│                                      │
│  Milestones:                         │
│  ✓ 30-Day Review (completed)        │
│  ◆ 60-Day Review (in 15 days)       │
│  ○ 90-Day Decision (in 45 days)     │
│                                      │
│  Action Items (8/12 complete):       │
│  ✓ Update LinkedIn                  │
│  ✓ 3 informational interviews        │
│  ⧗ Create portfolio website         │
│  ○ Schedule 2 more interviews       │
│                                      │
│  [View Full Timeline] [Share]        │
└─────────────────────────────────────┘
```

#### Deployment Architecture

```
                    ┌──────────┐
                    │  CDN     │
                    └────┬─────┘
                         │
                    ┌────▼─────┐
                    │  Load    │
                    │ Balancer │
                    └────┬─────┘
                         │
            ┌────────────┼────────────┐
            │            │            │
       ┌────▼───┐   ┌───▼────┐  ┌───▼────┐
       │ API    │   │ API    │  │ API    │
       │ Server │   │ Server │  │ Server │
       └────┬───┘   └───┬────┘  └───┬────┘
            │           │           │
            └───────────┼───────────┘
                        │
            ┌───────────┼───────────┐
            │           │           │
       ┌────▼───┐  ┌───▼────┐ ┌───▼────┐
       │ Postgres│  │ Redis  │ │ ChromaDB│
       │   DB    │  │ Cache  │ │ Vector  │
       └─────────┘  └────────┘ └────────┘
```

#### Testing Requirements

- Full E2E test suite
- Load testing (1000+ concurrent users)
- Chaos engineering (failure scenarios)
- Security penetration testing
- Accessibility audit
- Performance benchmarking

#### Success Criteria

- [ ] Dashboard shows accurate progress
- [ ] Model routing reduces costs by 30%
- [ ] System handles 10,000+ users
- [ ] 99.9% uptime SLA
- [ ] All legal compliance requirements met
- [ ] User satisfaction score > 4.5/5

#### Launch Checklist

- [ ] All features tested and verified
- [ ] Documentation complete
- [ ] Monitoring and alerts configured
- [ ] Backup and disaster recovery tested
- [ ] Security audit passed
- [ ] Privacy policy published
- [ ] Customer support system ready
- [ ] Marketing materials prepared
- [ ] Beta testing completed
- [ ] Production deployment successful

---

## Infrastructure Requirements

### Timeline-Aware Infrastructure Strategy

Given the 3-month development timeline, infrastructure can be scaled incrementally:

**Phase 1 (Months 1-2):** Development & Testing
- Local development (PostgreSQL, ChromaDB)
- Free tier cloud services (Heroku/Render for testing)
- No production costs

**Phase 2 (Month 2-3):** Staging & Pre-Production
- Small cloud instances for staging
- Test with real users (beta)
- Estimated cost: $100-300/month

**Phase 3 (Month 3+):** Production Launch
- Scale to production infrastructure (see below)
- Estimated cost: $500-2,125/month (scales with users)

### Minimum Production Infrastructure

#### Compute
- **Application Servers:** 3x VMs (4 vCPU, 16 GB RAM each)
- **Database Server:** 1x VM (8 vCPU, 32 GB RAM)
- **Load Balancer:** Managed service (AWS ALB, GCP Load Balancer)

#### Storage
- **PostgreSQL:** 500 GB SSD (structured data)
- **ChromaDB:** 1 TB SSD (vector storage)
- **Object Storage:** 5 TB (documents, exports) - S3/GCS
- **Redis Cache:** 16 GB RAM

#### Network
- **CDN:** CloudFlare or AWS CloudFront
- **DNS:** Managed DNS with SSL/TLS
- **Bandwidth:** 10 TB/month estimated

#### Third-Party Services
- **Email:** SendGrid (up to 100K emails/month)
- **Monitoring:** Datadog or New Relic
- **Error Tracking:** Sentry
- **Analytics:** Mixpanel or Amplitude

### Estimated Monthly Cost (AWS)

| Service | Configuration | Est. Cost |
|---------|--------------|-----------|
| EC2 (App Servers) | 3x t3.xlarge | $220 |
| RDS PostgreSQL | db.r5.xlarge | $420 |
| ElastiCache Redis | cache.r5.large | $150 |
| S3 Storage | 5 TB | $115 |
| EBS (DB/Vector) | 1.5 TB SSD | $150 |
| ALB | Standard | $30 |
| CloudFront | 10 TB transfer | $850 |
| SendGrid | 100K emails | $90 |
| Monitoring | Datadog | $100 |
| **Total** | | **~$2,125/month** |

*Note: Costs scale with usage. Kubernetes auto-scaling can optimize costs.*

---

## Testing Strategy

### Test Pyramid

```
              ┌────────┐
             │  E2E   │  (10% of tests)
            ├──────────┤
           │ Integration│  (30% of tests)
          ├─────────────┤
         │     Unit      │  (60% of tests)
        └───────────────┘
```

### Test Types by Phase

| Phase | Unit | Integration | E2E | Load | Security |
|-------|------|-------------|-----|------|----------|
| V2.1  | ✓✓✓  | ✓✓          | ✓   | -    | ✓✓       |
| V2.2  | ✓✓✓  | ✓✓✓         | ✓   | -    | ✓✓       |
| V2.3  | ✓✓✓  | ✓✓          | ✓   | -    | ✓✓✓      |
| V2.4  | ✓✓✓  | ✓✓✓         | ✓   | ✓    | ✓        |
| V2.5  | ✓✓✓  | ✓✓✓         | ✓✓  | ✓    | ✓        |
| V2.6  | ✓✓✓  | ✓✓          | ✓✓  | ✓    | ✓✓       |
| V2.7  | ✓✓   | ✓✓          | ✓   | -    | ✓        |
| V2.8  | ✓✓   | ✓✓✓         | ✓   | -    | ✓        |
| V2.9  | ✓✓✓  | ✓✓✓         | ✓✓✓ | ✓✓   | ✓✓✓      |
| V3.0  | ✓✓✓  | ✓✓✓         | ✓✓✓ | ✓✓✓  | ✓✓✓      |

### CI/CD Pipeline

```
┌─────────────┐
│ Git Push    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Lint & Type │  ← Black, MyPy, ESLint
│ Check       │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Unit Tests  │  ← pytest, Jest
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Integration │  ← pytest with fixtures
│ Tests       │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Build       │  ← Docker image
│ Artifacts   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Deploy to   │  ← Staging environment
│ Staging     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ E2E Tests   │  ← Playwright/Cypress
│ (Staging)   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Security    │  ← OWASP ZAP, Snyk
│ Scan        │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Manual      │  ← QA approval
│ Approval    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Deploy to   │  ← Blue/green deployment
│ Production  │
└─────────────┘
```

### Test Coverage Requirements

- **Unit Tests:** 80%+ coverage for all business logic
- **Integration Tests:** All API endpoints, database operations
- **E2E Tests:** Critical user flows (signup → roadmap → export)
- **Load Tests:** 1000+ concurrent users, 10,000+ requests/min
- **Security Tests:** OWASP Top 10, dependency vulnerabilities

---

## Risk Management

### Critical Risks

| Risk | Probability | Impact | Mitigation Strategy | Owner |
|------|-------------|--------|---------------------|-------|
| OAuth security breach | Low | Critical | Security audit, penetration testing, bug bounty | Security Team |
| Data loss (vector DB) | Low | Critical | Automated backups, replication, disaster recovery | DevOps |
| API quota exhaustion | Medium | High | Caching, rate limiting, fallback models | Backend Team |
| Poor LLM quality | Medium | High | A/B testing, human review, model versioning | AI Team |
| GDPR violation | Low | Critical | Privacy audit, data minimization, user consent | Legal/Compliance |
| Performance degradation | Medium | Medium | Load testing, monitoring, auto-scaling | DevOps |
| Third-party API failure | High | Medium | Circuit breakers, graceful degradation, fallbacks | Backend Team |

### Risk Mitigation by Phase

**Phase 1 (V2.1-2.4): Real Data Sources**
- **Risk:** OAuth vulnerabilities
- **Mitigation:** PKCE flow, security audit, token encryption

**Phase 2 (V2.5-2.6): Persistent Memory**
- **Risk:** Data corruption, privacy violations
- **Mitigation:** Backups, anonymization, audit logs

**Phase 3 (V2.7-3.0): Enhanced Output & UI**
- **Risk:** XSS, CSRF, SQL injection
- **Mitigation:** Input validation, CSRF tokens, parameterized queries

---

## Success Metrics

### Product Metrics

| Metric | V2.0 Baseline | V3.0 Target | Measurement |
|--------|---------------|-------------|-------------|
| User Engagement | N/A (demo) | 70%+ weekly active | Analytics |
| Roadmap Quality | Manual review | 4.5/5 rating | User feedback |
| Time to Roadmap | 60 sec | < 30 sec | Performance monitoring |
| Action Completion | N/A | 60%+ of 30-day items | Progress tracking |
| User Retention | N/A (single use) | 40%+ at 90 days | Cohort analysis |

### Technical Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| API Response Time | p95 < 500ms | APM (Datadog) |
| Uptime | 99.9% | Monitoring |
| Error Rate | < 0.1% | Error tracking (Sentry) |
| Test Coverage | 80%+ | Coverage reports |
| Security Score | A+ | Security scans |

### Business Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| Customer Acquisition Cost | < $50 | Marketing analytics |
| Monthly Recurring Revenue | $10K+ by month 6 | Billing system |
| Customer Lifetime Value | > $200 | Cohort analysis |
| Churn Rate | < 5% monthly | User analytics |
| Net Promoter Score | > 50 | User surveys |

---

## Appendix

### Technology Stack Summary

**Backend:**
- Python 3.11+
- FastAPI (web framework)
- SQLAlchemy (ORM)
- PostgreSQL (relational DB)
- ChromaDB (vector DB)
- Redis (caching)
- Gemini AI (LLM)

**Frontend:**
- React 18
- TypeScript
- Tailwind CSS
- React Query (data fetching)
- React Router (routing)

**Infrastructure:**
- Docker (containerization)
- Kubernetes (orchestration)
- AWS/GCP (cloud provider)
- Terraform (IaC)
- GitHub Actions (CI/CD)

**Third-Party Services:**
- LinkedIn API (profile data)
- Google Calendar API
- Microsoft Graph API
- SendGrid (email)
- Sentry (error tracking)
- Datadog (monitoring)

### Development Timeline Summary

**Team:** Claude (AI developer) + Business Analyst
**Working Hours:** 2 hours per day
**Total Development Effort:** 109-172 hours
**Calendar Timeline:** 56-88 days (8-12 weeks)
**Realistic Estimate with Buffers:** **3 months (12 weeks)**

**Phase Breakdown:**
- Phase 1 (Real Data Sources): 43-69 hours → 5-7 weeks
- Phase 2 (Persistent Memory): 16-25 hours → 2 weeks
- Phase 3 (Enhanced Output & UI): 50-78 hours → 5-8 weeks

**External Dependencies:** Add 1-2 weeks for API approvals (LinkedIn, OAuth providers)

### Reference Links

- [Original V1.0 Capstone](https://www.kaggle.com/competitions/agents-intensive-capstone-project/writeups/coach-agent)
- [Current V2.0 Notebook](https://www.kaggle.com/code/lisadorenfest/coaching-agent-2-0)
- [Gemini API Documentation](https://ai.google.dev/)
- [LinkedIn API Documentation](https://docs.microsoft.com/en-us/linkedin/)
- [Google Calendar API](https://developers.google.com/calendar)
- [ChromaDB Documentation](https://docs.trychroma.com/)

### Glossary

- **RAG:** Retrieval Augmented Generation - enhancing LLM responses with retrieved context
- **OAuth:** Open Authorization standard for secure API access
- **HITL:** Human-in-the-Loop - requiring human confirmation for critical decisions
- **LLM:** Large Language Model - AI model for text generation (e.g., Gemini)
- **E2E:** End-to-End testing - testing complete user workflows
- **GDPR:** General Data Protection Regulation - EU privacy law
- **WCAG:** Web Content Accessibility Guidelines
- **JWT:** JSON Web Token - authentication token format
- **PKCE:** Proof Key for Code Exchange - secure OAuth flow
- **SLA:** Service Level Agreement - uptime/performance guarantees

---

**Document Version:** 1.1
**Last Updated:** December 21, 2025
**Next Review:** After V2.3 completion

---

## Change Log

| Version | Date | Changes | Author |
|---------|------|---------|--------|
| 1.0 | 2025-12-21 | Initial plan created | Claude |
| 1.1 | 2025-12-21 | Updated with revised timelines based on team velocity (Claude + BA, 2hrs/day). Reduced from 6-8 months to 3 months based on historical performance (V1.0: 10hrs, V2.0: 4hrs). Added detailed hour breakdowns per drop. | Claude |

---

*This plan is a living document and should be updated as requirements evolve and lessons are learned during implementation.*
