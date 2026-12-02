# gui.Scaleform.required_libraries_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.required_libraries_config
- **Objects:** 4
- **Updated:** 2026-12-02 11:03:48

## Objects

### gui.Scaleform.required_libraries_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/required_libraries_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ADDITIONAL_BATTLE_REQUIRED_LIBRARIES", 
    "BATTLE_REQUIRED_LIBRARIES", 
    "LOBBY_REQUIRED_LIBRARIES", 
    "SoftException", 
    "absolute_import", 
    "addBattleRequiredLibraries", 
    "addLobbyRequiredLibraries"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.Scaleform.required_libraries_config.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration

### gui.Scaleform.required_libraries_config.addBattleRequiredLibraries

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (swfList, arenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Resources and Configuration

### gui.Scaleform.required_libraries_config.addLobbyRequiredLibraries

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (swfList, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.Scaleform.required_libraries_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)