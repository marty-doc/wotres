# gui.impl.lobby.collection.collections_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.collection.collections_main_view
- **Objects:** 119
- **Updated:** 2026-12-02 11:11:06

## Objects

### gui.impl.lobby.collection.collections_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/collection/collections_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACHIEVEMENTS_SOUND_SPACE", 
    "CollectionModel", 
    "CollectionsMainView", 
    "CollectionsMainViewModel", 
    "EVENT_BUS_SCOPE", 
    "ICollectionsSystemController", 
    "IGuiLoader", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getLastShownCollectionBalance", 
    "isCompletedCollectionShown", 
    "isIntroShown", 
    "isNewCollection", 
    "replaceNoneKwargsModel", 
    "resetCollectionsTabCounter", 
    "setCollectionsUpdatedEntrySeen", 
    "setLastShownCollectionBalance", 
    "setLastShownNewCollection", 
    "setShownCompletedCollection", 
    "showCollectionWindow", 
    "showHangar"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ACHIEVEMENTS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.collection.collections_main_view.CollectionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCollectionId", 
    "getCompletionWasShown", 
    "getIsActive", 
    "getIsNew", 
    "getItemCount", 
    "getMaxCount", 
    "getName", 
    "getYear", 
    "setCollectionId", 
    "setCompletionWasShown", 
    "setIsActive", 
    "setIsNew", 
    "setItemCount", 
    "setMaxCount", 
    "setName", 
    "setYear"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getCompletionWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.getYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setCompletionWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionModel.setYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_CollectionsMainView__close", 
    "_CollectionsMainView__collectionsSystem", 
    "_CollectionsMainView__fillCollection", 
    "_CollectionsMainView__fillCollections", 
    "_CollectionsMainView__guiLoader", 
    "_CollectionsMainView__isIntroViewOpen", 
    "_CollectionsMainView__onBalanceUpdated", 
    "_CollectionsMainView__onCollectionViewClosed", 
    "_CollectionsMainView__onIntroViewClosed", 
    "_CollectionsMainView__onSettingsChanged", 
    "_CollectionsMainView__openCollection", 
    "_CollectionsMainView__setCompletionShown", 
    "_CollectionsMainView__setIsViewActive", 
    "_CollectionsMainView__setShownNewCollection", 
    "_CollectionsMainView__updateData", 
    "_CollectionsMainView__wasFirstActivation", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionModel, collectionID, collection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__isIntroViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onCollectionViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onIntroViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__openCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setCompletionShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setIsViewActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setShownNewCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getCollections", 
    "getCollectionsType", 
    "getIsViewActive", 
    "onClose", 
    "onOpenCollection", 
    "onSetNewCollectionShown", 
    "setCollections", 
    "setCompletionWasShown", 
    "setIsViewActive"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollectionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getIsViewActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setIsViewActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.collection.collections_main_view.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.collection.collections_main_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.IGuiLoader"
}

### gui.impl.lobby.collection.collections_main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.collection.collections_main_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

### gui.impl.lobby.collection.collections_main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.collection.collections_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.collection.collections_main_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.getLastShownCollectionBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.isCompletedCollectionShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.isNewCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.resetCollectionsTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.setCollectionsUpdatedEntrySeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.setLastShownCollectionBalance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId, itemCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.setLastShownNewCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.setShownCompletedCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collectionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.collection.collections_main_view.showCollectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.collection.collections_main_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.collection.collections_main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setCompletionWasShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setCollectionId (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getMaxCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getCompletionWasShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setIsActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getCollectionId (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setMaxCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.getYear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setYear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionModel.setItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollectionsType (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.setIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainViewModel.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__openCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getListeners (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView.activate (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._finalize (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_PROPERTY** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__close (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__updateData (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onIntroViewClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onBalanceUpdated (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setCompletionShown (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setIsViewActive (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView.deactivate (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__fillCollections (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__setShownNewCollection (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__isIntroViewOpen (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._CollectionsMainView__onCollectionViewClosed (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.CollectionsMainView - **DECLARES_METHOD** -> gui.impl.lobby.collection.collections_main_view.CollectionsMainView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.collection.collections_main_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.collection.collections_main_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.collection.collections_main_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)