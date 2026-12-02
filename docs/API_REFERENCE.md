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

## SuspectEngine API Reference

### Overview

`SuspectEngine` manages suspects associated with individual mystery cases. It supports suspect validation, analysis, registration, retrieval, searching, and removal.

### Import

```python
from core.suspect_engine import SuspectEngine
```

### Initialize

```python
engine = SuspectEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(characters)` | Validates a list or tuple of suspect dictionaries |
| `analyze_suspects(characters, culprit)` | Analyzes suspects and identifies the supplied culprit |
| `register_suspect(case_id, suspect)` | Registers a suspect under a case ID |
| `get_suspects(case_id)` | Retrieves all suspects for a case |
| `get_suspect(case_id, name)` | Retrieves a suspect by name |
| `search_suspects(case_id, keyword)` | Searches suspect information |
| `remove_suspect(case_id, name)` | Removes a suspect |
| `get_suspect_count(case_id)` | Returns the suspect count for a case |
| `clear_suspects(case_id)` | Removes all suspects registered under a case ID |

### Validate Suspects

```python
characters = [
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    },
    {
        "name": "Security Officer",
        "possible_motive": "Unknown"
    }
]

result = engine.validate_suspects(characters)
```

Returns a dictionary containing:
- `valid`: Boolean validation result.
- `message`: Validation status or error description.

### Analyze Suspects

```python
results = engine.analyze_suspects(
    characters,
    culprit="Curator"
)
```

Each result contains:
- `name`
- `possible_motive`
- `investigation_priority`
- `is_culprit`

The supplied culprit receives `High` investigation priority; other suspects receive `Normal`.

### Register a Suspect

```python
engine.register_suspect(
    "CASE-001",
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    }
)
```

Returns `True` when successful.

Raises:
- `ValueError` for an invalid case ID, missing name, or duplicate suspect.
- `TypeError` when the suspect is not a dictionary.

### Retrieve and Search

```python
all_suspects = engine.get_suspects("CASE-001")

suspect = engine.get_suspect(
    "CASE-001",
    "Curator"
)

matches = engine.search_suspects(
    "CASE-001",
    "financial"
)
```

Retrieval methods return copies of the stored suspect dictionaries. A missing suspect returns `None`; an empty search returns an empty list.

### Remove and Clear

```python
engine.remove_suspect("CASE-001", "Curator")

engine.clear_suspects("CASE-001")
```

Both methods return `True` when the requested removal succeeds and `False` when the case or suspect is not found.

### Important Notes

- Suspects are stored in memory, grouped by case ID.
- Duplicate suspect names are prevented within the same case, without case sensitivity.
- Suspect analysis is rule-based and compares names with the supplied culprit.
- The engine does not


## CharacterEngine API Reference

### Overview

`CharacterEngine` generates fictional character profiles for mystery investigations. It assigns randomized personalities, possible motives, and background descriptions to supplied suspects.

### Import

```python
from core.character_engine import CharacterEngine
```

### Initialize

```python
engine = CharacterEngine()
```

An optional seed can be supplied for reproducible random selections:

```python
engine = CharacterEngine(seed=42)
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(suspects)` | Validates a list or tuple of suspect names |
| `generate_characters(suspects)` | Generates profiles for multiple suspects |
| `generate_character(name)` | Generates one character profile |
| `validate_character(character)` | Validates a generated character dictionary |
| `get_character_profile(character)` | Returns a validated character profile |
| `get_personalities()` | Returns the available personality options |
| `get_motives()` | Returns the available motive options |

### Generate Multiple Characters

```python
suspects = [
    "Curator",
    "Security Officer",
    "Researcher"
]

characters = engine.generate_characters(suspects)
```

Each generated character contains:

- `name`: Suspect name.
- `personality`: Randomly selected personality.
- `possible_motive`: Randomly selected possible motive.
- `background`: Generated background description.

### Generate One Character

```python
character = engine.generate_character("Curator")
```

Returns a character dictionary with the same four fields.

### Validate a Character

```python
result = engine.validate_character(character)
```

Returns a dictionary containing `valid` and `message`.

### Get Character Profile

```python
profile = engine.get_character_profile(character)
```

Validates the character and returns its profile fields. Raises `ValueError` if validation fails.

### Available Personalities and Motives

```python
personalities = engine.get_personalities()

motives = engine.get_motives()
```

The current personality options are:

- Secretive
- Honest
- Manipulative
- Nervous
- Intelligent
- Ambitious

The current motive options are:

- Personal revenge
- Financial benefit
- Hidden secrets
- Jealousy
- Personal protection
- Unknown reasons

### Validation Rules

- Suspects must be supplied as a list or tuple.
- At least one suspect is required.
- Every suspect name must be a non-empty string.
- Character profiles must contain non-empty string values for all four required fields.

### Important Notes

- Personality and motive selection uses Python's random number generator.
- A fixed seed can make random selections reproducible when the same operations are performed in the same sequence.
- Generated motives and personalities are fictional story elements, not factual assessments of real people.
- The engine does not store generated characters permanently.
- The background description currently uses a fixed template.

## TimelineEngine API Reference

### Overview

`TimelineEngine` manages events associated with a mystery investigation. It supports event registration, chronological ordering, person-based filtering, keyword searching, event removal, and timeline summaries.

### Import

```python
from core.timeline_engine import TimelineEngine
```

### Initialize

```python
engine = TimelineEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `add_event(event_id, time, description, person=None)` | Adds an event to the timeline |
| `get_timeline()` | Returns all events in sorted order |
| `find_person_events(person)` | Finds events associated with a person |
| `find_event(event_id)` | Retrieves an event by ID |
| `search_events(keyword)` | Searches event descriptions and person names |
| `remove_event(event_id)` | Removes an event |
| `get_event_count()` | Returns the total number of events |
| `get_timeline_summary()` | Returns an overview of the timeline |
| `clear_timeline()` | Removes all timeline events |

### Add an Event

```python
engine.add_event(
    event_id="EVT-001",
    time="2026-12-01T10:30:00",
    description="The museum security alarm was triggered.",
    person="Security Officer"
)
```

The method returns a copy of the registered event.

Each event contains:

- `event_id`: Unique event identifier within the timeline.
- `time`: Event time.
- `description`: Event description.
- `person`: Associated person, or `None`.

### Supported Time Formats

The engine accepts:

- Strings
- Integers
- Floating-point numbers
- Python `datetime` objects

ISO-formatted date/time strings are interpreted as dates for sorting. Other strings are sorted alphabetically after date-like values.

### Retrieve the Timeline

```python
timeline = engine.get_timeline()
```

Returns a sorted list of event dictionaries.

### Find Events by Person

```python
events = engine.find_person_events("Security Officer")
```

Returns events whose `person` value exactly matches the supplied name.

### Find and Search Events

```python
event = engine.find_event("EVT-001")

matches = engine.search_events("security")
```

`find_event()` returns an event or `None`.

`search_events()` returns events whose descriptions or person values contain the supplied keyword, without case sensitivity.

### Remove Events

```python
engine.remove_event("EVT-001")
```

Returns `True` if the event is removed; otherwise returns `False`.

### Get Timeline Summary

```python
summary = engine.get_timeline_summary()
```

Returns:

- `total_events`: Number of events.
- `people_involved`: Sorted list of associated people.
- `first_event`: Earliest sorted event, or `None`.
- `last_event`: Latest sorted event, or `None`.

### Clear Timeline

```python
engine.clear_timeline()
```

Removes all events and returns `True`.

### Validation Rules

- Event ID must not be empty.
- Time must be a string, integer, float, or `datetime`.
- String time values must not be empty.
- Description must be a non-empty string.
- Person must be a string or `None`.
- Duplicate event IDs are rejected.

### Important Notes

- Events are stored in memory.
- Returned event dictionaries are deep copies.
- Timeline sorting does not modify the original event storage order.
- Each `TimelineEngine` instance maintains its own independent event list.
- Events are not automatically linked to a case ID or saved to permanent storage.


## StoryEngine API Reference

### Overview

`StoryEngine` generates mystery narratives and manages interactive story sessions. It supports chapter generation, player decisions, story endings, character dialogue, plot twists, and story history.

### Import

```python
from core.story_engine import StoryEngine
```

### Initialize

```python
engine = StoryEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `validate_case(case)` | Validates mystery case data |
| `generate_story(case)` | Generates a basic mystery story |
| `generate_chapters(case)` | Generates story chapters |
| `start_interactive_story(case_id, case)` | Starts an interactive story session |
| `get_available_choices(case_id)` | Returns choices for the current stage |
| `make_choice(case_id, choice_id)` | Records a player decision |
| `complete_story(case_id, ending)` | Completes a story with an ending |
| `get_story_ending(case_id)` | Retrieves a completed story ending |
| `get_character_dialogue(case, character_name)` | Retrieves configured character dialogue |
| `trigger_plot_twist(case_id, twist_id)` | Triggers a configured plot twist |
| `get_decision_history(case_id)` | Returns player decision history |
| `get_interactive_status(case_id)` | Returns current interactive session status |
| `get_story_summary(story)` | Generates a story summary |
| `get_story(case_id)` | Retrieves stored story history |
| `get_story_count()` | Returns the number of stored stories |
| `remove_story(case_id)` | Removes a stored story |
| `clear_story_history()` | Clears stored story history |
| `remove_interactive_story(case_id)` | Removes an interactive session |
| `clear_interactive_stories()` | Clears all interactive sessions |

