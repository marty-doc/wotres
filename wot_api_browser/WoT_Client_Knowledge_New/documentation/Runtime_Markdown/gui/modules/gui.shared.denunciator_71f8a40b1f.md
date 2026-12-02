# gui.shared.denunciator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.shared.denunciator
- **Objects:** 131
- **Updated:** 2026-12-02 11:16:25

## Objects

### gui.shared.denunciator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/denunciator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleDenunciator", 
    "BigWorld", 
    "DENUNCIATIONS", 
    "DENUNCIATIONS_MAP", 
    "Denunciator", 
    "IBattleSessionProvider", 
    "IItemsCache", 
    "LOG_ERROR", 
    "LobbyDenunciator", 
    "MENU", 
    "MessengerEntry", 
    "MessengerStorageDescriptor", 
    "PlayerCtxStorage", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_settings", 
    "i18n"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.BattleDenunciator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getArenaUniqueID", 
    "getDenunciationsLeft", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.shared.denunciator.Denunciator"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.BattleDenunciator._getViolatorKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.BattleDenunciator._makeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.shared.denunciator.BattleDenunciator.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.BattleDenunciator.getDenunciationsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.BattleDenunciator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.DENUNCIATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "APPEAL", 
    "BOT", 
    "ENEMY_ORDER", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY", 
    "ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getDenunciationsLeft", 
    "isAppealsEnabled", 
    "isAppealsForTopicEnabled", 
    "makeAppeal", 
    "playerCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator._getViolatorKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator._makeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.shared.denunciator.Denunciator.getDenunciationsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator.isAppealsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator.isAppealsForTopicEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.Denunciator.makeAppeal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, userName, topic, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.Denunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.shared.denunciator.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.shared.denunciator.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.shared.denunciator.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

### gui.shared.denunciator.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.shared.denunciator.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.shared.denunciator.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.shared.denunciator.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.denunciator.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.denunciator.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.shared.denunciator.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.LobbyDenunciator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getViolatorKind", 
    "_makeNotification", 
    "getDenunciationsLeft", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.denunciator.Denunciator"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.LobbyDenunciator._getViolatorKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.LobbyDenunciator._makeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.shared.denunciator.LobbyDenunciator.getDenunciationsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.LobbyDenunciator"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.shared.denunciator.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.shared.denunciator.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.shared.denunciator.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.shared.denunciator.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.denunciator.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.denunciator.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.shared.denunciator.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.denunciator.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.shared.denunciator.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.shared.denunciator.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### gui.shared.denunciator.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### gui.shared.denunciator.PlayerCtxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.shared.denunciator.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### gui.shared.denunciator.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.shared.denunciator.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.denunciator.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.denunciator.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.denunciator.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.denunciator.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.shared.denunciator.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration

### gui.shared.denunciator.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.denunciator.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.shared.denunciator.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.clear (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- gui.shared.denunciator.PlayerCtxStorage - **DECLARES_METHOD** -> gui.shared.denunciator.PlayerCtxStorage.isBanned (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator - **INHERITS** -> gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.shared.denunciator.BattleDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.BattleDenunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.BattleDenunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.BattleDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator.BattleDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.BattleDenunciator.getArenaUniqueID (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator - **INHERITS** -> gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.shared.denunciator.LobbyDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.LobbyDenunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.LobbyDenunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.LobbyDenunciator - **DECLARES_METHOD** -> gui.shared.denunciator.LobbyDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.denunciator - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.denunciator.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.shared.denunciator.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.shared.denunciator.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.shared.denunciator - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.denunciator.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.shared.denunciator.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.shared.denunciator.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.shared.denunciator.DENUNCIATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.shared.denunciator.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.header_level (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.nations (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.tank_params (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.contextmenu (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.tankmen (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.denunciation (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.datetime_months (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.classesShort (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.levels_roman (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.levels (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.denunciator.MENU - **DECLARES_METHOD** -> gui.shared.denunciator.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.denunciator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.denunciator.Denunciator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator._getViolatorKind (Runtime class dictionary)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator.isAppealsEnabled (Runtime class dictionary)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator.isAppealsForTopicEnabled (Runtime class dictionary)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator.makeAppeal (Runtime class dictionary)
- gui.shared.denunciator.Denunciator - **DECLARES_METHOD** -> gui.shared.denunciator.Denunciator._makeNotification (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.start (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.shared.denunciator.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.shared.denunciator.IBattleSessionProvider - **DECLARES_METHOD** -> gui.shared.denunciator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.denunciator.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.denunciator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.denunciator.IItemsCache.items (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.denunciator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.denunciator.IItemsCache - **DECLARES_METHOD** -> gui.shared.denunciator.IItemsCache.update (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache - **DECLARES_METHOD** -> gui.shared.denunciator.IItemsCache.fini (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache - **DECLARES_METHOD** -> gui.shared.denunciator.IItemsCache.init (Runtime class dictionary)
- gui.shared.denunciator.IItemsCache - **DECLARES_METHOD** -> gui.shared.denunciator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.denunciator - **IMPORTS** -> BigWorld (Runtime module namespace reference)