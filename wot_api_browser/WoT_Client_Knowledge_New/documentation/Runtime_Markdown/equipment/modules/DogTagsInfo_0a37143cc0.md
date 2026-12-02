# DogTagsInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/DogTagsInfo
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:49

## Objects

### DogTagsInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DogTagsInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DogTagsInfo", 
    "Event", 
    "absolute_import", 
    "typing"
  ]
}

### DogTagsInfo.DogTagsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onLeaveWorld", 
    "setSlice_usedDogTagsComponents"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### DogTagsInfo.DogTagsInfo.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DogTagsInfo.DogTagsInfo"
}

### DogTagsInfo.DogTagsInfo.setSlice_usedDogTagsComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changePath, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DogTagsInfo.DogTagsInfo"
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- DogTagsInfo.DogTagsInfo - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DogTagsInfo.DogTagsInfo - **DECLARES_METHOD** -> DogTagsInfo.DogTagsInfo.onLeaveWorld (Runtime class dictionary)
- DogTagsInfo.DogTagsInfo - **DECLARES_METHOD** -> DogTagsInfo.DogTagsInfo.setSlice_usedDogTagsComponents (Runtime class dictionary)
- DogTagsInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- DogTagsInfo - **IMPORTS** -> Event (Runtime module namespace reference)
- DogTagsInfo - **IMPORTS** -> typing (Runtime module namespace reference)