# grinch.gui.impl.lobby.post_battle.post_battle_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.impl.lobby.post_battle.post_battle_view
- **Objects:** 193
- **Updated:** 2026-12-02 11:00:30

## Objects

### grinch.gui.impl.lobby.post_battle.post_battle_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/post_battle/post_battle_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "BattleResultsEnv", 
    "GRINCH_LOCK_SOURCE_NAME", 
    "IBattleResultsService", 
    "IS_DEVELOPMENT", 
    "MODIFIERS_QUEST_REGEX", 
    "PLAYER_TEAMS", 
    "PLAYER_VEHICLE_TYPES", 
    "PlayerActionsView", 
    "PostBattleView", 
    "PostBattleViewModel", 
    "R", 
    "ScoreItemModel", 
    "ScorePlayerModel", 
    "ScoreTypeEnum", 
    "TeamColorEnum", 
    "TeamPlaceIconEnum", 
    "Teams", 
    "VehicleRoleStr", 
    "VehicleTypeEnum", 
    "ViewFlags", 
    "ViewSettings", 
    "Waiting", 
    "_NO_PLATOON", 
    "_SCORING_TO_KEY", 
    "_TANK_TO_ASSIST_POINTS", 
    "_TANK_TO_ROLE", 
    "_TEAMS_TO_ENUM_VALUE", 
    "_TEAM_PLACE_TO_ORDINAL_NUMBER", 
    "absolute_import", 
    "calculatePrize", 
    "dependency", 
    "first", 
    "getDailyModifiersQuest", 
    "getGrinchPostBattleUIDataPacker", 
    "getVehicleClass", 
    "getWeekendQuests", 
    "lockNotificationManager", 
    "re", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.GRINCH_LOCK_SOURCE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchNotificationLockSource

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_PlayerActionsView__connectionMgr", 
    "_PlayerActionsView__platoonCtrl", 
    "_PlayerActionsView__userStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canActOnPlayer", 
    "_canSendPlatoonInvite", 
    "_finalize", 
    "_getEvents", 
    "_getUserName", 
    "_isInGrinchPlatoon", 
    "_iterateTeamsPlayers", 
    "_onLoading", 
    "_onUserActionReceived", 
    "_updatePlayersState", 
    "addFriend", 
    "blockPlayer", 
    "canInviteToPlatoon", 
    "inviteToPlatoon", 
    "isBlocked", 
    "isFriend", 
    "onPrbEntitySwitched", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayersListChanged", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "removeFriend", 
    "showPlayerServiceRecord", 
    "unblockPlayer", 
    "writeMessage"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canActOnPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canSendPlatoonInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._isInGrinchPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._iterateTeamsPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._updatePlayersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.blockPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.canInviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.inviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.showPlayerServiceRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.unblockPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.writeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_PostBattleView__battleResults", 
    "_PostBattleView__getQuests", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleResultsData", 
    "_createScoreModel", 
    "_fillModel", 
    "_fillPlayerModel", 
    "_fillQuests", 
    "_fillScoreList", 
    "_getCommonData", 
    "_getEvents", 
    "_getPlayerData", 
    "_getReusableData", 
    "_getVehicleByPlayerName", 
    "_getVehiclesByTeam", 
    "_iterateTeamsPlayers", 
    "_onClose", 
    "_onLoaded", 
    "_onLoading", 
    "_onSelectedPlayerChange", 
    "_setBattleOverTimestamp", 
    "_setBattleResult", 
    "_setPlayersList", 
    "refreshView", 
    "viewModel"
  ], 
  "bases": [
    "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._PostBattleView__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._createScoreModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scoringType, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillPlayerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerModel, vehicleData, playerSquadIndex, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillScoreList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getReusableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehicleByPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehiclesByTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._iterateTeamsPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onSelectedPlayerChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleOverTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalProgressionPointsEarned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setPlayersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.refreshView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_initialize", 
    "currentPlayer", 
    "getBattleOverTimestamp", 
    "getBattleScoreCoins", 
    "getClassBonusCoins", 
    "getCurrentPlayerType", 
    "getCyanPlayers", 
    "getCyanPlayersType", 
    "getDailyQuests", 
    "getDailyQuestsType", 
    "getMagentaPlayers", 
    "getMagentaPlayersType", 
    "getPlayerPlace", 
    "getSelectedPlayerScoreItems", 
    "getSelectedPlayerScoreItemsType", 
    "getTeamColor", 
    "getTeamOrder", 
    "getTeamOrderType", 
    "getTeamPlace", 
    "getTotalCoinsEarned", 
    "getYellowPlayers", 
    "getYellowPlayersType", 
    "onAddFriend", 
    "onBlockPlayer", 
    "onClose", 
    "onInviteToPlatoon", 
    "onRemoveFriend", 
    "onSelectedPlayerChange", 
    "onShowPlayerServiceRecord", 
    "onUnblockPlayer", 
    "onWriteMessage", 
    "setBattleOverTimestamp", 
    "setBattleScoreCoins", 
    "setClassBonusCoins", 
    "setCyanPlayers", 
    "setDailyQuests", 
    "setMagentaPlayers", 
    "setPlayerPlace", 
    "setSelectedPlayerScoreItems", 
    "setTeamColor", 
    "setTeamOrder", 
    "setTeamPlace", 
    "setTotalCoinsEarned", 
    "setYellowPlayers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.currentPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleOverTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleScoreCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getClassBonusCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCurrentPlayerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getPlayerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTotalCoinsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayersType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleOverTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleScoreCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setClassBonusCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setCyanPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setDailyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setMagentaPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setPlayerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setSelectedPlayerScoreItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTotalCoinsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setYellowPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getScore", 
    "getType", 
    "setScore", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "getCanInviteToPlatoon", 
    "getDatabaseID", 
    "getIsBlocked", 
    "getIsCurrentPlayer", 
    "getIsFriend", 
    "getIsPlayerPlatoon", 
    "getIsSelectedPlayer", 
    "getName", 
    "getPlatoon", 
    "getScore", 
    "getVehicle", 
    "setCanInviteToPlatoon", 
    "setDatabaseID", 
    "setIsBlocked", 
    "setIsCurrentPlayer", 
    "setIsFriend", 
    "setIsPlayerPlatoon", 
    "setIsSelectedPlayer", 
    "setName", 
    "setPlatoon", 
    "setScore", 
    "setVehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getCanInviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsPlayerPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsSelectedPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setCanInviteToPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsCurrentPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsPlayerPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsSelectedPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ABILITYASSIST", 
    "BASEDEFENDED", 
    "DAMAGECAUSED", 
    "DELIVERED", 
    "DESTROYED", 
    "RAM", 
    "SPOTANDDAMAGEASSIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CYAN", 
    "MAGENTA", 
    "YELLOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "NONE", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Teams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Teams._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Teams"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleRoleStr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view._NO_PLATOON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.calculatePrize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.getDailyModifiersQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.getGrinchPostBattleUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.post_battle.post_battle_view.getVehicleClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### grinch.gui.impl.lobby.post_battle.post_battle_view.getWeekendQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.lobby.post_battle.post_battle_view.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

## Relationships

- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.getType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreItemModel.setType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.fini (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestResults (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.postResult (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.init (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Teams - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Teams - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Teams._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.cancelCallback (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isOpened (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.rollback (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.show (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isResumeLocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.snapshort (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.close (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.hide (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.resume (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isSuspended (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.isVisible (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.suspend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting.getWaitingView (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.inviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.canInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canActOnPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayerAdded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbEntity (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.writeMessage (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitMembersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._isInGrinchPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.unblockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onUserActionReceived (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onPrbEntitySwitched (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._canSendPlatoonInvite (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.removeFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.showPlayerServiceRecord (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.prbDispatcher (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getUserName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.onUnitPlayersListChanged (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.addFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.isBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._updatePlayersState (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PlayerActionsView.blockPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.stop (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv.start (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleRoleStr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScoreTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.VehicleTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **INHERITS** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._PostBattleView__getQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onClose (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setPlayersList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillScoreList (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getReusableData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getEvents (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onSelectedPlayerChange (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._iterateTeamsPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getCommonData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._fillPlayerModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._createScoreModel (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._setBattleResult (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView.refreshView (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehiclesByTeam (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getPlayerData (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._onLoaded (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleView._getVehicleByPlayerName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTotalCoinsEarned (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setMagentaPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTotalCoinsEarned (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setPlayerPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleScoreCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItemsType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamColor (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamColor (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setYellowPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setDailyQuests (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrder (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getMagentaPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setClassBonusCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getYellowPlayersType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getTeamOrderType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCurrentPlayerType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setCyanPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getDailyQuestsType (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleOverTimestamp (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setSelectedPlayerScoreItems (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setBattleScoreCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getClassBonusCoins (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getSelectedPlayerScoreItems (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.setTeamOrder (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getCyanPlayers (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.currentPlayer (Runtime property descriptor)
- grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.PostBattleViewModel.getPlayerPlace (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.TeamColorEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view - **IMPORTS** -> re (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsBlocked (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getDatabaseID (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsPlayerPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getVehicle (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsSelectedPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getCanInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setVehicle (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsFriend (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setDatabaseID (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsCurrentPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsSelectedPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setCanInviteToPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setScore (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getIsCurrentPlayer (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getName (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.setIsPlayerPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.ScorePlayerModel.getPlatoon (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.post_battle.post_battle_view.TeamPlaceIconEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.post_battle.post_battle_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.post_battle.post_battle_view - **IMPORTS** -> typing (Runtime module namespace reference)