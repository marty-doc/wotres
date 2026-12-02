# battle_royale.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.game_control
- **Objects:** 131
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BRProgressionController", 
    "BRProgressionStageHandler", 
    "SYS_MESSAGE_TYPE", 
    "SoftException", 
    "_BRTournament", 
    "_BattleRoyale", 
    "_interface", 
    "absolute_import", 
    "awards_controller", 
    "battle_royale_controller", 
    "battle_royale_tournament_controller", 
    "br_season_provider", 
    "br_vo_controller", 
    "progression_controller", 
    "registerAwardControllerHandler", 
    "registerBRGameControllers", 
    "registerBRProgressionAwardControllers", 
    "registerGameControllers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control.BRProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PREV_POINTS_ACC_SETTINGS_KEY", 
    "PROGRESSION_QUEST_PREFIX", 
    "STORAGE_SECTION_ACC_SETTINGS_KEY", 
    "_getQuestContainer", 
    "progressionToken"
  ], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.BRProgressionController._getQuestContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.BRProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.BRProgressionStageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BRProgressionStageHandler__systemMessages", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### battle_royale.gui.game_control.BRProgressionStageHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.BRProgressionStageHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### battle_royale.gui.game_control.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.game_control._BRTournament

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleRoyaleTournamentController__clear", 
    "_BattleRoyaleTournamentController__clearInternalData", 
    "_BattleRoyaleTournamentController__doSelectRandomPrb", 
    "_BattleRoyaleTournamentController__itemsCache", 
    "_BattleRoyaleTournamentController__joinResult", 
    "_BattleRoyaleTournamentController__leaveResult", 
    "_BattleRoyaleTournamentController__lobbyContext", 
    "_BattleRoyaleTournamentController__notReadyResult", 
    "_BattleRoyaleTournamentController__onClientUpdated", 
    "_BattleRoyaleTournamentController__onCollectPrebattleInvites", 
    "_BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged", 
    "_BattleRoyaleTournamentController__pushErrorSystemMessage", 
    "_BattleRoyaleTournamentController__readyResult", 
    "_BattleRoyaleTournamentController__selectRandom", 
    "_BattleRoyaleTournamentController__tournamentComponent", 
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBattleRoyaleTournamentController"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clearInternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__doSelectRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__joinResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__leaveResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__notReadyResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onCollectPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, autoInvites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__pushErrorSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stringCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__readyResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__selectRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__tournamentComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Entities and Components, User Interface, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.game_control._BRTournament.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BRTournament.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BRTournament"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "MAX_STORED_ARENAS_RESULTS", 
    "TOKEN_QUEST_ID", 
    "_BattleRoyaleController__analyzeClientSystem", 
    "_BattleRoyaleController__battleRoyaleTournamentController", 
    "_BattleRoyaleController__brProgression", 
    "_BattleRoyaleController__clear", 
    "_BattleRoyaleController__clearClientValues", 
    "_BattleRoyaleController__disableRoyaleMode", 
    "_BattleRoyaleController__doSelectBattleRoyalePrb", 
    "_BattleRoyaleController__doSelectBattleRoyaleTournamentPrb", 
    "_BattleRoyaleController__doSelectRandomPrb", 
    "_BattleRoyaleController__enableRoyaleMode", 
    "_BattleRoyaleController__eventAvailabilityUpdate", 
    "_BattleRoyaleController__eventsCache", 
    "_BattleRoyaleController__getBattleRoyaleSettings", 
    "_BattleRoyaleController__getCachedSettings", 
    "_BattleRoyaleController__getIntroVideoURL", 
    "_BattleRoyaleController__getProgressionPointsPerPlace", 
    "_BattleRoyaleController__getTournamentBannerAvailability", 
    "_BattleRoyaleController__getTournamentBannerTimerDelta", 
    "_BattleRoyaleController__hangarsSpace", 
    "_BattleRoyaleController__initBalanceCurrencies", 
    "_BattleRoyaleController__isBattleRoyaleMode", 
    "_BattleRoyaleController__isBattleRoyaleTournamentMode", 
    "_BattleRoyaleController__itemsCache", 
    "_BattleRoyaleController__lobbyContext", 
    "_BattleRoyaleController__notificationsCtrl", 
    "_BattleRoyaleController__onChangeProfileAlias", 
    "_BattleRoyaleController__onCheckSceneChange", 
    "_BattleRoyaleController__onEventNotification", 
    "_BattleRoyaleController__onProfileStatisticDispose", 
    "_BattleRoyaleController__onProfileStatisticSelectBattlesType", 
    "_BattleRoyaleController__onProfileTechniqueDispose", 
    "_BattleRoyaleController__onProfileTechniqueSelectBattlesType", 
    "_BattleRoyaleController__onSelectVehicleInHangar", 
    "_BattleRoyaleController__onServerSettingsChanged", 
    "_BattleRoyaleController__onVehicleChanged", 
    "_BattleRoyaleController__progressionPointsConfig", 
    "_BattleRoyaleController__resetTimer", 
    "_BattleRoyaleController__selectBattleRoyaleTournament", 
    "_BattleRoyaleController__selectRoyaleBattle", 
    "_BattleRoyaleController__serverSettingsChangeBrowserHandler", 
    "_BattleRoyaleController__sessionProvider", 
    "_BattleRoyaleController__spaceSwitchController", 
    "_BattleRoyaleController__timerNotifier", 
    "_BattleRoyaleController__timerTick", 
    "_BattleRoyaleController__timerUpdate", 
    "_BattleRoyaleController__tokenIsValid", 
    "_BattleRoyaleController__updateBalanceCurrencies", 
    "_BattleRoyaleController__updateDynamicCurrencies", 
    "_BattleRoyaleController__updateEquipmentCount", 
    "_BattleRoyaleController__updateRoyale", 
    "_BattleRoyaleController__updateRoyaleSettings", 
    "_BattleRoyaleController__updateTournamentBannerState", 
    "_createSeason", 
    "_doLeaveBattleRoyalePrb", 
    "fightClick", 
    "fini", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeSettings", 
    "getModeState", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "init", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IBattleRoyaleController", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clearClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__disableRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyalePrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__enableRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__eventAvailabilityUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getBattleRoyaleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getCachedSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getIntroVideoURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getProgressionPointsPerPlace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerTimerDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__initBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleTournamentMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onChangeProfileAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onCheckSceneChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onEventNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticSelectBattlesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueSelectBattlesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onSelectVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__progressionPointsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__resetTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__serverSettingsChangeBrowserHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__tokenIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateBalanceCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateDynamicCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateEquipmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyaleSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateTournamentBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale._doLeaveBattleRoyalePrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.game_control._BattleRoyale.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control._BattleRoyale.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control._BattleRoyale.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control._BattleRoyale.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### battle_royale.gui.game_control._BattleRoyale.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control._BattleRoyale.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control._BattleRoyale.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.game_control._BattleRoyale.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.game_control._BattleRoyale.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.game_control._BattleRoyale.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control._BattleRoyale"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.game_control.registerAwardControllerHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.registerBRGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.registerBRProgressionAwardControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.game_control - **IMPORTS** -> skeletons.gui.game_control (Runtime module namespace reference)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.battle_royale_controller (Runtime module namespace reference)