### Generate a Story

```python
case = {
    "case_id": "CASE-001",
    "title": "The Missing Artifact",
    "description": "A valuable artifact has disappeared.",
    "location": "Forgotten Museum",
    "suspects": ["Curator", "Security Officer"],
    "evidence": ["Broken Lock", "Footprints"]
}

story = engine.generate_story(case)
```

The generated story contains:

- `title`
- `opening`
- `suspect_introduction`
- `evidence_discovery`
- `closing`

### Generate Chapters

```python
chapters = engine.generate_chapters(case)
```

Returns a list of numbered chapters covering the incident, suspects, evidence discoveries, and continuing investigation.

### Start an Interactive Story

```python
status = engine.start_interactive_story(
    "CASE-001",
    case
)
```

Creates an interactive session with an opening stage, decision history, completion status, and available choices.

### Get Available Choices

```python
choices = engine.get_available_choices("CASE-001")
```

Returns configured choices from `case["story_choices"]` when available for the current stage; otherwise, it uses the built-in default choices.

### Record a Player Decision

```python
result = engine.make_choice(
    "CASE-001",
    "inspect_scene"
)
```

Returns a dictionary containing:

- `success`
- `message`
- `decision`


## LogicEngine

**Module:** `core/logic_engine.py`

The `LogicEngine` provides text-based comparison, keyword analysis, evidence-to-suspect matching, and basic connection reporting.

It uses normalized text, regular expressions, keyword frequency, and sequence similarity. It does not perform AI reasoning, forensic verification, or determine guilt.

### Import

```python
from core.logic_engine import LogicEngine
```

### Initialization

```python
logic = LogicEngine()
```

### Methods

#### 1. `analyze_connections(evidence, suspects)`

Finds evidence descriptions that explicitly mention suspect names.

**Parameters:**
- `evidence` — List or tuple of evidence items. Dictionary items may contain a `description` field.
- `suspects` — List or tuple of suspect names.

**Returns:**

```python
{
    "total_connections": 1,
    "connections": [
        {
            "suspect": "Alex",
            "evidence": "Alex was seen near the museum.",
            "connection": "Name mentioned in evidence"
        }
    ]
}
```

Raises `ValueError` if evidence or suspects is not a list or tuple.

#### 2. `compare_statements(statement_one, statement_two)`

Compares two statements using normalized text and `SequenceMatcher`.

**Parameters:**
- `statement_one` — First string.
- `statement_two` — Second string.

**Returns:**

```python
{
    "consistent": False,
    "similarity": 0.75,
    "message": "Statements differ and need investigation."
}
```

Similarity is a text similarity ratio, not a measure of truth or factual consistency. Identical normalized statements return `consistent: True`.

#### 3. `find_common_keywords(text_one, text_two)`

Finds words shared by two text strings.

**Returns:** A sorted list of common keywords.

```python
["museum", "night"]
```

Raises `ValueError` if either input is not a string.

#### 4. `analyze_keyword_frequency(evidence)`

Counts normalized words across evidence items.

Dictionary evidence uses its `description` field.

**Returns:**

```python
{
    "total_words": 8,
    "unique_words": 5,
    "frequency": {
        "museum": 3,
        "night": 2
    }
}
```

Raises `ValueError` if evidence is not a list or tuple.

#### 5. `find_statement_differences(statement_one, statement_two)`

Compares the unique word sets of two statements.

**Returns:**

```python
{
    "common_words": ["at", "museum"],
    "only_in_first": ["night"],
    "only_in_second": ["morning"]
}
```

This identifies vocabulary differences, not necessarily factual contradictions.

#### 6. `match_evidence_to_suspect(evidence, suspect_name)`

Returns evidence items whose normalized descriptions explicitly mention the supplied suspect name.

**Parameters:**
- `evidence` — List or tuple of evidence items.
- `suspect_name` — Suspect name as a string.

**Returns:** A list containing matching original evidence items.

Raises `ValueError` for invalid input types.

#### 7. `generate_logic_report(evidence, suspects)`

Combines connection analysis and keyword frequency into one report.

**Returns:**

```python
{
    "total_evidence": 2,
    "total_suspects": 2,
    "total_connections": 1,
    "connections": [],
    "keyword_analysis": {
        "total_words": 10,
        "unique_words": 7,
        "frequency": {}
    }
}
```

### Usage Example

```python
evidence = [
    "Alex was seen near the museum.",
    "A broken window was discovered at night."
]

suspects = ["Alex", "Jordan"]

logic = LogicEngine()

connections = logic.analyze_connections(
    evidence,
    suspects
)

report = logic.generate_logic_report(
    evidence,
    suspects
)

print(connections)
print(report)
```

### Important Notes

- Text normalization converts text to lowercase and retains ASCII letters and numbers.
- Punctuation is removed during normalization.
- Name matching is based on explicit text mentions.
- Similarity scores do not establish whether statements are true.
- Word differences do not automatically establish contradictions.
- Keyword frequency is a basic counting operation.
- The engine does not independently identify a culprit or prove criminal responsibility.
- This engine does not maintain persistent storage or a case history.

## DecisionEngine

**Module:** `core/decision_engine.py`

The `DecisionEngine` records player decisions, maintains decision history, supports undo and removal operations, and generates basic decision statistics.

### Import

```python
from core.decision_engine import DecisionEngine
```

### Initialization

```python
decision_engine = DecisionEngine()
```

### Methods

#### 1. `record_decision(case_id, decision_id, choice)`

Records a decision for a specific case.

**Returns:** `True` when successfully recorded, otherwise `False`.

Each record contains:
- `decision_id`
- `choice`
- `timestamp` (UTC ISO 8601 string)

#### 2. `record_player_choice(case_id, decision_id, choice, available_choices)`

Validates a player choice against a list of available choices before recording it.

**Returns:**

```python
{
    "success": True,
    "message": "Player choice recorded.",
    "decision_id": "D001",
    "choice": "Inspect the library"
}
```

Returns a failure dictionary if the available choices are invalid, the selected choice is unavailable, or recording fails.

#### 3. `get_decisions(case_id)`

Returns a deep copy of all recorded decisions for the case.

#### 4. `get_decision_count(case_id)`

Returns the number of recorded decisions for the case.

#### 5. `get_last_decision(case_id)`

Returns a deep copy of the most recent decision, or `None` if no decisions exist.

#### 6. `find_decision(case_id, decision_id)`

Finds a decision by its ID.

Returns a deep copy of the matching decision or `None`.

#### 7. `get_choice_history(case_id)`

Returns a list of recorded player choices in chronological recording order.

#### 8. `get_decision_statistics(case_id)`

Returns basic statistics:

```python
{
    "case_id": "CASE001",
    "total_decisions": 3,
    "unique_decisions": 3,
    "choice_counts": {
        "Inspect the library": 2,
        "Interview the guard": 1
    }
}
```

`unique_decisions` counts distinct decision IDs. `choice_counts` groups choices using their string representation.

#### 9. `undo_last_decision(case_id)`

Removes and returns the most recently recorded decision.

Returns `None` if no decision exists.

#### 10. `remove_decision(case_id, decision_id)`

Removes a specific decision.

Returns `True` if removed, otherwise `False`.

#### 11. `clear_decisions(case_id)`

Deletes all decision history for one case.

Returns `True` if the case had a recorded history, otherwise `False`.

#### 12. `clear_all_decisions()`

Deletes decision history for every case.

Returns `True`.

#### 13. `has_decisions(case_id)`

Returns `True` if the case has at least one recorded decision, otherwise `False`.

#### 14. `get_total_decisions()`

Returns the total number of recorded decisions across all cases.

### Usage Example

```python
engine = DecisionEngine()

engine.record_decision(
    "CASE001",
    "D001",
    "Inspect the library"
)

engine.record_player_choice(
    "CASE001",
    "D002",
    "Interview the guard",
    [
        "Inspect the library",
        "Interview the guard"
    ]
)

history = engine.get_decisions("CASE001")

statistics = engine.get_decision_statistics(
    "CASE001"
)

print(history)
print(statistics)
```

### Important Notes

- All decision history is stored in memory.
- Data is lost when the engine instance is destroyed.
- Timestamps are generated in UTC.
- Returned decision records are deep copies.
- Undo and removal operations modify the stored history.
- Duplicate decision IDs are rejected after the duplicate-ID validation improvement.
- This engine records choices but does not evaluate whether a choice is logically correct.
- This engine does not provide database persistence.


