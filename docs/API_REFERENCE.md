# MYSTERYVERSE – MysteryService API Reference

## Overview

`MysteryService` is the central integration class of MYSTERYVERSE.

It connects the mystery generation, evidence, investigation, character, story, and solution engines.

## 1. Initialize the Service

```python
from core.mystery_service import MysteryService

service = MysteryService()
```

## 2. Available Methods

| Method | Purpose |
|---|---|
| `create_case()` | Generate and register a mystery case |
| `create_dynamic_case()` | Generate a dynamic mystery case |
| `get_case(case_id)` | Retrieve a registered case |
| `analyze_case_evidence(case_id)` | Analyze the case evidence |
| `generate_story(case_id)` | Generate a story for a case |
| `generate_characters(case_id)` | Generate character information |
| `start_investigation(case_id)` | Start an investigation |
| `collect_evidence(case_id, evidence)` | Add evidence to an investigation |
| `verify_solution(case_id, collected_evidence, accused_suspect=None)` | Verify an investigation solution |
| `get_investigation_progress(case_id)` | Retrieve investigation progress |

## 3. Example Usage

```python
from core.mystery_service import MysteryService

service = MysteryService()

# Create a mystery case
case = service.create_case()

print(case.title)
print(case.suspects)

# Generate story
story = service.generate_story(case.case_id)

# Start investigation
service.start_investigation(case.case_id)

# Collect evidence
for evidence in case.evidence:
    service.collect_evidence(
        case.case_id,
        evidence
    )

# Check investigation progress
progress = service.get_investigation_progress(
    case.case_id
)

print(progress)
```

## 4. Solution Verification

```python
result = service.verify_solution(
    case.case_id,
    case.evidence,
    accused_suspect=case.culprit
)

print(result)
```

## 5. Framework Integration

The core engine is Python-based. Developers can build their own application interface using compatible Python frameworks.

The included Streamlit application is a demonstration interface.

Framework integration may require additional development.

## Important

This API reference documents the methods exposed by `MysteryService`. Individual engine classes may provide additional methods.


