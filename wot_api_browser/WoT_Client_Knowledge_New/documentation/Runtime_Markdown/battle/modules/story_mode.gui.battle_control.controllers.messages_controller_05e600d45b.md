# story_mode.gui.battle_control.controllers.messages_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.controllers.messages_controller
- **Objects:** 34
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.battle_control.controllers.messages_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleMessagesController", 
    "BattleMessagesPlayer", 
    "BattleReplay", 
    "StoryModeBattleMessagesController", 
    "StoryModeBattleMessagesPlayer", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleMessagesController__getDamageInfo", 
    "_BattleMessagesController__getEntityString", 
    "_BattleMessagesController__getEntityStringDeathZone", 
    "_BattleMessagesController__getKillInfo", 
    "_BattleMessagesController__initSpecEntityStringFuncsByCode", 
    "_BattleMessagesController__specEntityStringByCode", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_attackReasonCodes", 
    "_battleCtx", 
    "_buffer", 
    "_eManager", 
    "_getAttackReasonCodes", 
    "_getEntityType", 
    "_isUIPopulated", 
    "getControllerID", 
    "onShowDestructibleEntityMessageByCode", 
    "onShowPlayerMessageByCode", 
    "onShowPlayerMessageByKey", 
    "onShowVehicleErrorByKey", 
    "onShowVehicleMessageByCode", 
    "onShowVehicleMessageByKey", 
    "onUIPopulated", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getDamageInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, code, entityID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getKillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getAttackReasonCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.onUIPopulated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMessagesPlayer__onWatcherNotify", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showInfoMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showAllyHitMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showInfoMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleDamageInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleKilledMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, destructibleID, attackerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, BigWorld Engine, Damage and Destruction

## Relationships

- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.getControllerID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityString (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.onUIPopulated (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getKillInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getEntityType (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleError (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getAttackReasonCodes (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showInfoMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleError (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController - **INHERITS** -> gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController - **DECLARES_METHOD** -> story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller - **IMPORTS** -> BattleReplay (Runtime module namespace reference)