## TwistEngine

**Module:** `core/twist_engine.py`

The `TwistEngine` generates predefined mystery plot twists, records case-specific twist history, and provides methods for searching and managing twists.

### Import

```python
from core.twist_engine import TwistEngine
```

### Initialization

```python
engine = TwistEngine()
```

An optional seed can be provided for reproducible random selection:

```python
engine = TwistEngine(seed=42)
```

### Methods

#### 1. `generate_twist(used_twists=None)`

Randomly selects one available predefined twist.

**Parameters:**
- `used_twists` — Optional list, tuple, or set of previously used twists.

**Returns:** A twist string, or `None` when all predefined twists have been used.

#### 2. `generate_multiple_twists(count=3, used_twists=None)`

Randomly selects multiple unique twists.

**Parameters:**
- `count` — Number of twists requested; must be a positive integer.
- `used_twists` — Optional collection of previously used twists.

**Returns:** A list of selected twist strings. The returned list may contain fewer items than requested if insufficient twists remain.

#### 3. `generate_case_twist(case_id)`

Generates and records one unused twist for a case.

**Returns:**

```python
{
    "twist_id": "TW-001",
    "twist": "A trusted character is hiding an important secret."
}
```

Returns `None` when no unused twists remain.

Raises `ValueError` for an invalid case ID.

#### 4. `get_twist_history(case_id)`

Returns a deep copy of all recorded twists for a case.

#### 5. `get_last_twist(case_id)`

Returns the most recently recorded twist, or `None` if history is empty.

#### 6. `get_twist_count(case_id)`

Returns the number of currently recorded twists for a case.

#### 7. `get_remaining_twist_count(case_id)`

Returns the number of predefined twists not currently recorded for that case.

#### 8. `find_twist(case_id, twist_id)`

Searches for a twist by its ID.

Returns a deep copy of the matching record or `None`.

#### 9. `remove_twist(case_id, twist_id)`

Removes a specific twist record.

Returns `True` if removed, otherwise `False`.

#### 10. `clear_twists(case_id)`

Deletes all recorded twists for one case.

Returns `True` if history existed, otherwise `False`.

#### 11. `clear_all_twists()`

Clears all recorded twist histories.

Returns `True`.

#### 12. `get_available_twists(case_id)`

Returns a list of predefined twists that have not been recorded for the specified case.

### Usage Example

```python
engine = TwistEngine(seed=42)

first_twist = engine.generate_case_twist("CASE001")

second_twist = engine.generate_case_twist("CASE001")

history = engine.get_twist_history("CASE001")

available = engine.get_available_twists("CASE001")

print(first_twist)
print(second_twist)
print(history)
print(available)
```

### Important Notes

- The engine uses six predefined twist templates.
- Twists are randomly selected; they are not generated using AI.
- The current implementation does not analyze case details when selecting a twist.
- Case-specific history is maintained separately for each case ID.
- Twist history is stored in memory and is not permanently persisted.
- Removing a twist makes its template available for selection again.
- Twist IDs use sequential counters after the ID collision improvement.
- Clearing history does not reset the ID counter.
- A generated twist is a fictional plot suggestion, not a factual conclusion about a suspect or incident.

## DifficultyEngine

**Module:** `core/difficulty_engine.py`

The `DifficultyEngine` manages predefined mystery difficulty levels, evaluates basic case complexity, recommends difficulty based on player experience, and provides configuration details.

### Import

```python
from core.difficulty_engine import DifficultyEngine
```

### Initialization

```python
engine = DifficultyEngine()
```

### Available Difficulty Levels

| Level | Clue Visibility | Suspects | Complexity | Hints | Time Limit |
|---|---|---:|---:|---:|---:|
| Easy | High | 2 | 1 | 5 | 0 |
| Medium | Normal | 4 | 2 | 3 | 30 |
| Hard | Low | 6 | 3 | 1 | 20 |
| Expert | Minimal | 8 | 4 | 0 | 15 |

### Methods

#### 1. `get_difficulty(level)`

Returns a deep copy of the configuration for the requested level.

Unknown levels default to the Medium configuration.

#### 2. `list_levels()`

Returns all available difficulty level names.

Example:

```python
["Easy", "Medium", "Hard", "Expert"]
```

#### 3. `calculate_complexity(level)`

Returns the numeric complexity value for a difficulty level.

Unknown levels use the Medium default.

#### 4. `is_valid_level(level)`

Checks whether the supplied level is a valid string matching one of the configured levels.

Returns `True` or `False`.

#### 5. `get_level_details(level)`

Returns the level name and its configuration.

Returns `None` for an invalid level.

#### 6. `assess_case_difficulty(suspects, evidence)`

Estimates case difficulty using the combined number of suspects and evidence items.

**Parameters:**
- `suspects` — List or tuple of suspects.
- `evidence` — List or tuple of evidence items.

**Scoring:**
- Score up to 5: Easy
- Score up to 9: Medium
- Score up to 13: Hard
- Score above 13: Expert

**Returns:**

```python
{
    "level": "Medium",
    "score": 7,
    "suspect_count": 3,
    "evidence_count": 4,
    "configuration": {}
}
```

Raises `ValueError` if either argument is not a list or tuple.

#### 7. `compare_levels(level_one, level_two)`

Compares two valid difficulty levels using their complexity values.

Returns a dictionary containing both levels and a comparison message.

Raises `ValueError` for invalid levels.

#### 8. `get_hint_limit(level)`

Returns the configured number of hints allowed.

Unknown levels use the Medium default.

#### 9. `get_time_limit(level)`

Returns the configured numeric time limit.

Unknown levels use the Medium default.

The implementation does not enforce a timer or specify a time unit. The consuming application must define and enforce the timing behavior.

#### 10. `recommend_level(player_experience)`

Recommends a difficulty based on a non-negative integer experience value.

| Experience | Recommended Level |
|---|---|
| 0–2 | Easy |
| 3–9 | Medium |
| 10–19 | Hard |
| 20 or more | Expert |

Raises `ValueError` for invalid or negative input.

#### 11. `get_difficulty_summary()`

Returns a deep copy of all difficulty configurations.

### Usage Example

```python
engine = DifficultyEngine()

print(engine.list_levels())

configuration = engine.get_difficulty("Hard")

recommendation = engine.recommend_level(5)

assessment = engine.assess_case_difficulty(
    ["Alex", "Jordan"],
    ["Footprints", "Broken glass", "Letter"]
)

print(configuration)
print(recommendation)
print(assessment)
```

### Important Notes

- Difficulty configurations are predefined.
- Case assessment uses only the number of suspects and evidence items.
- It does not analyze actual case complexity or logical difficulty.
- Player experience is a numeric input, not automatically tracked.
- The engine provides hint limits but does not manage hint usage.

-The engine provides time-limit values but does not implement a timer.

-No database or persistent storage is used.

-Configuration results are returned as deep copies to protect the original settings.

## WorldEngine

**Module:** `core/world_engine.py`

The `WorldEngine` creates fictional environments for mystery cases. It supports predefined locations, custom locations, random world generation, weather filtering, and case-specific world history.

### Import

```python
from core.world_engine import WorldEngine
```

### Initialization

```python
engine = WorldEngine()
```

An optional seed can be supplied for reproducible random selection:

```python
engine = WorldEngine(seed=42)
```

### Predefined Environments

The engine includes five predefined locations:

- Abandoned Mansion
- Old Railway Station
- Hidden Laboratory
- Forgotten Museum
- Mountain Guest House

Each environment contains:
- `atmosphere`
- `weather`
- `visibility`

### Methods

#### 1. `generate_world(location)`

Generates an environment for a location.

**Returns:**

```python
{
    "location": "Abandoned Mansion",
    "environment": {
        "atmosphere": "Dark and mysterious",
        "weather": "Stormy",
        "visibility": "Low"
    }
}
```

Unknown locations receive a generic mysterious atmosphere, a randomly selected weather condition, and normal visibility.

Raises `ValueError` if the location is not a valid non-empty string.

#### 2. `list_locations()`

Returns a list of predefined and custom location names.

#### 3. `get_location_profile(location)`

Returns the environment profile for a known location.

Returns `None` if the location is invalid or unknown.

#### 4. `add_location(location, atmosphere, weather, visibility)`

Registers a custom environment.

All four parameters must be non-empty strings.

Returns `True` if added successfully, otherwise `False`.

Duplicate locations are rejected by the improved case-insensitive validation.

#### 5. `remove_location(location)`

Removes a custom location.

Predefined locations cannot be removed.

Returns `True` if removed, otherwise `False`.

#### 6. `generate_random_world()`

Randomly selects a location from the available predefined and custom locations and generates its environment.

Returns `None` if no locations are available.

#### 7. `generate_multiple_worlds(count=3)`

Generates multiple random worlds.

**Parameters:**
- `count` — Positive integer specifying the number of worlds.

Returns a list of generated world dictionaries.

