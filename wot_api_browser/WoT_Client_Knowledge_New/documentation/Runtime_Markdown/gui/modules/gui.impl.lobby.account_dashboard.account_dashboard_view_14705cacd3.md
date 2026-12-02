# gui.impl.lobby.account_dashboard.account_dashboard_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.account_dashboard_view
- **Objects:** 225
- **Updated:** 2026-12-02 11:10:21

## Objects

### gui.impl.lobby.account_dashboard.account_dashboard_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/account_dashboard_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACC_DASHBOARD_SOUND_SPACE", 
    "AccountDashboardModel", 
    "AccountDashboardView", 
    "BonusXPFeature", 
    "CONST_CONTAINER", 
    "DogTagsFeature", 
    "ExcludedMapsFeature", 
    "Feature", 
    "HeaderFeature", 
    "ILobbyContext", 
    "ParentalControlFeature", 
    "PremiumAccountFeature", 
    "PremiumQuestsFeature", 
    "ReserveStockFeature", 
    "SubscriptionsFeature", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WotPlusAccountDashboardLogger", 
    "_logger", 
    "dependency", 
    "getLobbyStateMachine", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ACC_DASHBOARD_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "bonusXp", 
    "dogTags", 
    "excludedMaps", 
    "getBonusXpType", 
    "getDogTagsType", 
    "getExcludedMapsType", 
    "getHeaderType", 
    "getIsParentalControlEnabled", 
    "getIsPlayerSubscriptionsEntrypointHidden", 
    "getParentalControlType", 
    "getPremiumAccountType", 
    "getPremiumQuestsType", 
    "getReserveStockType", 
    "getSubscriptionsType", 
    "header", 
    "onClose", 
    "parentalControl", 
    "premiumAccount", 
    "premiumQuests", 
    "reserveStock", 
    "setIsParentalControlEnabled", 
    "setIsPlayerSubscriptionsEntrypointHidden", 
    "subscriptions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.bonusXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.dogTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.excludedMaps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getBonusXpType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getDogTagsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getExcludedMapsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getHeaderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsParentalControlEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsPlayerSubscriptionsEntrypointHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getParentalControlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumAccountType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getReserveStockType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getSubscriptionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.header

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.parentalControl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.reserveStock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsParentalControlEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsPlayerSubscriptionsEntrypointHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.subscriptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_AccountDashboardView__lobbyContext", 
    "_AccountDashboardView__onClose", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_features", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_wotPlusUILogger", 
    "createPopOverContent", 
    "createToolTipContent", 
    "modelDataControllers", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._AccountDashboardView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BonusXPFeature__gameSession", 
    "_BonusXPFeature__itemsCache", 
    "_BonusXPFeature__lobbyContext", 
    "_BonusXPFeature__onClick", 
    "_BonusXPFeature__onUpdate", 
    "_BonusXPFeature__startListening", 
    "_BonusXPFeature__stopListening", 
    "_BonusXPFeature__updateModel", 
    "_BonusXPFeature__wotPlusController", 
    "_fillModel", 
    "_onConfigModelUpdated", 
    "_onServerSettingsChange", 
    "_onWotPlusChange", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onWotPlusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DogTagsFeature__gameSession", 
    "_DogTagsFeature__limitedUIController", 
    "_DogTagsFeature__lobbyContext", 
    "_DogTagsFeature__onAccountSettingsChanging", 
    "_DogTagsFeature__onAnimatedDogTagClick", 
    "_DogTagsFeature__onCountersUpdated", 
    "_DogTagsFeature__onCustomizableDogTagClick", 
    "_DogTagsFeature__onDogTagDataChanged", 
    "_DogTagsFeature__onLuiRuleDogTagCompleted", 
    "_DogTagsFeature__onServerSettingsChanged", 
    "_DogTagsFeature__updateModel", 
    "_DogTagsFeature__updatePrem", 
    "_animatedComposer", 
    "_customizableComposer", 
    "_dtHelper", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCountersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onDogTagDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updatePrem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ExcludedMapsFeature__gameSession", 
    "_ExcludedMapsFeature__itemsCache", 
    "_ExcludedMapsFeature__lobbyContext", 
    "_ExcludedMapsFeature__onClick", 
    "_ExcludedMapsFeature__onPreferredMapsChanged", 
    "_ExcludedMapsFeature__onPremiumNotify", 
    "_ExcludedMapsFeature__onServerSettingsChanged", 
    "_ExcludedMapsFeature__onWotPlusChanged", 
    "_ExcludedMapsFeature__update", 
    "_ExcludedMapsFeature__wotPlus", 
    "_fillModel", 
    "_onConfigModelUpdated", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Feature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUS_XP", 
    "DOG_TAGS", 
    "EXCLUDED_MAPS", 
    "HEADER", 
    "PARENTAL_CONTROL", 
    "PREMIUM_ACCOUNT", 
    "PREMIUM_QUESTS", 
    "RESERVER_STOCK", 
    "SUBSCRIPTIONS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_HeaderFeature__askEmailStatus", 
    "_HeaderFeature__badgesController", 
    "_HeaderFeature__createHangarTooltipView", 
    "_HeaderFeature__itemsCache", 
    "_HeaderFeature__onAccountInfoButtonClick", 
    "_HeaderFeature__onBadgesChanged", 
    "_HeaderFeature__onClanInfoChanged", 
    "_HeaderFeature__onEmailButtonClicked", 
    "_HeaderFeature__onShowBadges", 
    "_HeaderFeature__platoonCtrl", 
    "_HeaderFeature__setBadge", 
    "_HeaderFeature__steamRegistrationCtrl", 
    "_HeaderFeature__webCtrl", 
    "_HeaderFeature__wgnpSteamAccCtrl", 
    "_fillModel", 
    "_setEmailActionNeeded", 
    "_setEmailConfirmed", 
    "_updateBadges", 
    "_updateClanInfo", 
    "createToolTipContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__askEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__createHangarTooltipView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onAccountInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onBadgesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onEmailButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onShowBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__setBadge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setter, badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailActionNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateBadges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ParentalControlFeature__gameSession", 
    "_ParentalControlFeature__itemsCache", 
    "_ParentalControlFeature__onParentControlNotify", 
    "_ParentalControlFeature__update", 
    "_fillModel", 
    "createPopOverContent", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__onParentControlNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PremiumAccountFeature__gameSession", 
    "_PremiumAccountFeature__getStatsRequester", 
    "_PremiumAccountFeature__getTimeLeft", 
    "_PremiumAccountFeature__itemsCache", 
    "_PremiumAccountFeature__lobbyContext", 
    "_PremiumAccountFeature__onClick", 
    "_PremiumAccountFeature__onPremiumStatusChanged", 
    "_PremiumAccountFeature__onSettingsChange", 
    "_PremiumAccountFeature__onStatsChanged", 
    "_PremiumAccountFeature__setPremBonusValues", 
    "_PremiumAccountFeature__startListening", 
    "_PremiumAccountFeature__stopListening", 
    "_PremiumAccountFeature__toPercents", 
    "_PremiumAccountFeature__updatePremState", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, premType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__toPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__updatePremState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_PREMIUM", 
    "_PremiumQuestsFeature__onPremiumChange", 
    "_PremiumQuestsFeature__onServerSettingsChange", 
    "_PremiumQuestsFeature__updateModel", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "finalize", 
    "initialize", 
    "onClick"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ReserveStockFeature__isTankPremiumActive", 
    "_ReserveStockFeature__isWotPlusActive", 
    "_ReserveStockFeature__onClick", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onConfigModelUpdated", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onVehiclesInventoryUpdate", 
    "_onWotPlusChanged", 
    "_update", 
    "_wotPlus", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isWotPlusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPiggyBankChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onVehiclesInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SubscriptionsFeature__lobbyContext", 
    "_SubscriptionsFeature__onClick", 
    "_SubscriptionsFeature__onServerSettingsChanged", 
    "_SubscriptionsFeature__update", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings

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

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger.onViewFinalize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.account_dashboard_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.account_dashboard_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onWotPlusChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__startListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__stopListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._BonusXPFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.BonusXPFeature._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._PremiumQuestsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumQuestsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onVehiclesInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isWotPlusActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._ReserveStockFeature__isTankPremiumActive (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ReserveStockFeature._onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Feature - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onBadgesChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailActionNeeded (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onShowBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onAccountInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onClanInfoChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateBadges (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._setEmailConfirmed (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__setBadge (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__onEmailButtonClicked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__createHangarTooltipView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.HeaderFeature._HeaderFeature__askEmailStatus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature._ParentalControlFeature__onParentControlNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ParentalControlFeature.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._AccountDashboardView__onClose (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardView._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updatePrem (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCountersUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.DogTagsFeature._DogTagsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger - **INHERITS** -> uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.WotPlusAccountDashboardLogger.onViewFinalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__stopListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getStatsRequester (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__startListening (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__toPercents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__onStatsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__updatePremState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__setPremBonusValues (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.PremiumAccountFeature._PremiumAccountFeature__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumQuestsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumAccount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.subscriptions (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getHeaderType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.bonusXp (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.excludedMaps (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.premiumQuests (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getParentalControlType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.header (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsParentalControlEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getBonusXpType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getExcludedMapsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.parentalControl (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getDogTagsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getIsParentalControlEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getSubscriptionsType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.reserveStock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getPremiumAccountType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.getReserveStockType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.dogTags (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.account_dashboard_view.AccountDashboardModel.setIsPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)