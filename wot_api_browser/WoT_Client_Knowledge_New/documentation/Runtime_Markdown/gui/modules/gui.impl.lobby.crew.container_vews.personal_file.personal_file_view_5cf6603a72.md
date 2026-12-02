# gui.impl.lobby.crew.container_vews.personal_file.personal_file_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.personal_file.personal_file_view
- **Objects:** 183
- **Updated:** 2026-12-02 11:11:19

## Objects

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/personal_file/personal_file_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "ContainerBase", 
    "IAppLoader", 
    "IItemsCache", 
    "IPersonalTab", 
    "PersonalFileInteractionController", 
    "PersonalFileView", 
    "PersonalFileViewContext", 
    "PersonalFileViewModel", 
    "PostProgressionWidgetComponent", 
    "R", 
    "SkillMatrixComponent", 
    "TankmanInfoComponent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "g_playerEvents", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ContainerBase__addComponents", 
    "_ContainerBase__callComponentMethod", 
    "_ContainerBase__createIterationController", 
    "_ContainerBase__removeComponents", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "components", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "interactionCtrl", 
    "lifecycleEvents", 
    "refresh"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__callComponentMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__createIterationController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.interactionCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.lifecycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Battle Logic, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader"
}

**Additional Topics:** Crew and Skills, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PersonalFileInteractionController__guiLoader", 
    "_PersonalFileInteractionController__isPerksResetDialogLoading", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "_onIncreaseClick", 
    "_onResetClick", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "_onSkillsTrained", 
    "_onWidgetClick", 
    "getCrewAssistSortSelection", 
    "onChangeTankman", 
    "onStopAnimations", 
    "setCrewAssistSortSelection"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onIncreaseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onResetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSetAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Animation, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillsTrained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.getCrewAssistSortSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Animation, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.setCrewAssistSortSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "TITLE", 
    "_PersonalFileView__appLoader", 
    "_PersonalFileView__clearAnimationData", 
    "_PersonalFileView__hasPendingRefresh", 
    "_PersonalFileView__isAnimationShowing", 
    "_PersonalFileView__onDisconnected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getEvents", 
    "_getInteractionControllerCls", 
    "hideContent", 
    "itemsCache", 
    "onChangeTankman", 
    "onStopAnimations", 
    "refresh", 
    "setAnimationInProgress", 
    "showContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ContainerBase", 
    "gui.impl.lobby.crew.personal_case.IPersonalTab", 
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__clearAnimationData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.hideContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.setAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Animation, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.showContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_availableSkillsCount", 
    "_calcSkillsCountAndLevel", 
    "_lastSkillLevel", 
    "_skillAnimationsSkipped", 
    "availableSkillsCount", 
    "getInstalledBooster", 
    "hasDropSkillDiscount", 
    "hasIncreaseDiscount", 
    "lastSkillLevel", 
    "resetDisabled", 
    "skillAnimationsSkipped", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext._calcSkillsCountAndLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.availableSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.getInstalledBooster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasDropSkillDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasIncreaseDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.resetDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.skillAnimationsSkipped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Animation, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getHasPostProgression", 
    "getIsPostProgressionAnimated", 
    "getIsTankmanInVehicle", 
    "getPostProgressionType", 
    "getSkillsEfficiency", 
    "getSkillsType", 
    "getTankmanId", 
    "getTankmanInfoType", 
    "postProgression", 
    "setHasPostProgression", 
    "setIsPostProgressionAnimated", 
    "setIsTankmanInVehicle", 
    "setSkillsEfficiency", 
    "setTankmanId", 
    "skills", 
    "tankmanInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getHasPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsPostProgressionAnimated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsTankmanInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getPostProgressionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setHasPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsPostProgressionAnimated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsTankmanInVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setSkillsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setTankmanId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.tankmanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_appLoader", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_itemsCache", 
    "_onWidgetClick", 
    "_setPostProgression", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._setPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_fillBonusSkills", 
    "_fillGroupDirective", 
    "_fillMajorSkills", 
    "_fillSkillsGroupModel", 
    "_fillViewModel", 
    "_getEvents", 
    "_getSkillAnimationType", 
    "_getSkillModel", 
    "_getViewModel", 
    "_onFocus", 
    "_onIncrease", 
    "_onReset", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillGroupDirective

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm, role, isMajorRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillMajorSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillSkillsGroupModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role, skills, gm, skillsLevels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillAnimationType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skill, level, role, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onIncrease

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSetAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSkillClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent"
}

**Additional Topics:** Crew and Skills

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_appLoader", 
    "_fillViewModel", 
    "_getEvents", 
    "_getViewModel", 
    "_itemsCache", 
    "_onChangeVehicle", 
    "_onPlayUniqueVoice", 
    "_onRetrain", 
    "_setTankmanInfo", 
    "_setVehicleInfo", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.components.ComponentBase"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onPlayUniqueVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onRetrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setTankmanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.postProgression (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsTankmanInVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getPostProgressionType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setHasPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.tankmanInfo (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.skills (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setIsPostProgressionAnimated (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewModel.setTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._setPostProgression (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PostProgressionWidgetComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onPlayUniqueVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._onRetrain (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.TankmanInfoComponent._setTankmanInfo (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.setCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillsTrained (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onIncreaseClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.getCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onResetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileInteractionController._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.getInstalledBooster (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasDropSkillDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.skillAnimationsSkipped (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext._calcSkillsCountAndLevel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.resetDisabled (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.hasIncreaseDiscount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileViewContext.availableSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **INHERITS** -> gui.impl.lobby.container_views.base.components.ContainerBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **INHERITS** -> gui.impl.lobby.crew.personal_case.IPersonalTab (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.showContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getComponents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._PersonalFileView__clearAnimationData (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.setAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView._getContext (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.PersonalFileView.hideContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **INHERITS** -> gui.impl.lobby.container_views.base.components.ComponentBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillAnimationType (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillGroupDirective (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getSkillModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onFocus (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillSkillsGroupModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onReset (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._getViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._fillMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.personal_file.personal_file_view.SkillMatrixComponent._onIncrease (Runtime class dictionary)