Raises `ValueError` if count is not a positive integer.

#### 8. `register_world(case_id, location)`

Generates and saves a world for a specific case.

Returns a deep copy of the registered world.

Raises `ValueError` for an invalid case ID or location.

Registering another world for the same case replaces its previous world.

#### 9. `get_case_world(case_id)`

Returns a deep copy of the saved world for a case.

Returns `None` if no world is registered.

#### 10. `search_locations(keyword)`

Searches available location names using case-insensitive partial matching.

Returns a list of matching location names.

Returns an empty list for invalid or empty keywords.

#### 11. `find_locations_by_weather(weather)`

Finds locations whose environment has the requested weather condition.

Returns a list of matching location names.

Returns an empty list for invalid input.

#### 12. `remove_case_world(case_id)`

Removes the registered world for a case.

Returns `True` if removed, otherwise `False`.

#### 13. `get_world_count()`

Returns the number of case worlds currently stored in the engine.

#### 14. `clear_world_history()`

Removes all registered case worlds.

Returns `True`.

### Usage Example

```python
engine = WorldEngine(seed=42)

world = engine.generate_world(
    "Forgotten Museum"
)

engine.add_location(
    "Underground Archive",
    "Secretive and silent",
    "Foggy",
    "Low"
)

engine.register_world(
    "CASE001",
    "Underground Archive"
)

case_world = engine.get_case_world(
    "CASE001"
)

matches = engine.search_locations("Museum")

print(world)
print(case_world)
print(matches)
```

### Important Notes

- Environments are fictional and predefined or manually registered.
- Unknown locations receive a generic environment.
- Random weather is selected from a fixed list.
- The engine does not use real-world weather services.
- The engine does not create maps, 3D environments, or physical geography.
- Case world history is stored in memory.
- Custom locations and case history are lost when the engine instance is destroyed.
- Returned environment profiles are deep copies.
- Case history stores one current world per case ID.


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

## SuspectEngine API Reference

### Overview

`SuspectEngine` manages suspects associated with individual mystery cases. It supports suspect validation, analysis, registration, retrieval, searching, and removal.

### Import

```python
from core.suspect_engine import SuspectEngine
```

### Initialize

```python
engine = SuspectEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(characters)` | Validates a list or tuple of suspect dictionaries |
| `analyze_suspects(characters, culprit)` | Analyzes suspects and identifies the supplied culprit |
| `register_suspect(case_id, suspect)` | Registers a suspect under a case ID |
| `get_suspects(case_id)` | Retrieves all suspects for a case |
| `get_suspect(case_id, name)` | Retrieves a suspect by name |
| `search_suspects(case_id, keyword)` | Searches suspect information |
| `remove_suspect(case_id, name)` | Removes a suspect |
| `get_suspect_count(case_id)` | Returns the suspect count for a case |
| `clear_suspects(case_id)` | Removes all suspects registered under a case ID |

### Validate Suspects

```python
characters = [
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    },
    {
        "name": "Security Officer",
        "possible_motive": "Unknown"
    }
]

result = engine.validate_suspects(characters)
```

Returns a dictionary containing:
- `valid`: Boolean validation result.
- `message`: Validation status or error description.

### Analyze Suspects

```python
results = engine.analyze_suspects(
    characters,
    culprit="Curator"
)
```

Each result contains:
- `name`
- `possible_motive`
- `investigation_priority`
- `is_culprit`

The supplied culprit receives `High` investigation priority; other suspects receive `Normal`.

### Register a Suspect

```python
engine.register_suspect(
    "CASE-001",
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    }
)
```

Returns `True` when successful.

Raises:
- `ValueError` for an invalid case ID, missing name, or duplicate suspect.
- `TypeError` when the suspect is not a dictionary.

### Retrieve and Search

```python
all_suspects = engine.get_suspects("CASE-001")

suspect = engine.get_suspect(
    "CASE-001",
    "Curator"
)

matches = engine.search_suspects(
    "CASE-001",
    "financial"
)
```

Retrieval methods return copies of the stored suspect dictionaries. A missing suspect returns `None`; an empty search returns an empty list.

### Remove and Clear

```python
engine.remove_suspect("CASE-001", "Curator")

engine.clear_suspects("CASE-001")
```

Both methods return `True` when the requested removal succeeds and `False` when the case or suspect is not found.

### Important Notes

- Suspects are stored in memory, grouped by case ID.
- Duplicate suspect names are prevented within the same case, without case sensitivity.
- Suspect analysis is rule-based and compares names with the supplied culprit.
- The engine does not


## CharacterEngine API Reference

### Overview

`CharacterEngine` generates fictional character profiles for mystery investigations. It assigns randomized personalities, possible motives, and background descriptions to supplied suspects.

### Import

```python
from core.character_engine import CharacterEngine
```

### Initialize

```python
engine = CharacterEngine()
```

An optional seed can be supplied for reproducible random selections:

```python
engine = CharacterEngine(seed=42)
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(suspects)` | Validates a list or tuple of suspect names |
| `generate_characters(suspects)` | Generates profiles for multiple suspects |
| `generate_character(name)` | Generates one character profile |
| `validate_character(character)` | Validates a generated character dictionary |
| `get_character_profile(character)` | Returns a validated character profile |
| `get_personalities()` | Returns the available personality options |
| `get_motives()` | Returns the available motive options |

### Generate Multiple Characters

```python
suspects = [
    "Curator",
    "Security Officer",
    "Researcher"
]

characters = engine.generate_characters(suspects)
```

Each generated character contains:

- `name`: Suspect name.
- `personality`: Randomly selected personality.
- `possible_motive`: Randomly selected possible motive.
- `background`: Generated background description.

### Generate One Character

```python
character = engine.generate_character("Curator")
```

Returns a character dictionary with the same four fields.

### Validate a Character

```python
result = engine.validate_character(character)
```

Returns a dictionary containing `valid` and `message`.

### Get Character Profile

```python
profile = engine.get_character_profile(character)
```

Validates the character and returns its profile fields. Raises `ValueError` if validation fails.

### Available Personalities and Motives

```python
personalities = engine.get_personalities()

motives = engine.get_motives()
```

The current personality options are:

- Secretive
- Honest
- Manipulative
- Nervous
- Intelligent
- Ambitious

The current motive options are:

- Personal revenge
- Financial benefit
- Hidden secrets
- Jealousy
- Personal protection
- Unknown reasons

### Validation Rules

- Suspects must be supplied as a list or tuple.
- At least one suspect is required.
- Every suspect name must be a non-empty string.
- Character profiles must contain non-empty string values for all four required fields.

### Important Notes

- Personality and motive selection uses Python's random number generator.
- A fixed seed can make random selections reproducible when the same operations are performed in the same sequence.
- Generated motives and personalities are fictional story elements, not factual assessments of real people.
- The engine does not store generated characters permanently.
- The background description currently uses a fixed template.

## TimelineEngine API Reference

### Overview

`TimelineEngine` manages events associated with a mystery investigation. It supports event registration, chronological ordering, person-based filtering, keyword searching, event removal, and timeline summaries.

### Import

```python
from core.timeline_engine import TimelineEngine
```

### Initialize

```python
engine = TimelineEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `add_event(event_id, time, description, person=None)` | Adds an event to the timeline |
| `get_timeline()` | Returns all events in sorted order |
| `find_person_events(person)` | Finds events associated with a person |
| `find_event(event_id)` | Retrieves an event by ID |
| `search_events(keyword)` | Searches event descriptions and person names |
| `remove_event(event_id)` | Removes an event |
| `get_event_count()` | Returns the total number of events |
| `get_timeline_summary()` | Returns an overview of the timeline |
| `clear_timeline()` | Removes all timeline events |

### Add an Event

```python
engine.add_event(
    event_id="EVT-001",
    time="2026-12-01T10:30:00",
    description="The museum security alarm was triggered.",
    person="Security Officer"
)
```

The method returns a copy of the registered event.

Each event contains:

- `event_id`: Unique event identifier within the timeline.
- `time`: Event time.
- `description`: Event description.
- `person`: Associated person, or `None`.

### Supported Time Formats

The engine accepts:

- Strings
- Integers
- Floating-point numbers
- Python `datetime` objects

ISO-formatted date/time strings are interpreted as dates for sorting. Other strings are sorted alphabetically after date-like values.

### Retrieve the Timeline

```python
timeline = engine.get_timeline()
```

Returns a sorted list of event dictionaries.

### Find Events by Person

```python
events = engine.find_person_

## MemoryEngine

The `MemoryEngine` stores and retrieves case-specific event memories. It maintains an in-memory history for each case, allowing applications to record events, search memories, filter by event type, and retrieve memory summaries.

### Initialization

