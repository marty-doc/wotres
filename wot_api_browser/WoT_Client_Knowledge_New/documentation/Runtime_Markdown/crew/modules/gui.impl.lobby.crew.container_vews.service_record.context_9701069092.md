# gui.impl.lobby.crew.container_vews.service_record.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.service_record.context
- **Objects:** 12
- **Updated:** 2026-12-02 11:11:22

## Objects

### gui.impl.lobby.crew.container_vews.service_record.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/service_record/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "ServiceRecordViewContext"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext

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

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getRetrainPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.retrainPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanCurrentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanNativeVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.voiceoverParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dossier", 
    "dossier", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.dossier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

## Relationships

- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.dossier (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.context.ServiceRecordViewContext.update (Runtime class dictionary)