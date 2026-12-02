# gui.Scaleform.daapi.view.lobby.user_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.user_cm_handlers
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:20

## Objects

### gui.Scaleform.daapi.view.lobby.user_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/user_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 104, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "AbstractContextMenuCollectEventsHandler", 
    "AppealCMHandler", 
    "BaseUserCMHandler", 
    "ClanInfo", 
    "CreateInviteCtx", 
    "CustomUserCMHandler", 
    "DENUNCIATIONS", 
    "DENUNCIATIONS_MAP", 
    "DENUNCIATIONS_PER_DAY", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventSystemEntity", 
    "IBattleRoyaleController", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IMapboxController", 
    "IPlatoonController", 
    "IS_CHINA", 
    "IVehicleComparisonBasket", 
    "IWebController", 
    "IWinbackController", 
    "LOG_DEBUG", 
    "LobbyDenunciator", 
    "MENU", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "PostBattleContextMenuLogger", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "R", 
    "SYSTEM_MESSAGES", 
    "SendInvitesCtx", 
    "SharedUserEntity", 
    "SystemMessages", 
    "USER", 
    "USER_TAG", 
    "UserClanInfo", 
    "UserContextMenuInfo", 
    "UserEntityScope", 
    "UserVehicleCMHandler", 
    "UsersStorage", 
    "_CM_ICONS", 
    "_CM_TEXT_COLOR_GOLD", 
    "_EXTENDED_OPT_IDS", 
    "absolute_import", 
    "addFriend", 
    "adisp_process", 
    "appealBot", 
    "appealForbiddenNick", 
    "appealIncorrectBehavior", 
    "appealNotFairPlay", 
    "backport", 
    "collectLobbyContexMenuHandler", 
    "collectLobbyContexMenuOptionBuilders", 
    "compareVehicle", 
    "copyToClipboard", 
    "createBattleRoyaleSquad", 
    "createEventSquad", 
    "createMapboxSquad", 
    "createPrivateChannel", 
    "createSquad", 
    "dependency", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "g_settings", 
    "getValidVehicleCDForNationChange", 
    "i18n", 
    "invite", 
    "long", 
    "makeString", 
    "math", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "proto_getter", 
    "registerLobbyContexMenuHandler", 
    "removeFriend", 
    "requestFriendship", 
    "sendClanInvite", 
    "setIgnored", 
    "setMuted", 
    "shared_events", 
    "showClanInfo", 
    "showClanInviteSystemMsg", 
    "showSentInviteMessage", 
    "showUserInfo", 
    "showVehicleInfo", 
    "unsetIgnored", 
    "unsetMuted", 
    "utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ARENA_GUI_TYPE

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

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_BaseUserCMHandler__battleRoyale", 
    "_BaseUserCMHandler__epicCtrl", 
    "_BaseUserCMHandler__eventBattlesCtrl", 
    "_BaseUserCMHandler__mapboxCtrl", 
    "_BaseUserCMHandler__winbackController", 
    "_addAppealInfo", 
    "_addChannelInfo", 
    "_addClanProfileInfo", 
    "_addContactsNoteInfo", 
    "_addFriendshipInfo", 
    "_addIgnoreInfo", 
    "_addInviteClanInfo", 
    "_addMutedInfo", 
    "_addPrebattleInfo", 
    "_addRejectFriendshipInfo", 
    "_addRemoveFriendInfo", 
    "_addRemoveFromGroupInfo", 
    "_addSquadInfo", 
    "_addVehicleInfo", 
    "_clearFlashValues", 
    "_generateOptions", 
    "_getContexMenuHandler", 
    "_getUseCmInfo", 
    "_initFlashValues", 
    "_makeAIBotOptions", 
    "canInvite", 
    "clanCtrl", 
    "createSquad", 
    "doSelect", 
    "eventsCache", 
    "getOptions", 
    "isSquadAlreadyCreated", 
    "isSquadCreator", 
    "itemsCache", 
    "lobbyContext", 
    "platoonCtrl", 
    "prbDispatcher", 
    "prbEntity", 
    "proto", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addAppealInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addChannelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addClanProfileInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addContactsNoteInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addFriendshipInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addIgnoreInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addInviteClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addMutedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addPrebattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, isIgnored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addSquadInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getContexMenuHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getUseCmInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._makeAIBotOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.createSquad

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.doSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.getOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getAccountDbIDs", 
    "getClanDbID", 
    "getComment", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getAccountDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_addCustomInfo", 
    "_excludeOptions", 
    "_generateOptions", 
    "fini", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._addCustomInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._excludeOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.DENUNCIATIONS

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

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.DENUNCIATIONS_PER_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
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
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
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
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator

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

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator._getViolatorKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator._makeNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator.getDenunciationsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES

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

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "abbrev", 
    "clear", 
    "dbID", 
    "isInClan", 
    "role", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.isInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_manageVehCompareOptions", 
    "comparisonBasket", 
    "fini", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers._EXTENDED_OPT_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "VEHICLE_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.appealForbiddenNick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.appealIncorrectBehavior

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.appealNotFairPlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.collectLobbyContexMenuOptionBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.compareVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.getValidVehicleCDForNationChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.invite

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.long"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_cm_handlers.long"
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_cm_handlers.unsetIgnored

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator - **INHERITS** -> gui.shared.denunciator.Denunciator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator._getViolatorKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator._makeNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.LobbyDenunciator.getDenunciationsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.DENUNCIATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._excludeOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CustomUserCMHandler._addCustomInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.long - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.long.conjugate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.long - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.long.bit_length (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.isInClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserClanInfo.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers._EXTENDED_OPT_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuCollectEventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addMutedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addChannelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addContactsNoteInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addClanProfileInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getContexMenuHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.createSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFromGroupInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addInviteClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.doSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addFriendshipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRejectFriendshipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._getUseCmInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.canInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler.isSquadCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._makeAIBotOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addRemoveFriendInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addSquadInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addAppealInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler._addIgnoreInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.isOnline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.getGOS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SharedUserEntity.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getAccountDbIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.CreateInviteCtx.getDefDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.startSearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.getQuestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.Event.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.shared.utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo.getTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo._UserContextMenuInfo__getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo.canCreateChannel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo.getNote (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserContextMenuInfo.isSameRealm (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._getSubmenuData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._addAppealInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._isAppealsForTopicEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler.denunciator (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._createSubMenuItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AbstractContextMenuCollectEventsHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AbstractContextMenuCollectEventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AbstractContextMenuCollectEventsHandler._getContexMenuHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.AbstractContextMenuCollectEventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AbstractContextMenuCollectEventsHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PostBattleContextMenuLogger - **INHERITS** -> uilogging.player_satisfaction_rating.loggers.PlayerSatisfactionRatingViewLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PostBattleContextMenuLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.PostBattleContextMenuLogger.onViewFinalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PostBattleContextMenuLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.PostBattleContextMenuLogger.setContextMenuAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo - **INHERITS** -> gui.clans.clan_cache.ClanInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo.getClanName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo.getMembersFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.ClanInfo.getJoiningTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)