```python
from core.memory_engine import MemoryEngine

memory_engine = MemoryEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `remember(case_id, event_type, details)` | Case ID, event type, details | Records a new memory for a case. |
| `recall(case_id)` | Case ID | Returns all memories for a case. |
| `get_memory_count(case_id)` | Case ID | Returns the number of memories for a case. |
| `search_memory(case_id, keyword)` | Case ID, keyword | Searches event types and memory details. |
| `get_memories_by_type(case_id, event_type)` | Case ID, event type | Filters memories by event type. |
| `get_latest_memory(case_id)` | Case ID | Returns the most recently recorded memory. |
| `get_memory(case_id, memory_id)` | Case ID, memory ID | Retrieves a specific memory. |
| `remove_memory(case_id, memory_id)` | Case ID, memory ID | Deletes a specific memory. |
| `get_memory_summary(case_id)` | Case ID | Returns memory count, event type statistics, and latest memory. |
| `clear_memory(case_id)` | Case ID | Deletes all memories for one case. |
| `clear_all_memories()` | None | Deletes all stored memories. |
| `get_total_memory_count()` | None | Returns the total number of memories across all cases. |
| `has_memory(case_id)` | Case ID | Checks whether a case has any stored memories. |

### Memory Record Structure

Each successfully recorded memory contains:

```python
{
    "memory_id": "MEM-0001",
    "event_type": "Case Created",
    "details": {"description": "A new mystery case was created."},
    "timestamp": "2026-12-02T10:00:00+00:00"
}
```

### Return Behavior

- `remember()` returns `True` when a memory is recorded and `False` when validation fails.
- `recall()` returns a list of memories.
- `get_latest_memory()` and `get_memory()` return a memory dictionary or `None`.
- `remove_memory()` and `clear_memory()` return Boolean results.
- `clear_all_memories()` returns `True`.
- `search_memory()` and `get_memories_by_type()` return lists.
- `get_memory_summary()` returns a dictionary containing `case_id`, `total_memories`, `event_types`, and `latest_memory`.
- `has_memory()` returns a Boolean value.

### Important Notes

- Memories are stored in memory and are not automatically saved to a database or file.
- Each case maintains a separate memory history.
- Memory IDs use a per-case counter and are not reused after deletion during the same engine instance.
- Memory details and returned records use deep copies to reduce unintended external modification.
- Timestamps are generated in UTC using ISO 8601 format.
- Search uses case-insensitive substring matching on the event type and string representation of details.
- Clearing a case or all memories removes stored records, but does not reset the ID counters.
- MemoryEngine records application events; it does not independently verify whether an event is true.


## SecurityEngine

The `SecurityEngine` provides basic input validation, UUID-based case ID validation, sensitive data masking, text-list validation, and email and phone number redaction.

### Initialization

```python
from core.security_engine import SecurityEngine

security_engine = SecurityEngine()
```

### Configuration

| Constant | Default | Description |
|---|---:|---|
| `MAX_INPUT_LENGTH` | `2000` | Maximum accepted input length. |

### Methods

| Method | Parameters | Description |
|---|---|---|
| `validate_input(value)` | String value | Validates and trims a text input. |
| `validate_case_id(case_id)` | Case ID | Checks whether the value follows the UUID format. |
| `mask_sensitive_data(value)` | String value | Masks all characters except the final four. |
| `validate_text_list(values)` | List of strings | Validates every item in a text list. |
| `redact_sensitive_data(text)` | String text | Replaces detected email addresses and phone numbers with redaction labels. |

### Return Behavior

**`validate_input(value)`**

Returns a dictionary containing:
- `valid`: Boolean validation result.
- `message`: Validation status message.
- `cleaned_input`: Trimmed input, included when valid.

**`validate_case_id(case_id)`**

Returns `True` for a valid UUID-formatted string and `False` otherwise.

**`mask_sensitive_data(value)`**

Returns a masked string. The last four characters remain visible when the input length exceeds four.

**`validate_text_list(values)`**

Returns a dictionary containing:
- `valid`: Boolean validation result.
- `message`: Validation status message.
- `cleaned_items`: Validated and trimmed strings, included when successful.

**`redact_sensitive_data(text)`**

Returns text with detected email addresses replaced by `[REDACTED EMAIL]` and detected phone numbers replaced by `[REDACTED PHONE]`.

### Usage Example

```python
result = security_engine.validate_input("  Investigate the incident  ")

if result["valid"]:
    print(result["cleaned_input"])

masked = security_engine.mask_sensitive_data("9876543210")
print(masked)

redacted = security_engine.redact_sensitive_data(
    "Contact: user@example.com, Phone: +919876543210"
)
print(redacted)
```

### Important Notes

- This engine provides basic validation and redaction utilities, not a complete cybersecurity solution.
- Input validation does not replace context-specific output escaping, parameterized database queries, or authorization checks.
- UUID validation checks format only; it does not establish case ownership or access permissions.
- Sensitive-data masking preserves the final four characters for longer strings.
- Email and phone detection uses regular expressions and may not recognize every possible format.
- `validate_text_list()` accepts an empty list.
- Non-string inputs passed to `mask_sensitive_data()` or `redact_sensitive_data()` return an empty string.
- The engine does not store data or maintain a persistent security history.


## ClueEngine

The `ClueEngine` manages clues associated with individual mystery cases. It supports clue registration, hidden clue discovery, category filtering, searching, and clue statistics.

### Initialization

```python
from core.clue_engine import ClueEngine

clue_engine = ClueEngine()
```

### Supported Categories

- General
- Physical
- Digital
- Witness
- Document
- Forensic
- Environmental

### Methods

| Method | Parameters | Description |
|---|---|---|
| `add_clue(case_id, clue_id, description, category="General", hidden=False)` | Case ID, clue ID, description, category, hidden | Registers a new clue. |
| `discover_clue(case_id, clue_id)` | Case ID, clue ID | Marks a clue as discovered. |
| `get_discovered_clues(case_id)` | Case ID | Returns discovered clues. |
| `get_all_clues(case_id)` | Case ID | Returns all clues,

Clue Record Structure

Each clue contains:

{
    "description": "A damaged key was found near the entrance.",
    "category": "Physical",
    "hidden": True,
    "discovered": False,
    "created_at": "2026-12-02T10:00:00+00:00",
    "discovered_at": None
}

Usage Example

clue_engine.add_clue(
    "CASE-001",
    "CLUE-001",
    "A damaged key was found near the entrance.",
    category="Physical",
    hidden=True
)

clue_engine.discover_clue("CASE-001", "CLUE-001")

clues = clue_engine.get_discovered_clues("CASE-001")
print(clues)

Return Behavior

add_clue() returns True on success and raises ValueError for invalid input or duplicate clue IDs.

discover_clue() returns True if the clue exists, otherwise False.

get_discovered_clues() and get_all_clues() return dictionaries.

get_clue() returns a clue dictionary or None.

count_discovered_clues() and count_all_clues() return integers.

search_clues() returns a list of matching clue records.

get_clues_by_category() returns a dictionary.

remove_clue() and clear_case_clues() return Boolean results.

get_clue_statistics() returns total, discovered, and undiscovered counts.

Important Notes

Clues are stored separately for each case in memory.

Hidden clues are not included in discovered-clue results until discovered.

All timestamps use UTC ISO 8601 format.

discovered_at is set when a clue is first discovered.

Re-discovering an already discovered clue returns True without changing its original discovery timestamp.

Category matching is case-insensitive when filtering.

Category registration accepts only the predefined categories.

The engine does not independently verify whether a clue is authentic or relevant to a mystery.

Clue data is not automatically persisted to a database or file.

## InterviewEngine

The `InterviewEngine` stores suspect interview records for individual mystery cases. It supports recording answers, retrieving interviews, comparing repeated answers, searching records, and identifying differences between answers to the same question.

### Initialization

```python
from core.interview_engine import InterviewEngine

interview_engine = InterviewEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `record_answer(case_id, suspect, question, answer)` | Case ID, suspect, question, answer | Records a suspect's answer to an interview question. |
| `get_interview(case_id, suspect)` | Case ID, suspect | Retrieves all answers recorded for a suspect. |
| `get_all_interviews(case_id)` | Case ID | Retrieves all interviews for a case. |
| `compare_answers(case_id, suspect, question)` | Case ID, suspect, question | Compares repeated answers to the same question. |
| `get_suspects(case_id)` | Case ID | Returns suspects with interview records. |
| `get_interview_count(case_id, suspect=None)` | Case ID, optional suspect | Counts interview answers for one suspect or an entire case. |
|search_interviews(case_id, keyword)

Case ID, keyword

Searches questions and answers.

get_contradictions(case_id)

Case ID

Finds questions with different recorded answers.

remove_interview(case_id, suspect)

Case ID, suspect

Removes all interview records for one suspect.

clear_case_interviews(case_id)

Case ID

Removes all interview records for a case.

Interview Record Structure

Each recorded answer contains:

{
    "question": "Where were you at 9 PM?",
    "answer": "I was at the research station.",
    "timestamp": "2026-12-02T10:00:00+00:00"
}

Usage Example

