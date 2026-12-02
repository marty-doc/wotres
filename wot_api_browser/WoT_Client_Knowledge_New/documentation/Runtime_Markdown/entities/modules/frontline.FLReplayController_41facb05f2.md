# frontline.FLReplayController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/frontline.FLReplayController
- **Objects:** 5
- **Updated:** 2026-12-02 10:59:00

## Objects

### frontline.FLReplayController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/FLReplayController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleReplay", 
    "FLReplayController", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### frontline.FLReplayController.FLReplayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "delDataCallback", 
    "serializeCallbackData", 
    "setDataCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### frontline.FLReplayController.FLReplayController.delDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.FLReplayController.FLReplayController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### frontline.FLReplayController.FLReplayController.serializeCallbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.FLReplayController.FLReplayController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### frontline.FLReplayController.FLReplayController.setDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.FLReplayController.FLReplayController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

## Relationships

- frontline.FLReplayController.FLReplayController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.FLReplayController.FLReplayController - **DECLARES_METHOD** -> frontline.FLReplayController.FLReplayController.setDataCallback (Runtime class dictionary)
- frontline.FLReplayController.FLReplayController - **DECLARES_METHOD** -> frontline.FLReplayController.FLReplayController.serializeCallbackData (Runtime class dictionary)
- frontline.FLReplayController.FLReplayController - **DECLARES_METHOD** -> frontline.FLReplayController.FLReplayController.delDataCallback (Runtime class dictionary)
- frontline.FLReplayController - **IMPORTS** -> BattleReplay (Runtime module namespace reference)