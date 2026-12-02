# gui.prb_control.invites

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.prb_control.invites
- **Objects:** 350
- **Updated:** 2026-12-02 11:15:44

## Objects

### gui.prb_control.invites

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/invites.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ActionsChain", 
    "AutoInvitesNotifier", 
    "BadgesHelper", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GuiGlobalSpaceID", 
    "IAnonymizerController", 
    "IAppLoader", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "InvitesManager", 
    "MessengerStorageDescriptor", 
    "PRB_INVITES_INIT_STEP", 
    "PRB_INVITE_STATE", 
    "PREBATTLE_INVITE_STATUS", 
    "PREBATTLE_INVITE_STATUS_NAMES", 
    "PrbInvitationWrapper", 
    "PrbInviteWrapper", 
    "R", 
    "SequenceIDGenerator", 
    "SystemMessages", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UniqueId", 
    "UserEntityScope", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "_AcceptInvitesPostActions", 
    "_InviteVersion", 
    "_PrbInviteData", 
    "_WarningType", 
    "_getNewInvites", 
    "_getOldInviteOrderKey", 
    "_getOldInvites", 
    "_logger", 
    "backport", 
    "chain", 
    "defaultdict", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "g_settings", 
    "getPlayerDatabaseID", 
    "getPlayerName", 
    "isCurrentPlayer", 
    "isInviteSenderIgnored", 
    "isNotFriendSenderIgnored", 
    "isRoamingEnabled", 
    "logging", 
    "makeImageTag", 
    "namedtuple", 
    "operator", 
    "prb_getters", 
    "prb_seqs", 
    "showInvitationInWindowsBar", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActionsChain__goToNextAction", 
    "_ActionsChain__tick", 
    "_ActionsChain__timeLoop", 
    "isActive", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain._ActionsChain__goToNextAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain._ActionsChain__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Timers and Scheduling

### gui.prb_control.invites.ActionsChain._ActionsChain__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ActionsChain.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ActionsChain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AutoInvitesNotifier__doNotify", 
    "_AutoInvitesNotifier__pe_onPrbAutoInvitesChanged", 
    "canAcceptInvite", 
    "fini", 
    "getInvite", 
    "getNotified", 
    "hasInvite", 
    "lobbyContext", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier._AutoInvitesNotifier__doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.getInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.getNotified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.hasInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.AutoInvitesNotifier.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.AutoInvitesNotifier"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.BadgesHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BadgesHelper__getBadgeExtraInfo", 
    "_BadgesHelper__getBadgeID", 
    "_BadgesHelper__getSelectedBadges", 
    "getBadge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.BadgesHelper._BadgesHelper__getBadgeExtraInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.BadgesHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.BadgesHelper._BadgesHelper__getBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.BadgesHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.BadgesHelper._BadgesHelper__getSelectedBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.BadgesHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.BadgesHelper.getBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.BadgesHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.prb_control.invites.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.invites.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

### gui.prb_control.invites.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### gui.prb_control.invites.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Controls and Input

### gui.prb_control.invites.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

### gui.prb_control.invites.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

### gui.prb_control.invites.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

### gui.prb_control.invites.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.prb_control.invites.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### gui.prb_control.invites.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Social Features and Communication