interview_engine.record_answer(
    "CASE-001",
    "Researcher",
    "Where were you at 9 PM?",
    "I was at the research station."
)

result = interview_engine.compare_answers(
    "CASE-001",
    "Researcher",
    "Where were you at 9 PM?"
)

print(result)

Return Behavior

record_answer() returns True on success and raises ValueError for invalid input.

get_interview() returns a list of answer records.

get_all_interviews() returns a dictionary organized by suspect.

compare_answers() returns a dictionary containing suspect, question, answers, consistent, and contradiction_found.

get_suspects() returns a list of suspect names.

get_interview_count() returns an integer.

search_interviews() returns a list of matching interview records.

get_contradictions() returns a list of questions with different recorded answers.

remove_interview() and clear_case_interviews() return Boolean results.

Important Notes

Interview records are stored separately for each case and suspect.

All timestamps use UTC ISO 8601 format.

Question matching is case-insensitive and ignores leading and trailing whitespace.

Answer comparison uses normalized exact text matching, not semantic analysis.

Different answers to the same question are flagged as contradictions, but this does not prove deception or guilt.

Suspect names are matched using their exact stored spelling.

Retrieved interview records use deep copies to protect internal data.

Interview records are stored in memory and are not automatically persisted to a database or file.

## EventEngine

The `EventEngine` manages chronological event records for individual mystery cases. It supports event creation, timestamp validation, chronological history, filtering, searching, and event removal.

### Initialization

```python
from core.event_engine import EventEngine

event_engine = EventEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `add_event(case_id, event_type, description, timestamp=None)` | Case ID, event type, description, optional timestamp | Creates and stores an event. |
| `get_events(case_id)` | Case ID | Returns all events for a case. |
| `get_event_history(case_id)` | Case ID | Returns events sorted chronologically. |
| `count_events(case_id)` | Case ID | Returns the total event count. |
| `get_events_by_type(case_id, event_type)` | Case ID, event type | Filters events by type. |
| `search_events(case_id, keyword)` | Case ID, keyword | Searches event types and descriptions. |
| `get_event(case_id, event_id)` | Case ID, event ID | Retrieves a specific event. |
| `remove_event(case_id, event_id)` | Case ID, event ID | Removes an event. |
| `get_event_summary(case_id)` | Case ID | Returns total events and event type statistics. |
| `clear_events(case_id)` | Case ID | Removes all events for a case. |

### Event Record Structure

Each event contains:

```python
{
    "event_id": 1,
    "event_type": "Evidence Collected",
    "description": "A damaged key was discovered.",
    "timestamp": "2026-12-02T10:00:00+00:00"
}
```

### Usage Example

```python
event = event_engine.add_event(
    "CASE-001",
    "Evidence Collected",
    "A damaged key was discovered."
)

history = event_engine.get_event_history("CASE-001")

print(history)
```

### Return Behavior

- `add_event()` returns the created event dictionary and raises `ValueError` for invalid inputs.
- `get_events()` and `get_event_history()` return lists of event dictionaries.
- `count_events()` returns an integer.
- `get_events_by_type()` and `search_events()` return lists.
- `get_event()` returns an event dictionary or `None`.
- `remove_event()` and `clear_events()` return Boolean results.
- `get_event_summary()` returns `total_events` and `event_types`.

### Important Notes

- Events are stored separately for each case.
- Event IDs are sequential within a case and are not reused after individual event deletion or clearing the final event, as long as the engine instance remains active.
- Timestamps must be valid ISO 8601 strings.
- If no timestamp is supplied, the current UTC timestamp is generated.
- Chronological sorting normalizes timezone-aware timestamps to UTC. Naive timestamps are treated as UTC.
- Search and event-type filtering are case-insensitive.
- Retrieved event records use deep copies.
- Event records are stored in memory and are not automatically persisted to a database or file.

## LocationEngine

The `LocationEngine` manages locations associated with individual mystery cases. It supports location registration, investigation tracking, notes, searching, filtering, and statistics.

### Initialization

```python
from core.location_engine import LocationEngine

location_engine = LocationEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `add_location(case_id, location_name, description, location_type="General")` | Case ID, name, description, optional type | Registers a new location. |
| `investigate_location(case_id, location_name)` | Case ID, location name | Marks a location as investigated. |
| `get_locations(case_id)` | Case ID | Returns all locations for a case. |
| `get_investigated_locations(case_id)` | Case ID | Returns investigated locations. |
| `count_locations(case_id)` | Case ID | Returns the number of locations. |
| `get_location(case_id, location_name)` | Case ID, location name | Retrieves one location. |
| `search_locations(case_id, keyword)` | Case ID, keyword | Searches location names, descriptions, and types. |
|

get_locations_by_type(case_id, location_type)

Case ID, location type

Filters locations by type.

add_investigation_note(case_id, location_name, note)

Case ID, location name, note

Adds an investigation note.

remove_location(case_id, location_name)

Case ID, location name

Removes a location.

get_location_statistics(case_id)

Case ID

Returns location investigation statistics.

clear_locations(case_id)

Case ID

Removes all locations for a case.

Location Record Structure

Each location contains:

{
    "description": "An abandoned research facility.",
    "type": "Building",
    "investigated": False,
    "created_at": "2026-12-02T10:00:00+00:00",
    "investigated_at": None,
    "notes": []
}

Usage Example

location_engine.add_location(
    "CASE-001",
    "Research Station",
    "An abandoned research facility.",
    "Building"
)

location_engine.investigate_location(
    "CASE-001",
    "Research Station"
)

location_engine.add_investigation_note(
    "CASE-001",
    "Research Station",
    "A broken window was discovered."
)

locations = location_engine.get_locations("CASE-001")

print(locations)

Return Behavior

add_location() returns True when successful and raises ValueError for invalid inputs or duplicate names.

investigate_location() returns a Boolean.

get_locations() and get_investigated_locations() return dictionaries.

count_locations() returns an integer.

get_location() returns a location dictionary or None.

search_locations() and get_locations_by_type() return dictionaries.

add_investigation_note() returns a Boolean and raises ValueError for an invalid note.

remove_location() and clear_locations() return Boolean results.

get_location_statistics() returns total, investigated, and pending counts.

Important Notes

Locations are stored separately for each case.

Duplicate location names are prevented using case-insensitive comparison.

Location retrieval and investigation methods currently require the exact stored location name.

Investigation timestamps are recorded in UTC.

A location is marked investigated only once; repeated investigation does not overwrite its original investigation timestamp.

Investigation notes include their own UTC timestamps.

Returned location data uses deep copies where applicable.

Location records are stored in memory and are not automatically persisted to a database or file.

## PatternEngine

The `PatternEngine` analyzes text and data collections to identify repeated patterns, common keywords, and similarities between different texts or item groups.

### Initialization

```python
from core.pattern_engine import PatternEngine

pattern_engine = PatternEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `extract_patterns(items)` | Items list | Identifies repeated items and their occurrence counts. |
| `extract_common_words(texts)` | Texts list | Finds the ten most common non-stop words. |
| `compare_patterns(first_items, second_items)` | Two item collections | Finds common and unique patterns. |
| `find_keyword_patterns(texts, minimum_count=2)` | Texts, minimum count | Finds keywords appearing in multiple texts. |
| `analyze_similarity(first_text, second_text)` | Two text strings | Calculates keyword-based similarity
get_pattern_summary(items)

Items list

Returns a summary of repeated patterns.

Usage Example

from core.pattern_engine import PatternEngine

engine = PatternEngine()

result = engine.extract_patterns([
    "Museum",
    "Research Station",
    "Museum",
    "Library"
])

print(result)

similarity = engine.analyze_similarity(
    "The suspect visited the museum.",
    "The suspect entered the museum."
)

print(similarity)

Return Structures

1. extract_patterns()

{
    "repeated_patterns": [
        {
            "pattern": "museum",
            "occurrences": 2
        }
    ],
    "total_items": 4
}

2. extract_common_words()

Returns a list of dictionaries containing word and count.

3. compare_patterns()

{
    "common_patterns": ["museum"],
    "total_common": 1,
    "first_only": ["library"],
    "second_only": ["station"]
}

4. find_keyword_patterns()

Returns keyword dictionaries containing keyword and occurrences.

5. analyze_similarity()

{
    "similarity_percentage": 50.0,
    "common_keywords": ["museum", "suspect"],
    "is_related": True
}

The values above are illustrative; actual results depend on the supplied text.

6. get_pattern_summary()

Returns:

total_items

repeated_count

repeated_patterns

Return Behavior

extract_patterns() returns a dictionary containing repeated patterns and total valid items.

extract_common_words() returns up to ten common words.

compare_patterns() returns common, first-only, and second-only patterns.

find_keyword_patterns() returns keywords meeting the minimum occurrence threshold.

analyze_similarity() returns a similarity percentage, common keywords, and a Boolean relationship indicator.

get_pattern_summary() returns a summary dictionary.

find_keyword_patterns() raises ValueError when minimum_count is not a positive integer.

Important Notes

Text normalization uses lowercase conversion through casefold() and whitespace trimming where applicable.

Pattern comparisons are case-insensitive.

Common-word extraction uses alphabetic English words containing at least three characters.

Built-in stop words are excluded from keyword analysis.

extract_common_words() counts every matching word occurrence.

find_keyword_patterns() counts a keyword at most once per input text.

Similarity is calculated using the Jaccard similarity of keyword sets.

The is_related indicator becomes True when similarity is at least 20%.

Similarity is a keyword-overlap estimate, not semantic or AI-powered analysis.

The engine does not verify whether identified patterns represent real evidence or meaningful relationships.

No database persistence is provided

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

## SuspectEngine API Reference

### Overview

`SuspectEngine` manages suspects associated with individual mystery cases. It supports suspect validation, analysis, registration, retrieval, searching, and removal.

### Import

```python
from core.suspect_engine import SuspectEngine
```

### Initialize

```python
engine = SuspectEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(characters)` | Validates a list or tuple of suspect dictionaries |
| `analyze_suspects(characters, culprit)` | Analyzes suspects and identifies the supplied culprit |
| `register_suspect(case_id, suspect)` | Registers a suspect under a case ID |
| `get_suspects(case_id)` | Retrieves all suspects for a case |
| `get_suspect(case_id, name)` | Retrieves a suspect by name |
| `search_suspects(case_id, keyword)` | Searches suspect information |
| `remove_suspect(case_id, name)` | Removes a suspect |
| `get_suspect_count(case_id)` | Returns the suspect count for a case |
| `clear_suspects(case_id)` | Removes all suspects registered under a case ID |

### Validate Suspects

```python
characters = [
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    },
    {
        "name": "Security Officer",
        "possible_motive": "Unknown"
    }
]

