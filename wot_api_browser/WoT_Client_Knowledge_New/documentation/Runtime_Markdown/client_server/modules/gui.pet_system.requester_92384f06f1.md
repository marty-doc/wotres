# gui.pet_system.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.pet_system.requester
- **Objects:** 41
- **Updated:** 2026-12-02 11:14:51

## Objects

### gui.pet_system.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "INVALID_EVENT_ID", 
    "INVALID_PET_ID", 
    "IPetSystemRequester", 
    "PETS_SYSTEM_PDATA_KEY", 
    "PS_PDATA_KEYS", 
    "PetRequesterRequester", 
    "PetStateBehavior", 
    "_logger", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.pet_system.requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.pet_system.requester.INVALID_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.pet_system.requester.INVALID_PET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getActiveEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.pet_system.requester.IPetSystemRequester.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getFirstClickedSynergyPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.getUnlockedPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.IPetSystemRequester.isPetUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.IPetSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PETS_SYSTEM_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pets_system

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PS_PDATA_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_BONUS", 
    "ACTIVE_EVENT", 
    "ACTIVE_PETID", 
    "ACTIVE_STATE_BEHAVIOR", 
    "APPLIED_BONUSES", 
    "BONUS", 
    "EVENTS_DATA", 
    "SELECTED_NAME", 
    "STORAGE", 
    "SYNERGY_FIRST_CLICK", 
    "SYNERGY_LEVEL", 
    "SYNERGY_POINTS", 
    "SYNERGY_STORAGE", 
    "UNLOCKED_PETS_IDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetRequesterRequester__getSynergyStorage", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getActiveBonus", 
    "getActiveEventID", 
    "getActivePetID", 
    "getAppliedBonusCount", 
    "getBonuses", 
    "getFirstClickedSynergyPets", 
    "getSelectedName", 
    "getStateBehavior", 
    "getSynergyLevel", 
    "getSynergyPoints", 
    "getUnlockedPetIDs", 
    "isPetUnlocked"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IPetSystemRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester._PetRequesterRequester__getSynergyStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.pet_system.requester.PetRequesterRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getActiveBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getActiveEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.pet_system.requester.PetRequesterRequester.getActivePetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getAppliedBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getFirstClickedSynergyPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.getUnlockedPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetRequesterRequester.isPetUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.requester.PetRequesterRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester.PetStateBehavior

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.pet_system.requester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

## Relationships

- gui.pet_system.requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.pet_system.requester.PS_PDATA_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.requester.PetStateBehavior - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.requester.IPetSystemRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getActiveEventID (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getSelectedName (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getStateBehavior (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getBonuses (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getActivePetID (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.isPetUnlocked (Runtime class dictionary)
- gui.pet_system.requester.IPetSystemRequester - **DECLARES_METHOD** -> gui.pet_system.requester.IPetSystemRequester.getActiveBonus (Runtime class dictionary)
- gui.pet_system.requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.pet_system.requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.pet_system.requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.pet_system.requester.PetRequesterRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.pet_system.requester.PetRequesterRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IPetSystemRequester (Runtime class __bases__)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getActiveEventID (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.isPetUnlocked (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getAppliedBonusCount (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getUnlockedPetIDs (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getStateBehavior (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getBonuses (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getActivePetID (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester._requestCache (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getFirstClickedSynergyPets (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getSelectedName (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester._PetRequesterRequester__getSynergyStorage (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester._preprocessValidData (Runtime class dictionary)
- gui.pet_system.requester.PetRequesterRequester - **DECLARES_METHOD** -> gui.pet_system.requester.PetRequesterRequester.getActiveBonus (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.pet_system.requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.pet_system.requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.pet_system.requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.pet_system.requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.pet_system.requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.pet_system.requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)