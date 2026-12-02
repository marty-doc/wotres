# gui.Scaleform.genConsts.QUESTSPROGRESS

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.genConsts.QUESTSPROGRESS
- **Objects:** 6
- **Updated:** 2026-12-02 11:03:38

## Objects

### gui.Scaleform.genConsts.QUESTSPROGRESS

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/genConsts/QUESTSPROGRESS.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LOG_WARNING", 
    "QUESTSPROGRESS"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.Scaleform.genConsts.QUESTSPROGRESS.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "C_183X63_OPERATION_1", 
    "C_183X63_OPERATION_10", 
    "C_183X63_OPERATION_11", 
    "C_183X63_OPERATION_2", 
    "C_183X63_OPERATION_3", 
    "C_183X63_OPERATION_4", 
    "C_183X63_OPERATION_5", 
    "C_183X63_OPERATION_6", 
    "C_183X63_OPERATION_7", 
    "C_183X63_OPERATION_8", 
    "C_183X63_OPERATION_9", 
    "C_183X63_OPERATION_ENUM", 
    "DONE", 
    "FAILED", 
    "IN_PROGRESS", 
    "LOCKED", 
    "ORANGE_AT_SPG", 
    "ORANGE_ENUM", 
    "ORANGE_HEAVY_TANK", 
    "ORANGE_LIGHT_TANK", 
    "ORANGE_MEDIUM_TANK", 
    "ORANGE_SPG", 
    "QP_DOT", 
    "QUEST_DONE", 
    "QUEST_DONE_PERFECTLY", 
    "QUEST_IN_PROGRESS", 
    "QUEST_NOT_AVAILABLE", 
    "QUEST_ON_PAUSE", 
    "SILVER_AT_SPG", 
    "SILVER_ENUM", 
    "SILVER_HEAVY_TANK", 
    "SILVER_LIGHT_TANK", 
    "SILVER_MEDIUM_TANK", 
    "SILVER_SPG", 
    "WARNING", 
    "getOperationTrackingIcon", 
    "getQPOrangeVehicleType", 
    "getQPSilverVehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getOperationTrackingIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicle Physics and Movement

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPOrangeVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPSilverVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

## Relationships

- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPOrangeVehicleType (Runtime class dictionary)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getQPSilverVehicleType (Runtime class dictionary)
- gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS - **DECLARES_METHOD** -> gui.Scaleform.genConsts.QUESTSPROGRESS.QUESTSPROGRESS.getOperationTrackingIcon (Runtime class dictionary)