result = engine.validate_suspects(characters)
```

Returns a dictionary containing:
- `valid`: Boolean validation result.
- `message`: Validation status or error description.

### Analyze Suspects

```python
results = engine.analyze_suspects(
    characters,
    culprit="Curator"
)
```

Each result contains:
- `name`
- `possible_motive`
- `investigation_priority`
- `is_culprit`

The supplied culprit receives `High` investigation priority; other suspects receive `Normal`.

### Register a Suspect

```python
engine.register_suspect(
    "CASE-001",
    {
        "name": "Curator",
        "possible_motive": "Financial gain"
    }
)
```

Returns `True` when successful.

Raises:
- `ValueError` for an invalid case ID, missing name, or duplicate suspect.
- `TypeError` when the suspect is not a dictionary.

### Retrieve and Search

```python
all_suspects = engine.get_suspects("CASE-001")

suspect = engine.get_suspect(
    "CASE-001",
    "Curator"
)

matches = engine.search_suspects(
    "CASE-001",
    "financial"
)
```

Retrieval methods return copies of the stored suspect dictionaries. A missing suspect returns `None`; an empty search returns an empty list.

### Remove and Clear

```python
engine.remove_suspect("CASE-001", "Curator")

engine.clear_suspects("CASE-001")
```

Both methods return `True` when the requested removal succeeds and `False` when the case or suspect is not found.

### Important Notes

- Suspects are stored in memory, grouped by case ID.
- Duplicate suspect names are prevented within the same case, without case sensitivity.
- Suspect analysis is rule-based and compares names with the supplied culprit.
- The engine does not


## CharacterEngine API Reference

### Overview

`CharacterEngine` generates fictional character profiles for mystery investigations. It assigns randomized personalities, possible motives, and background descriptions to supplied suspects.

### Import

```python
from core.character_engine import CharacterEngine
```

### Initialize

```python
engine = CharacterEngine()
```

An optional seed can be supplied for reproducible random selections:

```python
engine = CharacterEngine(seed=42)
```

### Available Methods

| Method | Description |
|---|---|
| `validate_suspects(suspects)` | Validates a list or tuple of suspect names |
| `generate_characters(suspects)` | Generates profiles for multiple suspects |
| `generate_character(name)` | Generates one character profile |
| `validate_character(character)` | Validates a generated character dictionary |
| `get_character_profile(character)` | Returns a validated character profile |
| `get_personalities()` | Returns the available personality options |
| `get_motives()` | Returns the available motive options |

### Generate Multiple Characters

```python
suspects = [
    "Curator",
    "Security Officer",
    "Researcher"
]

characters = engine.generate_characters(suspects)
```

Each generated character contains:

- `name`: Suspect name.
- `personality`: Randomly selected personality.
- `possible_motive`: Randomly selected possible motive.
- `background`: Generated background description.

### Generate One Character

```python
character = engine.generate_character("Curator")
```

Returns a character dictionary with the same four fields.

### Validate a Character

```python
result = engine.validate_character(character)
```

Returns a dictionary containing `valid` and `message`.

### Get Character Profile

```python
profile = engine.get_character_profile(character)
```

Validates the character and returns its profile fields. Raises `ValueError` if validation fails.

### Available Personalities and Motives

```python
personalities = engine.get_personalities()

motives = engine.get_motives()
```

The current personality options are:

- Secretive
- Honest
- Manipulative
- Nervous
- Intelligent
- Ambitious

The current motive options are:

- Personal revenge
- Financial benefit
- Hidden secrets
- Jealousy
- Personal protection
- Unknown reasons

### Validation Rules

- Suspects must be supplied as a list or tuple.
- At least one suspect is required.
- Every suspect name must be a non-empty string.
- Character profiles must contain non-empty string values for all four required fields.

### Important Notes

- Personality and motive selection uses Python's random number generator.
- A fixed seed can make random selections reproducible when the same operations are performed in the same sequence.
- Generated motives and personalities are fictional story elements, not factual assessments of real people.
- The engine does not store generated characters permanently.
- The background description currently uses a fixed template.

## TimelineEngine API Reference

### Overview

`TimelineEngine` manages events associated with a mystery investigation. It supports event registration, chronological ordering, person-based filtering, keyword searching, event removal, and timeline summaries.

### Import

```python
from core.timeline_engine import TimelineEngine
```

### Initialize

```python
engine = TimelineEngine()
```

### Available Methods

| Method | Description |
|---|---|
| `add_event(event_id, time, description, person=None)` | Adds an event to the timeline |
| `get_timeline()` | Returns all events in sorted order |
| `find_person_events(person)` | Finds events associated with a person |
| `find_event(event_id)` | Retrieves an event by ID |
| `search_events(keyword)` | Searches event descriptions and person names |
| `remove_event(event_id)` | Removes an event |
| `get_event_count()` | Returns the total number of events |
| `get_timeline_summary()` | Returns an overview of the timeline |
| `clear_timeline()` | Removes all timeline events |

### Add an Event

```python
engine.add_event(
    event_id="EVT-001",
    time="2026-12-01T10:30:00",
    description="The museum security alarm was triggered.",
    person="Security Officer"
)
```

The method returns a copy of the registered event.

Each event contains:

- `event_id`: Unique event identifier within the timeline.
- `time`: Event time.
- `description`: Event description.
- `person`: Associated person, or `None`.

### Supported Time Formats

The engine accepts:

- Strings
- Integers
- Floating-point numbers
- Python `datetime` objects

ISO-formatted date/time strings are interpreted as dates for sorting. Other strings are sorted alphabetically after date-like values.

### Retrieve the Timeline

```python
timeline = engine.get_timeline()
```

Returns a sorted list of event dictionaries.

### Find Events by Person

```python
events = engine.find_person_

## ReportEngine

The `ReportEngine` generates structured investigation reports using case details, investigation records, evidence data, and witness information. It supports text and JSON export formats.

### Initialization

```python
from core.report_engine import ReportEngine

report_engine = ReportEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `generate_report(case_id, case_details, investigation_data=None, evidence_data=None, witness_data=None)` | Case ID, case details, optional investigation, evidence, and witness dictionaries | Generates a complete investigation report. |
| `create_summary(case_details, evidence_data=None, witness_data=None)` | Case details, optional evidence and witness dictionaries | Creates a summary of the investigation. |
| `export_text(report)` | Report dictionary | Exports the report as readable text. |
| `export_json(report)` | Report dictionary | Converts the report into formatted JSON. |
| `get_report_filename(report)` | Report dictionary | Generates a safe JSON filename using the case ID. |

### Report Structure

A generated report contains:

```python
{
    "report_id": "REPORT-CASE-001",
    "case_id": "CASE-001",
    "generated_at": "2026-12-02T10:00:00+00:00",
    "case_details": {},
    "investigation": {},
    "evidence": {},
    "witnesses": {},
    "summary": {
        "case_title": "Unknown Case",
        "evidence_count": 0,
        "witness_count": 0,
        "status": "Report Generated"
    }
}
```

### Usage Example

```python
report = report_engine.generate_report(
    case_id="CASE-001",
    case_details={
        "title": "The Missing Artifact",
        "location": "Forgotten Museum"
    },
    investigation_data={
        "status": "Completed"
    },
    evidence_data={
        "evidence_count": 3
    },
    witness_data={
        "witness_1": "Museum Guard",
        "witness_2": "Researcher"
    }
)

