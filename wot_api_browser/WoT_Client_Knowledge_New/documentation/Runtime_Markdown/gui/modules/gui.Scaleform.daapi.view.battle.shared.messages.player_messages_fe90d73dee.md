# gui.Scaleform.daapi.view.battle.shared.messages.player_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.messages.player_messages
- **Objects:** 15
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BR_EQUIPMENTS_WITH_MESSAGES", 
    "EQUIPMENT_STAGES", 
    "PlayerMessages", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "fading_messages", 
    "logging", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PlayerMessages__onCombatEquipmentUpdated", 
    "_PlayerMessages__onShowDestructibleEntityMessageByCode", 
    "_PlayerMessages__onShowPlayerMessageByKey", 
    "_addGameListeners", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "_onShowPlayerMessageByCode", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, entityID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._getPostfixFromEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterID, eqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._onShowPlayerMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.messages.player_messages._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.player_messages - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._onShowPlayerMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages.EQUIPMENT_STAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.player_messages.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.player_messages - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)