- battle_royale.gui.game_control._BattleRoyale - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale - **INHERITS** -> skeletons.gui.game_control.IBattleRoyaleController (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getCachedSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.fini (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__resetTimer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerNotifier (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getStartTime (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._doLeaveBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onCheckSceneChange (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isEnabled (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.init (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__disableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getModeSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateDynamicCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticDispose (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clear (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__tokenIsValid (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getModeState (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getStats (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileTechniqueDispose (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerUpdate (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getProgressionPointsPerPlace (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateEquipmentCount (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onEventNotification (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onChangeProfileAlias (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getPlayerLevelInfo (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.fightClick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isStPatrick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getEndTime (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onSelectVehicleInHangar (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__timerTick (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onServerSettingsChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyaleTournamentPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerAvailability (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__analyzeClientSystem (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getBattleRoyaleSettings (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectBattleRoyalePrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_PROPERTY** -> battle_royale.gui.game_control._BattleRoyale.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__enableRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleTournamentMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateRoyale (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__initBalanceCurrencies (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__updateTournamentBannerState (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__clearClientValues (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getIntroVideoURL (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__progressionPointsConfig (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isActive (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__getTournamentBannerTimerDelta (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__onProfileStatisticSelectBattlesType (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__eventAvailabilityUpdate (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._BattleRoyaleController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale._createSeason (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.game_control._BattleRoyale - **DECLARES_METHOD** -> battle_royale.gui.game_control._BattleRoyale.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.game_control.BRProgressionStageHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- battle_royale.gui.game_control.BRProgressionStageHandler - **DECLARES_METHOD** -> battle_royale.gui.game_control.BRProgressionStageHandler._showAward (Runtime class dictionary)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.awards_controller (Runtime module namespace reference)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.br_vo_controller (Runtime module namespace reference)
- battle_royale.gui.game_control.BRProgressionController - **INHERITS** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests (Runtime class __bases__)
- battle_royale.gui.game_control.BRProgressionController - **DECLARES_METHOD** -> battle_royale.gui.game_control.BRProgressionController._getQuestContainer (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **INHERITS** -> skeletons.gui.game_control.IBattleRoyaleTournamentController (Runtime class __bases__)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__readyResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__leaveResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__selectRandom (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.notReady (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.ready (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_PROPERTY** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__tournamentComponent (Runtime property descriptor)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clear (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__notReadyResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__clearInternalData (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__pushErrorSystemMessage (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.join (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.leave (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__joinResult (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onCollectPrebattleInvites (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament._BattleRoyaleTournamentController__onClientUpdated (Runtime class dictionary)
- battle_royale.gui.game_control._BRTournament - **DECLARES_METHOD** -> battle_royale.gui.game_control._BRTournament.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.progression_controller (Runtime module namespace reference)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.battle_royale_tournament_controller (Runtime module namespace reference)
- battle_royale.gui.game_control - **IMPORTS** -> battle_royale.gui.game_control.br_season_provider (Runtime module namespace reference)
- battle_royale.gui.game_control.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)