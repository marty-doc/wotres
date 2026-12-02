# invites

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/invites
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:01

## Objects

### invites

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/invites.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Enumeration", 
    "INVITE_STATUS", 
    "INVITE_TYPES", 
    "_g_defaultInviteConfig", 
    "_g_invitesConfig", 
    "absolute_import", 
    "getInviteConfig"
  ]
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "invites.Enumeration"
}

**Additional Topics:** Social Features and Communication

### invites.getInviteConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inviteTypeIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

## Relationships

- invites.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration.keys (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration.of (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration.all (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration.lookup (Runtime class dictionary)
- invites.Enumeration - **DECLARES_METHOD** -> invites.Enumeration.inject (Runtime class dictionary)