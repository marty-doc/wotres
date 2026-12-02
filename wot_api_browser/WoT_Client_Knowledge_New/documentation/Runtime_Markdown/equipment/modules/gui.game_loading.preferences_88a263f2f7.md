# gui.game_loading.preferences

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.preferences
- **Objects:** 5
- **Updated:** 2026-12-02 11:05:40

## Objects

### gui.game_loading.preferences

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/preferences.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "GameLoadingPreferences", 
    "SECTION_NAME", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.preferences.GameLoadingPreferences

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_gameLoadingPrefs", 
    "getLoadingMax", 
    "setLoadingMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.preferences.GameLoadingPreferences.getLoadingMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slideID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.preferences.GameLoadingPreferences"
}

**Additional Topics:** User Interface

### gui.game_loading.preferences.GameLoadingPreferences.setLoadingMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slideID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.preferences.GameLoadingPreferences"
}

**Additional Topics:** User Interface

### gui.game_loading.preferences.SECTION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gameLoading

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.game_loading.preferences.GameLoadingPreferences - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.preferences.GameLoadingPreferences - **DECLARES_METHOD** -> gui.game_loading.preferences.GameLoadingPreferences.setLoadingMax (Runtime class dictionary)
- gui.game_loading.preferences.GameLoadingPreferences - **DECLARES_METHOD** -> gui.game_loading.preferences.GameLoadingPreferences.getLoadingMax (Runtime class dictionary)
- gui.game_loading.preferences - **IMPORTS** -> typing (Runtime module namespace reference)