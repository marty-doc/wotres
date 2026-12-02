# gui.impl.lobby.dog_tags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:51

## Objects

### gui.impl.lobby.dog_tags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "animated_dog_tag_composer", 
    "animated_dog_tag_grade_tooltip", 
    "animated_dog_tags_view", 
    "catalog_animated_dog_tag_tooltip", 
    "dog_tag_composer", 
    "dog_tag_processors", 
    "dog_tags_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "ranked_efficiency_tooltip", 
    "states"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.dog_tags.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.dog_tags.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.dog_tags_view (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.dog_tag_processors (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.animated_dog_tag_composer (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.animated_dog_tag_grade_tooltip (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.catalog_animated_dog_tag_tooltip (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.animated_dog_tags_view (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.states (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip (Runtime module namespace reference)
- gui.impl.lobby.dog_tags - **IMPORTS** -> gui.impl.lobby.dog_tags.dog_tag_composer (Runtime module namespace reference)