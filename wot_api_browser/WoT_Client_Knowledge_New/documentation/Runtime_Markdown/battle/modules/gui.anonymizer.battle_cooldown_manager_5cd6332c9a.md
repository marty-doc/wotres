# gui.anonymizer.battle_cooldown_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.anonymizer.battle_cooldown_manager
- **Objects:** 22
- **Updated:** 2026-12-02 11:03:49

## Objects

### gui.anonymizer.battle_cooldown_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/anonymizer/battle_cooldown_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleCooldownManager", 
    "I18nActionID", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.I18nActionID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "actionID", 
    "getI18nName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.I18nActionID.getI18nName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.I18nActionID.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.anonymizer.battle_cooldown_manager.REQUEST_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.I18nActionID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.I18nActionID - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.I18nActionID.getI18nName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.I18nActionID - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.I18nActionID.getName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.reset (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.validate (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.process (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager - **DECLARES_METHOD** -> gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)