text_report = report_engine.export_text(report)
json_report = report_engine.export_json(report)

filename = report_engine.get_report_filename(report)

print(text_report)
print(filename)
```

### Return Behavior

- `generate_report()` returns a structured report dictionary.
- `create_summary()` returns a summary dictionary.
- `export_text()` returns a formatted text string.
- `export_json()` returns a formatted JSON string.
- `get_report_filename()` returns a JSON filename string.
- Invalid report input to export methods raises `ValueError`.

## RiskEngine

The `RiskEngine` manages risks associated with individual mystery cases. It supports risk registration, severity classification, priority sorting, risk scoring, status management, searching, and reporting.

### Initialization

```python
from core.risk_engine import RiskEngine

risk_engine = RiskEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `add_risk(case_id, description, level="Medium", category="General")` | Case ID, description, optional level and category | Registers a new risk. |
| `get_risks(case_id)` | Case ID | Returns all risks for a case. |
| `get_priority_risks(case_id)` | Case ID | Returns risks sorted by priority. |
| `get_risk_summary(case_id)` | Case ID | Returns risk counts by level. |
| `get_risk_score(case_id)` | Case ID | Calculates the combined score of open risks. |
| `get_risk(case_id, risk_id)` | Case ID, risk ID | Retrieves a specific risk. |
| `update_risk_status(case_id, risk_id, status)` | Case ID, risk ID, status | Updates a risk's status. |
| `search_risks(case_id, keyword)` | Case ID, keyword | Searches risk descriptions and categories. |
| `remove_risk(case_id, risk_id)` | Case ID, risk ID | Removes a risk. |
| `clear_risks(case_id)` | Case ID | Removes all risks for a case. |

### Risk Levels and Priority

| Risk Level | Priority |
|---|---:|
| Low | 1 |
| Medium | 2 |
| High | 3 |
| Critical | 4 |

### Risk Record Structure

Each risk contains:

```python
{
    "risk_id": 1,
    "description": "Important evidence may be lost.",
    "level": "High",
    "category": "Evidence",
    "priority": 3,
    "status": "Open",
    "created_at": "2026-12-02T10:00:00+00:00"
}
```

### Usage Example

```python
risk = risk_engine.add_risk(
    case_id="CASE-001",
    description="Important evidence may be lost.",
    level="High",
    category="Evidence"
)

risk_engine.update_risk_status(
    "CASE-001",
    risk["risk_id"],
    "Mitigated"
)

summary = risk_engine.get_risk_summary("CASE-001")
score = risk_engine.get_risk_score("CASE-001")

print(summary)
print(score)
```

### Risk Score Assessment

The risk score is calculated by adding the priority values of all risks with `Open` status.

| Total Score | Assessment |
|---|---|
| 0–2 | Low |
| 3–5 | Medium |
| 6–9 | High |
| 10 or above | Critical |

### Return Behavior

- `add_risk()` returns the created risk dictionary and raises `ValueError` for invalid inputs or risk levels.
- `get_risks()` returns a list of risk dictionaries.
- `get_priority_risks()` returns a priority-sorted list.
- `get_risk_summary()` returns total risks and counts by level.
- `get_risk_score()` returns the score, total risk count, and assessment.
- `get_risk()` returns a risk dictionary or `None`.
- `update_risk_status()` returns a Boolean and raises `ValueError` for invalid statuses.
- `search_risks()` returns matching risk dictionaries.
- `remove_risk()` and `clear_risks()` return Boolean results.

### Important Notes

Risks are stored separately for each case.

Risk levels are normalized using title case.

Valid risk levels are Low, Medium, High, and Critical.

Valid statuses are Open, Mitigated, and Closed.

New risks receive sequential integer IDs within a case.

Risk priority is determined by the configured risk level.

Only Open risks contribute to the risk score.

The risk_count field in get_risk_score() counts all recorded risks, including mitigated and closed risks.

Risk status updates include a UTC updated_at timestamp.

Creation timestamps are recorded in UTC.

Retrieved risk records use deep copies where applicable.

Risk scoring uses fixed thresholds and does not represent a professional or real-world safety assessment.

Risk records are stored in memory and are not automatically persisted to a database or file.


## NotificationEngine

The `NotificationEngine` manages notifications associated with individual mystery cases. It supports notification creation, read/unread tracking, category filtering, removal, and notification statistics.

### Initialization

```python
from core.notification_engine import NotificationEngine

notification_engine = NotificationEngine()
```

### Methods

| Method | Parameters | Description |
|---|---|---|
| `add_notification(case_id, message, category="General")` | Case ID, message, optional category | Creates a new notification. |
| `get_notifications(case_id)` | Case ID | Returns all notifications for a case. |
| `mark_as_read(case_id, notification_id)` | Case ID, notification ID | Marks a notification as read. |
| `get_unread_count(case_id)` | Case ID | Returns the unread notification count. |
| `get_read_notifications(case_id)` | Case ID | Returns all read notifications. |
| `get_unread_notifications(case_id)` | Case ID | Returns all unread notifications. |
| `mark_all_as_read(case_id)` | Case ID | Marks all unread notifications as read. |
| `get_notifications_by_category(case_id, category)` | Case ID, category | Filters notifications by category. |
| `get_notification(case_id, notification_id)` | Case ID, notification ID | Retrieves a specific notification. |
| `remove_notification(case_id, notification_id)` | Case ID, notification ID | Removes a notification. |
| `clear_notifications(case_id)` | Case ID | Removes all notifications for a case. |
| `get_notification_summary(case_id)` | Case ID | Returns read and unread statistics. |

### Notification Record Structure

Each notification contains:

```python
{
    "notification_id": 1,
    "message": "New evidence has been added.",
    "category": "Evidence",
    "created_at": "2026-12-02T10:00:00+00:00",
    "read": False,
    "read_at": None
}
```

### Usage Example

```python
notification = notification_engine.add_notification(
    case_id="CASE-001",
    message="New evidence has been added.",
    category="Evidence"
)

notification_id = notification["notification_id"]

notification_engine.mark_as_read(
    "CASE-001",
    notification_id
)

summary = notification_engine.get_notification_summary(
    "CASE-001"
)

print(summary)
```

### Return Behavior

- `add_notification()` returns the created notification dictionary and raises `ValueError` for invalid inputs.
- `get_notifications()` returns a list of notification dictionaries.
- `mark_as_read()` returns a Boolean.
- `get_unread_count()` returns an integer.
- `get_read_notifications()` and `get_unread_notifications()` return filtered lists.
- `mark_all_as_read()` returns the number of notifications updated.
- `get_notifications_by_category()` returns a filtered list.
- `get_notification()` returns a notification dictionary or `None`.
- `remove_notification()` and `clear_notifications()` return Boolean results.
- `get_notification_summary()` returns total, read, and unread counts.

### Important Notes

- Notifications are stored separately for each case.
- New notifications are marked unread by default.
- Notification IDs are sequential within a case.
- After applying the recommended counter-preservation correction, IDs are not reused during the lifetime of the engine instance.
- Read timestamps are recorded in UTC.
- Repeated calls to `mark_as_read()` do not overwrite the original read timestamp.
- `mark_all_as_read()` uses the same timestamp for all notifications updated in one call.
- Category filtering is case-insensitive.
- Retrieved notification records use deep copies where applicable.
- The engine manages notification records only; it does not send push notifications, emails, SMS messages, or real-time alerts.
- Notifications are stored in memory and are not automatically persisted to a database or file.

### SolutionEngine

Manages case solutions and verifies whether collected evidence completes an investigation.

**Initialization**
```python
from core.solution_engine import SolutionEngine

engine = SolutionEngine()
```

**Methods**

| Method | Purpose |
|---|---|
| `register_solution()` | Register a case solution |
| `get_solution()` | Get stored solution |
| `verify_investigation()` | Verify evidence and suspect |
| `solution_exists()` | Check solution existence |
| `get_solution_count()` | Count registered solutions |
| `remove_solution()` | Remove one solution |
| `clear_solutions()` | Remove all solutions |
| `get_required_evidence()` | Get required evidence |
| `check_evidence_completion()` | Check missing evidence |

**Example**
```python
engine.register_solution(
    "CASE-01",
    "The curator stole the artifact.",
    ["Fingerprint", "Key"],
    "Curator"
)

result = engine.verify_investigation(
    "CASE-01",
    ["Fingerprint", "Key"],
    "Curator"
)
```

**Return Behavior**
- Registration returns `True`.
- Missing solutions return `None` or a failure result, depending on the method.
- Verification returns a dictionary containing success status and relevant details.

**Important Notes**
- Solutions are stored in memory only.
- Evidence matching uses exact string values.
- This engine verifies supplied evidence; it does not independently prove real-world guilt.