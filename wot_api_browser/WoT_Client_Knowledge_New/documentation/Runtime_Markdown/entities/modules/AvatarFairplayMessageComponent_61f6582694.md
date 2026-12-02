# AvatarFairplayMessageComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarFairplayMessageComponent
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarFairplayMessageComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarFairplayMessageComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "AFK_WARNING_MESSAGE_SOUND", 
    "AvatarFairplayMessageComponent", 
    "ClientActionTemplateMessage", 
    "DynamicScriptComponent", 
    "SoundGroups", 
    "_logger", 
    "absolute_import", 
    "g_messengerEvents", 
    "logging", 
    "showAFKWarningInWindowsBar"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent.AFK_WARNING_MESSAGE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

afk_warning_message

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Logging and Diagnostics

### AvatarFairplayMessageComponent.AvatarFairplayMessageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "showWarningMessage"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent.AvatarFairplayMessageComponent.showWarningMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarFairplayMessageComponent.AvatarFairplayMessageComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### AvatarFairplayMessageComponent.ClientActionTemplateMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTemplateKey"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent.ClientActionTemplateMessage.getTemplateKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarFairplayMessageComponent.ClientActionTemplateMessage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarFairplayMessageComponent._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### AvatarFairplayMessageComponent.showAFKWarningInWindowsBar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

## Relationships

- AvatarFairplayMessageComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarFairplayMessageComponent.DynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- AvatarFairplayMessageComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarFairplayMessageComponent.AvatarFairplayMessageComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarFairplayMessageComponent.AvatarFairplayMessageComponent - **DECLARES_METHOD** -> AvatarFairplayMessageComponent.AvatarFairplayMessageComponent.showWarningMessage (Runtime class dictionary)
- AvatarFairplayMessageComponent.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarFairplayMessageComponent.ClientActionTemplateMessage - **INHERITS** -> messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- AvatarFairplayMessageComponent.ClientActionTemplateMessage - **DECLARES_METHOD** -> AvatarFairplayMessageComponent.ClientActionTemplateMessage.getTemplateKey (Runtime class dictionary)
- AvatarFairplayMessageComponent - **IMPORTS** -> SoundGroups (Runtime module namespace reference)