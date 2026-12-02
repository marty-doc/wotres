# fun_random.notification.actions_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.notification.actions_handlers
- **Objects:** 74
- **Updated:** 2026-12-02 10:59:55

## Objects

### fun_random.notification.actions_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/notification/actions_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FunProgressionWatcher", 
    "FunSubModesWatcher", 
    "ILobbyContext", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "SelectFunRandomMode", 
    "ShowFunRandomProgression", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "hasMultipleSubModes"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Resources and Configuration, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Resources and Configuration, Social Features and Communication

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext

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

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Localization and Text

### fun_random.notification.actions_handlers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Localization and Text

### fun_random.notification.actions_handlers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Localization and Text, Resources and Configuration

### fun_random.notification.actions_handlers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Localization and Text, Resources and Configuration

### fun_random.notification.actions_handlers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Social Features and Communication

### fun_random.notification.actions_handlers.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.SelectFunRandomMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SelectFunRandomMode__lobbyContext", 
    "checkHeaderNavigation", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.SelectFunRandomMode.checkHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.SelectFunRandomMode.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.SelectFunRandomMode.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.SelectFunRandomMode.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### fun_random.notification.actions_handlers.ShowFunRandomProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.ShowFunRandomProgression.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.ShowFunRandomProgression.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.ShowFunRandomProgression.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### fun_random.notification.actions_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### fun_random.notification.actions_handlers.hasMultipleSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

## Relationships

- fun_random.notification.actions_handlers.ShowFunRandomProgression - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers.ShowFunRandomProgression - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.notification.actions_handlers.ShowFunRandomProgression - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ShowFunRandomProgression.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.ShowFunRandomProgression - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ShowFunRandomProgression.getActions (Runtime class dictionary)
- fun_random.notification.actions_handlers.ShowFunRandomProgression - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ShowFunRandomProgression.getNotType (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> fun_random.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- fun_random.notification.actions_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.notification.actions_handlers.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.notification.actions_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.SelectFunRandomMode.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.SelectFunRandomMode.getActions (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.SelectFunRandomMode.checkHeaderNavigation (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.SelectFunRandomMode.getNotType (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.notification.actions_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.update (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.clear (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.notification.actions_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> fun_random.notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)