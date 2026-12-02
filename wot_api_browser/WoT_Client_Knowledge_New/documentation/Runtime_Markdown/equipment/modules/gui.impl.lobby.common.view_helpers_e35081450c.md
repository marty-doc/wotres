# gui.impl.lobby.common.view_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.common.view_helpers
- **Objects:** 6
- **Updated:** 2026-12-02 11:11:12

## Objects

### gui.impl.lobby.common.view_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/view_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_logger", 
    "_packBonusTooltip", 
    "absolute_import", 
    "getDefaultBonusPacker", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "processAttachmentsSetTokens", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.view_helpers._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.common.view_helpers._packBonusTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusModel, bonusIndex, bonusTooltipList, bonusContentIdList, tooltipData, tooltipIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.view_helpers.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.common.view_helpers.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.common.view_helpers.processAttachmentsSetTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses, showAttachmentsSets)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.impl.lobby.common.view_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.common.view_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.view_helpers - **IMPORTS** -> typing (Runtime module namespace reference)