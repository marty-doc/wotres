# gui.impl.lobby.lootbox_system.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.states
- **Objects:** 147
- **Updated:** 2026-12-02 11:12:29

## Objects

### gui.impl.lobby.lootbox_system.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AwardsManager", 
    "BigWorld", 
    "IAppLoader", 
    "IGuiLoader", 
    "ILootBoxSystemController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "LootBoxAutoOpenState", 
    "LootBoxInfoState", 
    "LootBoxMainState", 
    "LootBoxState", 
    "R", 
    "REROLLABLE_BOX_OPEN_COUNT", 
    "SFViewLobbyState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubViewID", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowLayer", 
    "_LootBoxBaseState", 
    "_REWARD_SUBVIEW_IDS", 
    "absolute_import", 
    "backport", 
    "collectLootBoxInfoPage", 
    "collectLootBoxMainView", 
    "dependency", 
    "getTextResource", 
    "registerStates", 
    "registerTransitions", 
    "showHangar"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.bonusesLayoutUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.getRarity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.AwardsManager.sortMergeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.AwardsManager"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader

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

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### gui.impl.lobby.lootbox_system.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.lootbox_system.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.IGuiLoader"
}

**Additional Topics:** User Interface, Platform and System Integration, Crew and Skills

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxInfoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getViewKey"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxInfoState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxInfoState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxInfoState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxInfoState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxMainState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getViewKey", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxMainState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxMainState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxMainState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxMainState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxMainState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxMainState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxMainState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxMainState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "_LootBoxState__appLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getVisibleLayers", 
    "_onEntered", 
    "_onExited", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState._getVisibleLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.LootBoxState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.LootBoxState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.states.REROLLABLE_BOX_OPEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HOME", 
    "MULTIPLE_BOXES_REWARDS", 
    "SINGLE_BOX_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.SubViewID._member_type_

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
  "owner_class": "gui.impl.lobby.lootbox_system.states.SubViewID"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.lootbox_system.states.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_LootBoxBaseState__onStatusChanged", 
    "_getEvents", 
    "_getViewLoadCtx", 
    "_lootBoxes", 
    "_onEntered", 
    "_onExited", 
    "_subscribe", 
    "_unsubscribe", 
    "getNavigationDescription", 
    "goTo", 
    "isLootBoxesAvailable", 
    "registerTransitions", 
    "serializeParams", 
    "updateCachedCtx"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._LootBoxBaseState__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.isLootBoxesAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states._LootBoxBaseState.updateCachedCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.states._LootBoxBaseState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.collectLootBoxInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.collectLootBoxMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.lootbox_system.states.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

## Relationships

- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.isLootBoxesAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._onExited (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._LootBoxBaseState__onStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.goTo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._subscribe (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState.updateCachedCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states._LootBoxBaseState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState._onEntered (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState - **INHERITS** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxAutoOpenState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.SubViewID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.SubViewID - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SubViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.getRarity (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.AwardsManager - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxMainState - **INHERITS** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LootBoxMainState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxMainState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxMainState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxMainState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxMainState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxMainState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxMainState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxMainState._onEntered (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState._getVisibleLayers (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState.registerStates (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState._onExited (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxState._onEntered (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LootBoxInfoState - **INHERITS** -> gui.impl.lobby.lootbox_system.states._LootBoxBaseState (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.states.LootBoxInfoState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxInfoState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.states.LootBoxInfoState - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.states.LootBoxInfoState.getViewKey (Runtime class dictionary)