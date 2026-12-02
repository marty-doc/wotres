# story_mode.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.shared.event_dispatcher
- **Objects:** 147
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "MissionId", 
    "R", 
    "SFViewLoadParams", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "WindowNotificationCommand", 
    "_ArenaLoadedChecker", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getIntroVideoSettings", 
    "getLogger", 
    "ifNotArenaLoaded", 
    "isViewLoaded", 
    "sendViewLoadedEvent", 
    "showBattleResultWindow", 
    "showCongratulationsWindow", 
    "showEpilogueWindow", 
    "showEventWelcomeWindow", 
    "showIntro", 
    "showIntroVideo", 
    "showNewbieAdvertisingWindow", 
    "showOnboardingBattleResultWindow", 
    "showOutroVideo", 
    "showPrebattleAndGoToQueue", 
    "showPrebattleWindow", 
    "showQueueWindow", 
    "typing", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.shared.event_dispatcher.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.shared.event_dispatcher.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.shared.event_dispatcher.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### story_mode.gui.shared.event_dispatcher.MissionId._member_type_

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
  "owner_class": "story_mode.gui.shared.event_dispatcher.MissionId"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### story_mode.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.event_dispatcher.SFViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.UseStoryModeFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_isLoaded", 
    "_sessionProvider", 
    "arenaLoadCompleted", 
    "isLoaded"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.shared.event_dispatcher.getIntroVideoSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### story_mode.gui.shared.event_dispatcher.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.shared.event_dispatcher.ifNotArenaLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.isViewLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.sendViewLoadedEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showBattleResultWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showCongratulationsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showEpilogueWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showEventWelcomeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.showIntroVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.showNewbieAdvertisingWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showOnboardingBattleResultWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showOutroVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.showPrebattleAndGoToQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.shared.event_dispatcher.showPrebattleWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.gui.shared.event_dispatcher.showQueueWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isSkipButtonVisible=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### story_mode.gui.shared.event_dispatcher.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- story_mode.gui.shared.event_dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher._ArenaLoadedChecker.isLoaded (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- story_mode.gui.shared.event_dispatcher.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.MissionId - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.MissionId._member_type_ (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.shared.event_dispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.shared.event_dispatcher.UseStoryModeFading - **INHERITS** -> gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- story_mode.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> story_mode.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)