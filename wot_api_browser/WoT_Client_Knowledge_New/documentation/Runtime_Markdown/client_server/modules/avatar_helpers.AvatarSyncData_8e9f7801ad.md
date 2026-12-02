# avatar_helpers.AvatarSyncData

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/avatar_helpers.AvatarSyncData
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:28

## Objects

### avatar_helpers.AvatarSyncData

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_helpers/AvatarSyncData.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountCommands", 
    "AvatarSyncData", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AvatarSyncData__onSyncResponse", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "setAvatar", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData._AvatarSyncData__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- avatar_helpers.AvatarSyncData - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **DECLARES_METHOD** -> avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **DECLARES_METHOD** -> avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **DECLARES_METHOD** -> avatar_helpers.AvatarSyncData.AvatarSyncData._AvatarSyncData__onSyncResponse (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **DECLARES_METHOD** -> avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData - **DECLARES_METHOD** -> avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer (Runtime class dictionary)