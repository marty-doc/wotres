# account_helpers.pet_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.pet_system
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.pet_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/pet_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountCommands", 
    "PETS_SYSTEM_PDATA_KEY", 
    "PetSystem", 
    "SYNERGY_POINTS_TYPE", 
    "SYNERGY_POINTS_TYPE_TO_IDX", 
    "_getProxy", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PETS_SYSTEM_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pets_system

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PetSystem__onGetCacheResponse", 
    "activateEventDev", 
    "addFirstClickSynergy", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "getCache", 
    "interactWithEvent", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "selectActiveBonus", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem._PetSystem__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### account_helpers.pet_system.PetSystem.activateEventDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### account_helpers.pet_system.PetSystem.addFirstClickSynergy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.addPetDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.buyPet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.interactWithEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### account_helpers.pet_system.PetSystem.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.selectActiveBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.selectPetName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.PetSystem.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.pet_system.PetSystem"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### account_helpers.pet_system.SYNERGY_POINTS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "EVENT_INTERACTION", 
    "FIRST_CLICK", 
    "SERVER_ONLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system._getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### account_helpers.pet_system.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

## Relationships

- account_helpers.pet_system.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system.PetSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.selectActiveBonus (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.addFirstClickSynergy (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.interactWithEvent (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.buyPet (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem._PetSystem__onGetCacheResponse (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.selectPetStateBehavior (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.getCache (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.selectPetName (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.addSynergyDev (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.synchronize (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.selectActivePet (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.addPetDev (Runtime class dictionary)
- account_helpers.pet_system.PetSystem - **DECLARES_METHOD** -> account_helpers.pet_system.PetSystem.activateEventDev (Runtime class dictionary)
- account_helpers.pet_system - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.pet_system.SYNERGY_POINTS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.pet_system - **IMPORTS** -> typing (Runtime module namespace reference)