# gui.prb_control.storages.winback_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.storages.winback_storage
- **Objects:** 28
- **Updated:** 2026-12-02 11:15:50

## Objects

### gui.prb_control.storages.winback_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/storages/winback_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IWinbackController", 
    "SessionStorage", 
    "WinbackStorage", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.storages.winback_storage.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.storages.winback_storage.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.prb_control.storages.winback_storage.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.prb_control.storages.winback_storage.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.prb_control.storages.winback_storage.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.storages.winback_storage.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.prb_control.storages.winback_storage.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.prb_control.storages.winback_storage.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.storages.winback_storage.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.prb_control.storages.winback_storage.SessionStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.SessionStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.SessionStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.SessionStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.winback_storage.SessionStorage.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.storages.winback_storage.SessionStorage.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.SessionStorage.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.SessionStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.WinbackStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_WinbackStorage__winbackController", 
    "_determineSelection", 
    "isModeAvailable", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.WinbackStorage._determineSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

**Additional Topics:** User Interface

### gui.prb_control.storages.winback_storage.WinbackStorage.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.storages.winback_storage.WinbackStorage.isModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.storages.winback_storage.WinbackStorage"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- gui.prb_control.storages.winback_storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.storages.winback_storage.WinbackStorage - **INHERITS** -> gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- gui.prb_control.storages.winback_storage.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.WinbackStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.WinbackStorage.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.WinbackStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.WinbackStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **INHERITS** -> gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage.suspend (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage.clear (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage._determineSelection (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.SessionStorage - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.SessionStorage.release (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isFinished (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.storages.winback_storage.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.getQuestType (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.storages.winback_storage.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isEnabled (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.storages.winback_storage.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.prb_control.storages.winback_storage.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.storages.winback_storage.IWinbackController.isProgressionAvailable (Runtime class dictionary)