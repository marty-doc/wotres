# gui.prb_control.ctrl_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.ctrl_events
- **Objects:** 3
- **Updated:** 2026-12-02 11:15:04

## Objects

### gui.prb_control.ctrl_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/ctrl_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "_PrbCtrlEvents", 
    "g_prbCtrlEvents"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.ctrl_events._PrbCtrlEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PrbCtrlEvents__eManager", 
    "clear", 
    "onLegacyInited", 
    "onLegacyIntroModeJoined", 
    "onLegacyIntroModeLeft", 
    "onPreQueueJoinFailure", 
    "onPreQueueJoined", 
    "onPreQueueLeft", 
    "onUnitBrowserModeLeft", 
    "onUnitCreationFailure", 
    "onUnitIntroModeJoined", 
    "onUnitIntroModeLeft", 
    "onVehicleClientStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.ctrl_events._PrbCtrlEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.ctrl_events._PrbCtrlEvents"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.ctrl_events - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.prb_control.ctrl_events._PrbCtrlEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.ctrl_events._PrbCtrlEvents - **DECLARES_METHOD** -> gui.prb_control.ctrl_events._PrbCtrlEvents.clear (Runtime class dictionary)