### gui.prb_control.invites.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### gui.prb_control.invites.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.prb_control.invites.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.InvitesManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "_InvitesManager__acceptInvite", 
    "_InvitesManager__accept_onPostActionsStopped", 
    "_InvitesManager__clanInfo", 
    "_InvitesManager__clearAcceptChain", 
    "_InvitesManager__clearInvites", 
    "_InvitesManager__initReceivedInvites", 
    "_InvitesManager__isInviteSenderIgnored", 
    "_InvitesManager__onPrebattleInvitationsChanged", 
    "_InvitesManager__onPrebattleInvitesChanged", 
    "_InvitesManager__onPrebattleInvitesStatus", 
    "_InvitesManager__onSettingsChanged", 
    "_InvitesManager__onUserActionReceived", 
    "_InvitesManager__onUsersListReceived", 
    "_InvitesManager__refreshFriendInvitesAdd", 
    "_InvitesManager__refreshFriendInvitesRemove", 
    "_InvitesManager__refreshIgnoredInvitesAdd", 
    "_InvitesManager__refreshIgnoredInvitesRemove", 
    "_InvitesManager__updateNewPrebattleInvites", 
    "_InvitesManager__updateOldPrebattleInvites", 
    "_addInvite", 
    "_buildReceivedInvitesList", 
    "_delInvite", 
    "_getNewInviteMaker", 
    "_getOldInviteMaker", 
    "_makeInviteID", 
    "_rebuildInvitesLists", 
    "_updateInvite", 
    "acceptInvite", 
    "appLoader", 
    "canAcceptInvite", 
    "canDeclineInvite", 
    "canRevokeInvite", 
    "clear", 
    "declineInvite", 
    "fini", 
    "getInvite", 
    "getInvites", 
    "getReceivedInviteCount", 
    "getReceivedInvites", 
    "getSentInviteCount", 
    "getSentInvites", 
    "getUnreadCount", 
    "init", 
    "isAcceptChainActive", 
    "isInited", 
    "itemsCache", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onUserNamesReceived", 
    "resetUnreadCount", 
    "revokeInvite", 
    "sessionProvider", 
    "settingsCore", 
    "start", 
    "usersStorage"
  ], 
  "bases": [
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__accept_onPostActionsStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__clearAcceptChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__clearInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__initReceivedInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__isInviteSenderIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitationsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitesStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dbID, name, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.invites.InvitesManager._InvitesManager__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__refreshFriendInvitesAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.InvitesManager._InvitesManager__refreshFriendInvitesRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.InvitesManager._InvitesManager__refreshIgnoredInvitesAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__refreshIgnoredInvitesRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__updateNewPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbInvites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._InvitesManager__updateOldPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbInvites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._addInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite, creator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._buildReceivedInvitesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitesLists)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._delInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._getNewInviteMaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._getOldInviteMaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._makeInviteID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleID, peripheryID, senderID, receiverID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._rebuildInvitesLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager._updateInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.acceptInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.canRevokeInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getReceivedInviteCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getReceivedInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getSentInviteCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getSentInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.getUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.isAcceptChainActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.revokeInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.InvitesManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.InvitesManager"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.prb_control.invites.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### gui.prb_control.invites.PRB_INVITES_INIT_STEP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONTACTS_RECEIVED", 
    "DATA_BUILD", 
    "FRIEND_RECEIVED", 
    "IGNORED_RECEIVED", 
    "INITED", 
    "STARTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PRB_INVITE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCEPTED", 
    "DECLINED", 
    "ERROR", 
    "EXPIRED", 
    "OLD_MAPPING", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED", 
    "getFromNewState", 
    "getFromOldState"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PRB_INVITE_STATE.getFromNewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PRB_INVITE_STATE"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PRB_INVITE_STATE.getFromOldState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PRB_INVITE_STATE"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PREBATTLE_INVITE_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LEGIONARIES_NOT_ALLOWED", 
    "OK", 
    "WRONG_CLAN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "accept", 
    "decline", 
    "getPrbInfo", 
    "getState", 
    "getVersion", 
    "isExpired", 
    "isFromHangar", 
    "isIncoming", 
    "isSameBattle", 
    "revoke"
  ], 
  "bases": [
    "gui.prb_control.invites.PrbInviteWrapper"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.accept

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.decline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.getPrbInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, inviteInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.getVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.isFromHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.isIncoming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.isSameBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInvitationWrapper.revoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInvitationWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_PrbInviteWrapper__anonymizerController", 
    "_isCurrentPrebattle", 
    "_merge", 
    "_replaceEx", 
    "accept", 
    "alreadyJoined", 
    "anotherPeriphery", 
    "connectionMgr", 
    "decline", 
    "getCreateTime", 
    "getCreatorBadgeID", 
    "getCreatorBadgeImgStr", 
    "getExpiryTime", 
    "getExtraData", 
    "getState", 
    "getVersion", 
    "isActive", 
    "isCreatedInBattle", 
    "isExpired", 
    "isFromHangar", 
    "isIncoming", 
    "isSameBattle", 
    "lobbyContext", 
    "merge", 
    "receiverFullName", 
    "revoke", 
    "senderFullName", 
    "warning"
  ], 
  "bases": [
    "gui.prb_control.invites._PrbInviteData"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper._isCurrentPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper._merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper._replaceEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.accept

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.alreadyJoined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.anotherPeriphery

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.decline

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getCreateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getCreatorBadgeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getCreatorBadgeImgStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getExtraData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.getVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isCreatedInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isFromHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isIncoming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.isSameBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.receiverFullName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.revoke

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.senderFullName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.PrbInviteWrapper.warning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.PrbInviteWrapper"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### gui.prb_control.invites.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.prb_control.invites.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.USER_TAG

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.USER_TAG"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UniqueId(id, senderID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UniqueId"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UniqueId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UniqueId"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UniqueId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UniqueId"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.UniqueId"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UniqueId.senderID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites.UniqueId"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UserEntityScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersInfoHelper"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.UsersStorage"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._AcceptInvitesPostActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.actions.chains.ActionsChain"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._InviteVersion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "NEW", 
    "OLD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PrbInviteData(clientID, createTime, type, comment, creator, creatorID, creatorVehID, creatorClanAbbrev, creatorBadges, receiver, receiverID, receiverClanAbbrev, state, count, peripheryID, prebattleID, extraData, alwaysAvailable, ownerID, expiryTime, id)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alwaysAvailable", 
    "clientID", 
    "comment", 
    "count", 
    "createTime", 
    "creator", 
    "creatorBadges", 
    "creatorClanAbbrev", 
    "creatorID", 
    "creatorVehID", 
    "expiryTime", 
    "extraData", 
    "id", 
    "ownerID", 
    "peripheryID", 
    "prebattleID", 
    "receiver", 
    "receiverClanAbbrev", 
    "receiverID", 
    "state", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.prb_control.invites._PrbInviteData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PrbInviteData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PrbInviteData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.alwaysAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.clientID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.comment

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.createTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.creator

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.creatorBadges

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.creatorClanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.creatorID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.creatorVehID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.expiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 19

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.extraData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 20

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.ownerID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 18

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.prebattleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.receiver

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.receiverClanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.receiverID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._PrbInviteData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.invites._PrbInviteData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._WarningType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ANONYMIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### gui.prb_control.invites._getNewInvites

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._getOldInviteOrderKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._getOldInvites

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Social Features and Communication

### gui.prb_control.invites.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.chain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.chain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.invites.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.prb_control.invites.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.getPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.isInviteSenderIgnored

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user, areFriendsOnly, isFromBattle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.isNotFriendSenderIgnored

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (user, areFriendsOnly)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### gui.prb_control.invites.isRoamingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.makeImageTag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.prb_control.invites.showInvitationInWindowsBar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

## Relationships

- gui.prb_control.invites - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.invites.UniqueId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.invites.UniqueId - **DECLARES_METHOD** -> gui.prb_control.invites.UniqueId._make (Runtime class dictionary)
- gui.prb_control.invites.UniqueId - **DECLARES_PROPERTY** -> gui.prb_control.invites.UniqueId.senderID (Runtime property descriptor)
- gui.prb_control.invites.UniqueId - **DECLARES_PROPERTY** -> gui.prb_control.invites.UniqueId.id (Runtime property descriptor)
- gui.prb_control.invites.UniqueId - **DECLARES_METHOD** -> gui.prb_control.invites.UniqueId._replace (Runtime class dictionary)
- gui.prb_control.invites.UniqueId - **DECLARES_METHOD** -> gui.prb_control.invites.UniqueId._asdict (Runtime class dictionary)
- gui.prb_control.invites.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.chain - **DECLARES_METHOD** -> gui.prb_control.invites.chain.from_iterable (Runtime class dictionary)
- gui.prb_control.invites.chain - **DECLARES_METHOD** -> gui.prb_control.invites.chain.next (Runtime class dictionary)
- gui.prb_control.invites._PrbInviteData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.comment (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.creator (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_METHOD** -> gui.prb_control.invites._PrbInviteData._make (Runtime class dictionary)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.receiverID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_METHOD** -> gui.prb_control.invites._PrbInviteData._asdict (Runtime class dictionary)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.id (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.alwaysAvailable (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.state (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.type (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.creatorBadges (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.creatorClanAbbrev (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.expiryTime (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.clientID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_METHOD** -> gui.prb_control.invites._PrbInviteData._replace (Runtime class dictionary)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.creatorVehID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.creatorID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.ownerID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.createTime (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.count (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.receiverClanAbbrev (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.prebattleID (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.extraData (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.receiver (Runtime property descriptor)
- gui.prb_control.invites._PrbInviteData - **DECLARES_PROPERTY** -> gui.prb_control.invites._PrbInviteData.peripheryID (Runtime property descriptor)
- gui.prb_control.invites.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.invites - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.prb_control.invites - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.invites.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.USER_TAG - **DECLARES_METHOD** -> gui.prb_control.invites.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.prb_control.invites.USER_TAG - **DECLARES_METHOD** -> gui.prb_control.invites.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.prb_control.invites.USER_TAG - **DECLARES_METHOD** -> gui.prb_control.invites.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.prb_control.invites.USER_TAG - **DECLARES_METHOD** -> gui.prb_control.invites.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.prb_control.invites.PRB_INVITES_INIT_STEP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.invites.PrbInviteWrapper - **INHERITS** -> gui.prb_control.invites._PrbInviteData (Runtime class __bases__)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper._isCurrentPrebattle (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getState (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.revoke (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getCreateTime (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isSameBattle (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_PROPERTY** -> gui.prb_control.invites.PrbInviteWrapper.alreadyJoined (Runtime property descriptor)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.accept (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isFromHangar (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper._merge (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper._replaceEx (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getVersion (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isActive (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_PROPERTY** -> gui.prb_control.invites.PrbInviteWrapper.receiverFullName (Runtime property descriptor)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.decline (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isCreatedInBattle (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getExpiryTime (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_PROPERTY** -> gui.prb_control.invites.PrbInviteWrapper.senderFullName (Runtime property descriptor)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_PROPERTY** -> gui.prb_control.invites.PrbInviteWrapper.anotherPeriphery (Runtime property descriptor)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.merge (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getExtraData (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_PROPERTY** -> gui.prb_control.invites.PrbInviteWrapper.warning (Runtime property descriptor)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getCreatorBadgeImgStr (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isExpired (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.getCreatorBadgeID (Runtime class dictionary)
- gui.prb_control.invites.PrbInviteWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInviteWrapper.isIncoming (Runtime class dictionary)
- gui.prb_control.invites.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.invites.IAnonymizerController - **DECLARES_PROPERTY** -> gui.prb_control.invites.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.prb_control.invites.IAnonymizerController - **DECLARES_PROPERTY** -> gui.prb_control.invites.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.prb_control.invites.IAnonymizerController - **DECLARES_PROPERTY** -> gui.prb_control.invites.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.prb_control.invites.IAnonymizerController - **DECLARES_PROPERTY** -> gui.prb_control.invites.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.prb_control.invites.IAnonymizerController - **DECLARES_METHOD** -> gui.prb_control.invites.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.stop (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.hasInvite (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.getNotified (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.fini (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.start (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier.getInvite (Runtime class dictionary)
- gui.prb_control.invites.AutoInvitesNotifier - **DECLARES_METHOD** -> gui.prb_control.invites.AutoInvitesNotifier._AutoInvitesNotifier__doNotify (Runtime class dictionary)
- gui.prb_control.invites - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.invites._InviteVersion - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.invites.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.fini (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.clear (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.prb_control.invites.UsersInfoHelper - **DECLARES_METHOD** -> gui.prb_control.invites.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.start (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prb_control.invites.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.prb_control.invites.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prb_control.invites.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.prb_control.invites - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.prb_control.invites.ActionsChain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.ActionsChain - **DECLARES_METHOD** -> gui.prb_control.invites.ActionsChain.stop (Runtime class dictionary)
- gui.prb_control.invites.ActionsChain - **DECLARES_METHOD** -> gui.prb_control.invites.ActionsChain._ActionsChain__timeLoop (Runtime class dictionary)
- gui.prb_control.invites.ActionsChain - **DECLARES_METHOD** -> gui.prb_control.invites.ActionsChain.start (Runtime class dictionary)
- gui.prb_control.invites.ActionsChain - **DECLARES_METHOD** -> gui.prb_control.invites.ActionsChain._ActionsChain__goToNextAction (Runtime class dictionary)
- gui.prb_control.invites.ActionsChain - **DECLARES_METHOD** -> gui.prb_control.invites.ActionsChain._ActionsChain__tick (Runtime class dictionary)
- gui.prb_control.invites.ActionsChain - **DECLARES_PROPERTY** -> gui.prb_control.invites.ActionsChain.isActive (Runtime property descriptor)
- gui.prb_control.invites - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.invites.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.prb_control.invites.defaultdict - **DECLARES_METHOD** -> gui.prb_control.invites.defaultdict.copy (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.isInited (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__refreshIgnoredInvitesAdd (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.InvitesManager.isAcceptChainActive (Runtime property descriptor)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.declineInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getReceivedInviteCount (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.fini (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.acceptInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__refreshFriendInvitesRemove (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__initReceivedInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._getNewInviteMaker (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__isInviteSenderIgnored (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__clearAcceptChain (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__refreshFriendInvitesAdd (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__updateNewPrebattleInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__acceptInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.start (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.init (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getSentInviteCount (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._makeInviteID (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._buildReceivedInvitesList (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onUserActionReceived (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__refreshIgnoredInvitesRemove (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.canRevokeInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._updateInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__updateOldPrebattleInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._getOldInviteMaker (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__accept_onPostActionsStopped (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitesChanged (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._addInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitationsChanged (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._rebuildInvitesLists (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.onUserNamesReceived (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getUnreadCount (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.clear (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._delInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__clearInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onSettingsChanged (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.revokeInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.canDeclineInvite (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onUsersListReceived (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.resetUnreadCount (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getReceivedInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager.getSentInvites (Runtime class dictionary)
- gui.prb_control.invites.InvitesManager - **DECLARES_METHOD** -> gui.prb_control.invites.InvitesManager._InvitesManager__onPrebattleInvitesStatus (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **INHERITS** -> gui.prb_control.invites.PrbInviteWrapper (Runtime class __bases__)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.decline (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.getState (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.revoke (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.isSameBattle (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.isFromHangar (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.accept (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.isIncoming (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.isExpired (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.getVersion (Runtime class dictionary)
- gui.prb_control.invites.PrbInvitationWrapper - **DECLARES_METHOD** -> gui.prb_control.invites.PrbInvitationWrapper.getPrbInfo (Runtime class dictionary)
- gui.prb_control.invites.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.invites.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.invites.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.invites.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.invites.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.invites.IItemsCache - **DECLARES_PROPERTY** -> gui.prb_control.invites.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.invites.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.invites.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.invites.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.invites.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.invites.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.invites.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.invites.IItemsCache - **DECLARES_METHOD** -> gui.prb_control.invites.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.invites - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.invites.PRB_INVITE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.invites.PRB_INVITE_STATE - **DECLARES_METHOD** -> gui.prb_control.invites.PRB_INVITE_STATE.getFromOldState (Runtime class dictionary)
- gui.prb_control.invites.PRB_INVITE_STATE - **DECLARES_METHOD** -> gui.prb_control.invites.PRB_INVITE_STATE.getFromNewState (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.changeSpace (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.createBattle (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.attachCursor (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.fini (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.createLobby (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.detachCursor (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.showLobby (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.syncCursor (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.init (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.getApp (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.handleKey (Runtime class dictionary)
- gui.prb_control.invites.IAppLoader - **DECLARES_METHOD** -> gui.prb_control.invites.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.prb_control.invites._WarningType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites._AcceptInvitesPostActions - **INHERITS** -> gui.shared.actions.chains.ActionsChain (Runtime class __bases__)
- gui.prb_control.invites.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.isConnected (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.areaID (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.loginName (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.disconnect (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.url (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.databaseID (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.prb_control.invites.IConnectionManager - **DECLARES_PROPERTY** -> gui.prb_control.invites.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.prb_control.invites.IConnectionManager - **DECLARES_METHOD** -> gui.prb_control.invites.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.invites.ISettingsCore.isReady (Runtime property descriptor)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.fini (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.invites.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.clear (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.invites.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.init (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.invites.ISettingsCore.storages (Runtime property descriptor)
- gui.prb_control.invites.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.invites.ISettingsCore.options (Runtime property descriptor)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prb_control.invites.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.invites.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prb_control.invites - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.prb_control.invites - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.invites.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.prb_control.invites.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.prb_control.invites.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.prb_control.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.invites.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.prb_control.invites.UserEntityScope - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.invites.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getGroups (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.reduce (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.all (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getUser (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.removeUser (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getCount (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.removeTags (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.setUser (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.isClanMember (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage._getCachedData (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage._setCachedData (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.addUser (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.clear (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getList (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.switch (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.prb_control.invites.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.invites.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.prb_control.invites - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.prb_control.invites - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.invites.BadgesHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.invites.BadgesHelper._BadgesHelper__getSelectedBadges (Runtime class dictionary)
- gui.prb_control.invites.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.invites.BadgesHelper._BadgesHelper__getBadgeID (Runtime class dictionary)
- gui.prb_control.invites.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.invites.BadgesHelper._BadgesHelper__getBadgeExtraInfo (Runtime class dictionary)
- gui.prb_control.invites.BadgesHelper - **DECLARES_METHOD** -> gui.prb_control.invites.BadgesHelper.getBadge (Runtime class dictionary)
- gui.prb_control.invites - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.invites.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.prb_control.invites.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.prb_control.invites.SequenceIDGenerator - **DECLARES_METHOD** -> gui.prb_control.invites.SequenceIDGenerator.max (Runtime class dictionary)
- gui.prb_control.invites.SequenceIDGenerator - **DECLARES_METHOD** -> gui.prb_control.invites.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.prb_control.invites.SequenceIDGenerator - **DECLARES_METHOD** -> gui.prb_control.invites.SequenceIDGenerator.next (Runtime class dictionary)
- gui.prb_control.invites.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.prb_control.invites.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.prb_control.invites - **IMPORTS** -> gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- gui.prb_control.invites.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.invites.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.invites.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.invites.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.invites.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)