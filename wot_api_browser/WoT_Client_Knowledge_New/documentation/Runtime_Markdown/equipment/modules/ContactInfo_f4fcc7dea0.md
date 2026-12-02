# ContactInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ContactInfo
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:47

## Objects

### ContactInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ContactInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ContactInfo", 
    "Settings", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### ContactInfo.ContactInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "KEY_EMAIL", 
    "KEY_HOST", 
    "KEY_PASSWORD", 
    "KEY_REMEMBER", 
    "KEY_USER", 
    "_ContactInfo__checkLoginDataSection", 
    "getLoginDataSection", 
    "readLocalLoginData", 
    "writeLocalLoginData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ContactInfo.ContactInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### ContactInfo.ContactInfo.getLoginDataSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ContactInfo.ContactInfo"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### ContactInfo.ContactInfo.readLocalLoginData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ContactInfo.ContactInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### ContactInfo.ContactInfo.writeLocalLoginData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ContactInfo.ContactInfo"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

## Relationships

- ContactInfo - **IMPORTS** -> Settings (Runtime module namespace reference)
- ContactInfo.ContactInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ContactInfo.ContactInfo - **DECLARES_METHOD** -> ContactInfo.ContactInfo.getLoginDataSection (Runtime class dictionary)
- ContactInfo.ContactInfo - **DECLARES_METHOD** -> ContactInfo.ContactInfo.readLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo - **DECLARES_METHOD** -> ContactInfo.ContactInfo.writeLocalLoginData (Runtime class dictionary)
- ContactInfo.ContactInfo - **DECLARES_METHOD** -> ContactInfo.ContactInfo._ContactInfo__checkLoginDataSection (Runtime class dictionary)