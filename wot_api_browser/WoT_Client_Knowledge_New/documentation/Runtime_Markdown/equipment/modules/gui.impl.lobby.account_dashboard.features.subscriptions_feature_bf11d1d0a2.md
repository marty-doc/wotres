# gui.impl.lobby.account_dashboard.features.subscriptions_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.subscriptions_feature
- **Objects:** 61
- **Updated:** 2026-12-02 11:10:25

## Objects

### gui.impl.lobby.account_dashboard.features.subscriptions_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/subscriptions_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "FeatureItem", 
    "ILobbyContext", 
    "PLAYER_SUBSCRIPTIONS_CONFIG", 
    "SubscriptionsEntryPointModel", 
    "SubscriptionsFeature", 
    "WotPlusAccountDashboardWidgetLogger", 
    "dependency", 
    "replaceNoneKwargsModel", 
    "showSubscriptionsPage"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.PLAYER_SUBSCRIPTIONS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

player_subscriptions_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "onClick", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logWidgetClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger"
}

**Additional Topics:** User Interface, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.account_dashboard.features.subscriptions_feature.showSubscriptionsPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger - **INHERITS** -> uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsEntryPointModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.AccountDashboardFeature._member_type_ (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.subscriptions_feature.SubscriptionsFeature._SubscriptionsFeature__onServerSettingsChanged (Runtime class dictionary)