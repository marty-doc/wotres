# items.special_crew

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.special_crew
- **Objects:** 28
- **Updated:** 2026-12-02 11:20:17

## Objects

### items.special_crew

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/special_crew.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CustomCrew", 
    "CustomSkills", 
    "EMPTY_STRING", 
    "LOG_WARNING", 
    "SPECIAL_CREW_TAG", 
    "_isCrewCompleted", 
    "absolute_import", 
    "getNationGroups", 
    "getTankmenWithTag", 
    "hasTagInTankmenGroup", 
    "isDarjeelingCrewCompleted", 
    "isErwinCrewCompleted", 
    "isHW25Crew", 
    "isHW25CrewCNCompleted", 
    "isHW25CrewCompleted", 
    "isMihoCrewCompleted", 
    "isMikaCrewCompleted", 
    "isNakajimaCrewCompleted", 
    "isWitchesCrew", 
    "isWitchesCrewCompleted", 
    "isYhaCrewCompleted", 
    "typing", 
    "unpackCrewParams", 
    "viewkeys"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.CustomCrew

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "OFFSPRING", 
    "SABATON", 
    "TAG_MAP", 
    "WITCHES", 
    "YHA", 
    "getCrewName", 
    "getTankmanCrewName", 
    "hasTagInTankmen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.CustomCrew.getCrewName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.special_crew.CustomCrew"
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.CustomCrew.getTankmanCrewName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.special_crew.CustomCrew"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.special_crew.CustomCrew.hasTagInTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.special_crew.CustomCrew"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.special_crew.CustomSkills

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CUSTOM_CREW_MAP", 
    "OFFSPRING_BROTHERHOOD", 
    "SABATON_BROTHERHOOD", 
    "WITCHES_BROTHERHOOD", 
    "YHA_BROTHERHOOD", 
    "_getCustomSkill", 
    "getCustomSkill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.CustomSkills._getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillName, customCrewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.special_crew.CustomSkills"
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.CustomSkills.getCustomSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.special_crew.CustomSkills"
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### items.special_crew.SPECIAL_CREW_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL", 
    "DARJEELING_CREW", 
    "HIPPO_CREW", 
    "HW25_CREW", 
    "HW25_CREW_CN", 
    "LEOPON_CREW", 
    "MIHO", 
    "MIKA_CREW", 
    "OFFSPRING", 
    "SABATON", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.special_crew._isCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.getNationGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.getTankmenWithTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.special_crew.hasTagInTankmenGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.special_crew.isDarjeelingCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isErwinCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isHW25Crew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isHW25CrewCNCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isHW25CrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isMihoCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isMikaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isNakajimaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isWitchesCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isWitchesCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.isYhaCrewCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, tankmenGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.unpackCrewParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.special_crew.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.special_crew.CustomSkills - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.special_crew.CustomSkills - **DECLARES_METHOD** -> items.special_crew.CustomSkills._getCustomSkill (Runtime class dictionary)
- items.special_crew.CustomSkills - **DECLARES_METHOD** -> items.special_crew.CustomSkills.getCustomSkill (Runtime class dictionary)
- items.special_crew.CustomCrew - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.special_crew.CustomCrew - **DECLARES_METHOD** -> items.special_crew.CustomCrew.getCrewName (Runtime class dictionary)
- items.special_crew.CustomCrew - **DECLARES_METHOD** -> items.special_crew.CustomCrew.hasTagInTankmen (Runtime class dictionary)
- items.special_crew.CustomCrew - **DECLARES_METHOD** -> items.special_crew.CustomCrew.getTankmanCrewName (Runtime class dictionary)
- items.special_crew.SPECIAL_CREW_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.special_crew - **IMPORTS** -> typing (Runtime module namespace reference)