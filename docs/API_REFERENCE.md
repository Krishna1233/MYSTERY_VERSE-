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


---

# DynamicCaseGenerator API Reference

## Overview

`DynamicCaseGenerator` generates mystery cases using predefined mystery blueprints.

It uses the `MysteryCase` model and `ValidationEngine` to validate generated cases.

## 1. Import and Initialize

```python
from core.dynamic_case_generator import DynamicCaseGenerator

generator = DynamicCaseGenerator()
```

Optional reproducible random seed:

```python
generator = DynamicCaseGenerator(seed=42)
```

Using the same seed with unchanged blueprints and generation sequence allows reproducible selections.

## 2. Available Methods

| Method | Description |
|---|---|
| `generate_case()` | Generates one mystery case |
| `validate_blueprint(blueprint)` | Validates one blueprint |
| `validate_all_blueprints()` | Validates all loaded blueprints |
| `validate_case(case)` | Validates a generated MysteryCase |
| `generate_multiple_cases(count=5)` | Generates multiple cases |
| `get_blueprint_count()` | Returns the number of available blueprints |
| `get_mystery_types()` | Returns available mystery case types |

## 3. Generate a Mystery Case

```python
case = generator.generate_case()

print(case.case_id)
print(case.title)
print(case.description)
print(case.location)
print(case.suspects)
print(case.evidence)
print(case.solution)
print(case.culprit)
print(case.difficulty)
```

## 4. Generate Multiple Cases

```python
cases = generator.generate_multiple_cases(count=3)

for case in cases:
    print(case.title)
```

The count must be an integer between 1 and 100.

## 5. View Available Mystery Types

```python
mystery_types = generator.get_mystery_types()

print(mystery_types)
```

## 6. Check Blueprint Count

```python
total = generator.get_blueprint_count()

print("Available Blueprints:", total)
```

## 7. Validate a Blueprint

```python
result = generator.validate_blueprint(blueprint)
```

Returns `True` when validation succeeds. Invalid blueprints raise a `ValueError`.

## 8. Important Notes

- Mystery blueprints are loaded from `core.mystery_data`.
- Blueprints are deep-copied when the generator is initialized.
- Each generated case receives a unique UUID-based case ID.
- The default difficulty is `Medium` when a blueprint does not specify difficulty.
- At least two suspects and two evidence items are required by the generated-case validation.


---

# ValidationEngine API Reference

## Overview

`ValidationEngine` validates mystery blueprints before they are used by the Dynamic Case Generator.

It checks required fields, text values, suspects, culprit, and evidence.

## 1. Initialize

```python
from core.validation_engine import ValidationEngine

validator = ValidationEngine()
```

## 2. Required Blueprint Fields

Every blueprint must contain:

- `case_type`
- `location`
- `incident`
- `suspects`
- `culprit`
- `evidence`
- `solution`

## 3. Validate a Single Blueprint

```python
result = validator.validate_blueprint(blueprint)

print(result["valid"])
print(result["errors"])
```

Returns a dictionary containing:

- `valid`: Boolean validation result.
- `errors`: List of validation errors.

## 4. Validate Multiple Blueprints

```python
result = validator.validate_blueprints(blueprints)

print(result["total"])
print(result["valid_count"])
print(result["invalid_count"])
print(result["results"])
```

The result includes:

- Total blueprint count
- Valid blueprint count
- Invalid blueprint count
- Individual validation results with their indexes

## 5. Validation Rules

The engine checks:

1. Blueprint must be a dictionary.
2. All required fields must exist.
3. Text fields must be non-empty strings.
4. Suspects must be a non-empty list of non-empty strings.
5. Culprit must be included in the suspects list.
6. Evidence must be a non-empty list of non-empty strings.

## 6. Error Handling

Invalid blueprints return validation errors instead of being accepted.

Example:

```python
if result["valid"]:
    print("Blueprint is valid.")
else:
    print("Validation errors:", result["errors"])
```

## 7. Important Notes

- `validate_blueprint()` validates one blueprint.
- `validate_blueprints()` validates a list of blueprints.
- The engine checks the required fields defined in `REQUIRED_FIELDS`.
- Additional optional fields are not rejected by this validator.


## MysteryEngine API Reference

### Overview

`MysteryEngine` is the core case management component of MYSTERYVERSE. It manages mystery case registration, validation, retrieval, removal, and case summaries.

### Import

```python
from core.mystery_engine import MysteryEngine, MysteryCase
```

### Initialize

```python
engine = MysteryEngine()
```

### MysteryCase Model

Create a mystery case using:

```python
case = MysteryCase(
    case_id="CASE-001",
    title="The Missing Artifact",
    description="A valuable artifact has disappeared.",
    location="Forgotten Museum",
    suspects=["Curator", "Security Officer"],
    evidence=["Broken Lock", "Footprints"],
    solution="The Curator stole the artifact.",
    culprit="Curator",
    difficulty="Medium"
)
```

### Available Methods

| Method | Description |
|---|---|
| `register_case(mystery_case)` | Validates and registers a case |
| `validate_case(mystery_case)` | Validates a MysteryCase object |
| `get_case(case_id)` | Retrieves a case by ID |
| `list_cases()` | Returns all registered cases as dictionaries |
| `remove_case(case_id)` | Removes a case |
| `get_case_count()` | Returns total registered cases |
| `case_exists(case_id)` | Checks whether a case exists |
| `clear_cases()` | Removes all registered cases |
| `get_case_summary(case_id)` | Returns a summary of a case |

### Register a Case

```python
engine.register_case(case)
```

Returns `True` when registration succeeds.

Raises:
- `TypeError` if the supplied object is not a `MysteryCase`.
- `ValueError` if validation fails or the case ID already exists.

### Retrieve a Case

```python
case_data = engine.get_case("CASE-001")
```

Returns a deep copy of the case, or `None` if it does not exist.

### List All Cases

```python
all_cases = engine.list_cases()
```

Returns a list of dictionaries containing case information.

### Get Case Summary

```python
summary = engine.get_case_summary("CASE-001")
```

Returns case information including total suspects, total evidence, solution availability, culprit availability, and difficulty.

Returns `None` if the case does not exist.

### Validation Rules

- Case ID, title, description, and location must be non-empty strings.
- Suspects and evidence must be lists.
- At least one suspect and one evidence item are required.
- Every suspect and evidence item must be a non-empty string.
- Solution and culprit may be `None`; if provided, they must be non-empty strings.
- A provided culprit must be included in the suspects list.
- Difficulty must be a non-empty string.

### Important Notes

- Case data is stored in memory.
- Registered cases are stored as deep copies.
- Retrieved cases are also returned as deep copies.
- Data is not automatically saved to a database or permanent storage.
- `clear_cases()` permanently clears all cases held by the current engine instance.

## EvidenceEngine API Reference

### Overview

`EvidenceEngine` analyzes evidence descriptions, extracts relevant keywords, removes duplicate descriptions, and identifies possible connections between evidence items.

### Import

```python
from core.evidence_engine import EvidenceEngine
```

### Initialize

```python
engine = EvidenceEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `analyze_evidence(evidence)` | Analyzes evidence and identifies keyword connections |
| `_extract_keywords(text)` | Internal helper that extracts keywords from text |

### Analyze Evidence

```python
evidence = [
    "Footprints near the museum entrance",
    "Footprints found near the broken window",
    "A missing security key"
]

result = engine.analyze_evidence(evidence)
```

### Return Structure

The method returns a dictionary containing:

- `evidence_count`: Number of valid, unique evidence descriptions analyzed.
- `findings`: List of evidence findings, including evidence ID, description, and extracted keywords.
- `connections`: List of evidence pairs sharing one or more keywords.

### Example Output Structure

```python
{
    "evidence_count": 3,
    "findings": [
        {
            "evidence_id": "E001",
            "description": "Footprints near the museum entrance",
            "keywords": ["footprints", "museum", "entrance"]
        }
    ],
    "connections": [
        {
            "evidence_1": "E001",
            "evidence_2": "E002",
            "common_keywords": ["footprints"]
        }
    ]
}
```

The example illustrates the output structure; actual keyword results depend on the supplied descriptions.

### Supported Evidence Formats

Evidence can be supplied as strings:

```python
["Broken Lock", "Footprints near the entrance"]
```

Or dictionaries containing a `description` field:

```python
[
    {"description": "Broken Lock"},
    {"description": "Footprints near the entrance"}
]
```

### Analysis Rules

- Text is converted to lowercase for keyword extraction.
- Common English stop words are excluded.
- Keywords with fewer than three characters are excluded.
- Duplicate descriptions are ignored, case-insensitively.
- Connections are created when two findings share at least one keyword.
- Empty evidence produces an empty result.

### Important Notes

- This engine uses rule-based keyword matching, not artificial intelligence or forensic verification.
- A keyword connection indicates textual similarity, not proof that two pieces of evidence are related.
- `_extract_keywords()` is an internal helper method.
- `_analysis_history` is initialized but is not currently used by the implementation.
- The engine does not permanently store evidence or analysis results.

