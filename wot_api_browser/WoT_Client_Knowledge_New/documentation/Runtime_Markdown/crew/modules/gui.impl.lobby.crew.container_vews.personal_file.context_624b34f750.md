# gui.impl.lobby.crew.container_vews.personal_file.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.personal_file.context
- **Objects:** 21
- **Updated:** 2026-12-02 11:11:18

## Objects

### gui.impl.lobby.crew.container_vews.personal_file.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/personal_file/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "PersonalFileViewContext", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "getTmanNewSkillCount", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getRetrainPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.retrainPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanNativeVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.voiceoverParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_availableSkillsCount", 
    "_calcSkillsCountAndLevel", 
    "_lastSkillLevel", 
    "_skillAnimationsSkipped", 
    "availableSkillsCount", 
    "getInstalledBooster", 
    "hasDropSkillDiscount", 
    "hasIncreaseDiscount", 
    "lastSkillLevel", 
    "resetDisabled", 
    "skillAnimationsSkipped", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext._calcSkillsCountAndLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.availableSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.getInstalledBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasDropSkillDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasIncreaseDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.resetDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.skillAnimationsSkipped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.SKILL_EFFICIENCY_UNTRAINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.context.getTmanNewSkillCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.getInstalledBooster (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasDropSkillDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.skillAnimationsSkipped (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext._calcSkillsCountAndLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.resetDisabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.hasIncreaseDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.PersonalFileViewContext.availableSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)