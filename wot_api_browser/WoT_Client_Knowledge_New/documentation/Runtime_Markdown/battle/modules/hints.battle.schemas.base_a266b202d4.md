# hints.battle.schemas.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints.battle.schemas.base
- **Objects:** 99
- **Updated:** 2026-12-02 11:18:23

## Objects

### hints.battle.schemas.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/hints/battle/schemas/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "CHMHistoryType", 
    "CHMLifecycleType", 
    "CHMSoundType", 
    "CHMTextType", 
    "CHMType", 
    "CHMVisualType", 
    "ClientHintHistoryModel", 
    "ClientHintHistorySchema", 
    "ClientHintLifecycleModel", 
    "ClientHintModel", 
    "ClientHintSchema", 
    "ClientHintSoundModel", 
    "ClientHintSoundSchema", 
    "ClientHintTextModel", 
    "ClientHintTextSchema", 
    "ClientHintVisualModel", 
    "ClientHintVisualSchema", 
    "CommonHintModel", 
    "CommonHintSchema", 
    "DEFAULT_COOLDOWN_TIME", 
    "DEFAULT_MIN_SHOW_TIME", 
    "DEFAULT_SHOW_TIME", 
    "DEFAULT_WAIT_TIME", 
    "HMCContextType", 
    "HMCPropsType", 
    "HTML_TEMPLATE_PATH", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "IS_VS_EDITOR", 
    "MIN_SHOW_TIME_LOWER_LIMIT", 
    "MIN_SHOW_TIME_UPPER_LIMIT", 
    "_DEFAULT_DISPLAY_COUNT", 
    "_logger", 
    "absolute_import", 
    "clientHintHistorySchema", 
    "clientHintLifecycleSchema", 
    "clientHintSchema", 
    "clientHintSoundSchema", 
    "clientHintTextSchema", 
    "clientHintVisualSchema", 
    "dependency", 
    "exceptions", 
    "fields", 
    "g_htmlTemplates", 
    "i18n", 
    "logging", 
    "makeHtmlString", 
    "models", 
    "patched_typing", 
    "schemas", 
    "typing", 
    "validate", 
    "validateHintModel", 
    "validateHintTextKey", 
    "validateHintTextModel", 
    "validateHintTextTemplate", 
    "validateLifecycleModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.CHMHistoryType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.CHMLifecycleType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.CHMSoundType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### hints.battle.schemas.base.CHMTextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.CHMType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.CHMVisualType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.ClientHintHistoryModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_reprArgs", 
    "cooldown", 
    "modifyPriority", 
    "perBattleCount", 
    "totalDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintHistoryModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintHistoryModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintHistorySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintLifecycleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "minShowTime", 
    "showTime", 
    "waitTime"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintLifecycleModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintLifecycleModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createVO", 
    "_formatMessage", 
    "_reprArgs", 
    "_sessionProvider", 
    "canBeShown", 
    "createVO", 
    "history", 
    "lifecycle", 
    "sound", 
    "text", 
    "validate", 
    "visual"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintModel", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel._createVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel._formatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel.canBeShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel.createVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Security and Validation

