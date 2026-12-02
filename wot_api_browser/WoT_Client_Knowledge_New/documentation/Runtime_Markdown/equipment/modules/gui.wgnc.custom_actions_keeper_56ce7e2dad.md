# gui.wgnc.custom_actions_keeper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.custom_actions_keeper
- **Objects:** 5
- **Updated:** 2026-12-02 11:18:03

## Objects

### gui.wgnc.custom_actions_keeper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/custom_actions_keeper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CustomActionsKeeper"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CustomActionsKeeper__actions", 
    "getAction", 
    "invoke", 
    "registerAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
}

**Additional Topics:** User Interface

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actor, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
}

**Additional Topics:** User Interface

### gui.wgnc.custom_actions_keeper.CustomActionsKeeper.registerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actionId, actionHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.custom_actions_keeper.CustomActionsKeeper"
}

**Additional Topics:** User Interface

## Relationships

- gui.wgnc.custom_actions_keeper.CustomActionsKeeper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.custom_actions_keeper.CustomActionsKeeper.getAction (Runtime class dictionary)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.custom_actions_keeper.CustomActionsKeeper.invoke (Runtime class dictionary)
- gui.wgnc.custom_actions_keeper.CustomActionsKeeper - **DECLARES_METHOD** -> gui.wgnc.custom_actions_keeper.CustomActionsKeeper.registerAction (Runtime class dictionary)