### hints.battle.schemas.base.ClientHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "historySchema", 
    "soundSchema", 
    "textSchema", 
    "visualSchema"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.CommonHintSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createAliveOnly", 
    "_createFx", 
    "_createNotify", 
    "_reprArgs", 
    "aliveOnly", 
    "createAliveOnly", 
    "createFx", 
    "createNotify", 
    "fx", 
    "notify"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel._createAliveOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel._createFx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel._createNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel.createAliveOnly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel.createFx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundModel.createNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintSoundModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintSoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMessage", 
    "_message", 
    "_reprArgs", 
    "highlight", 
    "key", 
    "message", 
    "raw", 
    "template"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.ClientHintTextModel._createMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (raw=, key=, template=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.ClientHintTextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.ClientHintTextModel.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.ClientHintTextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.ClientHintTextSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.ClientHintVisualModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "image"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintVisualModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.ClientHintVisualModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.ClientHintVisualSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### hints.battle.schemas.base.CommonHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_prepare", 
    "_reprArgs", 
    "context", 
    "props", 
    "uniqueName", 
    "validate"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.base.CommonHintModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.base.CommonHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.base.CommonHintModel.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints.battle.schemas.base.CommonHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, gameplayName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints.battle.schemas.base.CommonHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.DEFAULT_COOLDOWN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.DEFAULT_MIN_SHOW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.DEFAULT_SHOW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.DEFAULT_WAIT_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.HMCContextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints.battle.schemas.base.HMCPropsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.HTML_TEMPLATE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

html_templates:battleHints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### hints.battle.schemas.base.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### hints.battle.schemas.base.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### hints.battle.schemas.base.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### hints.battle.schemas.base.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### hints.battle.schemas.base.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### hints.battle.schemas.base.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints.battle.schemas.base.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### hints.battle.schemas.base.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.MIN_SHOW_TIME_LOWER_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.MIN_SHOW_TIME_UPPER_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base._DEFAULT_DISPLAY_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### hints.battle.schemas.base.g_htmlTemplates

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.HtmlTemplatesCache"
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints.battle.schemas.base.validateHintModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints.battle.schemas.base.validateHintTextKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Security and Validation

### hints.battle.schemas.base.validateHintTextModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Security and Validation

### hints.battle.schemas.base.validateHintTextTemplate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Security and Validation

### hints.battle.schemas.base.validateLifecycleModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

## Relationships

- hints.battle.schemas.base.ClientHintTextModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintTextModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintTextModel._createMessage (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintTextModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintTextModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintTextModel - **DECLARES_PROPERTY** -> hints.battle.schemas.base.ClientHintTextModel.message (Runtime property descriptor)
- hints.battle.schemas.base.ClientHintVisualSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- hints.battle.schemas.base.ClientHintTextSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- hints.battle.schemas.base.ClientHintVisualModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintVisualModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintVisualModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintLifecycleModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintLifecycleModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintLifecycleModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel._createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel.createNotify (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel._createFx (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel.createAliveOnly (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel.createFx (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintSoundModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintSoundModel._createNotify (Runtime class dictionary)
- hints.battle.schemas.base - **IMPORTS** -> typing (Runtime module namespace reference)
- hints.battle.schemas.base.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.dynamic (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.battleCache (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.start (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.exit (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.stop (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.shared (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_PROPERTY** -> hints.battle.schemas.base.IBattleSessionProvider.invitations (Runtime property descriptor)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.getCtx (Runtime class dictionary)
- hints.battle.schemas.base.IBattleSessionProvider - **DECLARES_METHOD** -> hints.battle.schemas.base.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)
- hints.battle.schemas.base.ClientHintModel - **INHERITS** -> hints_common.battle.schemas.base.CommonHintModel (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel._createVO (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel.createVO (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel._formatMessage (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel.canBeShown (Runtime class dictionary)
- hints.battle.schemas.base.ClientHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintModel.validate (Runtime class dictionary)
- hints.battle.schemas.base - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- hints.battle.schemas.base.ClientHintHistorySchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints.battle.schemas.base - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints.battle.schemas.base - **EXPOSES_RUNTIME_INSTANCE** -> gui.HtmlTemplatesCache (Instance found in module global namespace)
- hints.battle.schemas.base.ClientHintSoundSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints.battle.schemas.base - **IMPORTS** -> logging (Runtime module namespace reference)
- hints.battle.schemas.base - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints.battle.schemas.base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- hints.battle.schemas.base.ClientHintSchema - **INHERITS** -> hints_common.battle.schemas.base.CommonHintSchema (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintHistoryModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints.battle.schemas.base.ClientHintHistoryModel - **DECLARES_METHOD** -> hints.battle.schemas.base.ClientHintHistoryModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- hints.battle.schemas.base.CommonHintModel - **INHERITS** -> hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints.battle.schemas.base.CommonHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.CommonHintModel._prepare (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintModel - **DECLARES_PROPERTY** -> hints.battle.schemas.base.CommonHintModel.uniqueName (Runtime property descriptor)
- hints.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.CommonHintModel._reprArgs (Runtime class dictionary)
- hints.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints.battle.schemas.base.CommonHintModel.validate (Runtime class dictionary)