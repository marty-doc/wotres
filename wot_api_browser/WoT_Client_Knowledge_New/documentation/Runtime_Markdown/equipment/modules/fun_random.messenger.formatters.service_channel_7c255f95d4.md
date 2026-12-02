# fun_random.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.messenger.formatters.service_channel
- **Objects:** 84
- **Updated:** 2026-12-02 10:59:55

## Objects

### fun_random.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunNotificationType", 
    "FunProgressionWatcher", 
    "FunRandomNewSubModesMessageDecorator", 
    "FunRandomNotificationsFormatter", 
    "FunSubModesWatcher", 
    "ILimitedUIController", 
    "LUI_RULES", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "R", 
    "ServiceChannelFormatter", 
    "_INFO_HEADER_TEMPLATE", 
    "_NEW_SUB_MODES_TEMPLATE", 
    "_WARNING_HEADER_TEMPLATE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "hasActiveProgression", 
    "hasSpecifiedSubModes", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunNotificationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "NEW_PROGRESSION", 
    "NEW_SUB_MODES", 
    "STOP_ALL_SUB_MODES", 
    "STOP_SUB_MODES", 
    "SWITCH_OFF_SUB_MODES", 
    "SWITCH_ON_SUB_MODES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunProgressionWatcher"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomNewSubModesMessageDecorator__updateButtons", 
    "_FunRandomNewSubModesMessageDecorator__updateSubModes", 
    "_HIDDEN_STATES", 
    "_make", 
    "clear"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator"
}

**Additional Topics:** Battle Modes and Scenarios, Python API and Object Model, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_FunRandomNotificationsFormatter__DECORATOR", 
    "_FunRandomNotificationsFormatter__LIMITED_UI", 
    "_FunRandomNotificationsFormatter__PRIORITY", 
    "_FunRandomNotificationsFormatter__TEMPLATE", 
    "_FunRandomNotificationsFormatter__addProgressionPath", 
    "_FunRandomNotificationsFormatter__limitedUIController", 
    "_formatNewProgression", 
    "_formatNewSubModes", 
    "_formatStopAllSubModes", 
    "_formatStopSubModes", 
    "_formatSwitchOffSubModes", 
    "_formatSwitchOnSubModes", 
    "_getMessageText", 
    "_getSubModesText", 
    "canBeEmpty", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._FunRandomNotificationsFormatter__addProgressionPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, textRes, isNewProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, File System and Packages, Progression and Economy

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Progression and Economy

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopAllSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOffSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOnSubModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModesIDs, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getMessageText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationType, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getSubModesText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModesIDs, multipleTextRes, singleTextRes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Localization and Text

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher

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

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### fun_random.messenger.formatters.service_channel.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.messenger.formatters.service_channel.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.messenger.formatters.service_channel.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### fun_random.messenger.formatters.service_channel._INFO_HEADER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

InformationHeaderSysMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### fun_random.messenger.formatters.service_channel._NEW_SUB_MODES_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FunRandomNewSubModes

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### fun_random.messenger.formatters.service_channel._WARNING_HEADER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WarningHeaderSysMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### fun_random.messenger.formatters.service_channel._logger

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### fun_random.messenger.formatters.service_channel.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### fun_random.messenger.formatters.service_channel.hasSpecifiedSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

## Relationships

- fun_random.messenger.formatters.service_channel.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.isInited (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserves (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.completeRule (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRules (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.isEnabled (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserves (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.version (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.stopObserve (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.configVersion (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.startObserve (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ILimitedUIController - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOnSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getSubModesText (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._getMessageText (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatStopAllSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatSwitchOffSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._FunRandomNotificationsFormatter__addProgressionPath (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNotificationsFormatter._formatNewProgression (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.ServiceChannelFormatter - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel - **IMPORTS** -> logging (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateButtons (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._make (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator.clear (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.FunRandomNewSubModesMessageDecorator._FunRandomNewSubModesMessageDecorator__updateSubModes (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.NotificationPriorityLevel - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.FunNotificationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.messenger.formatters.service_channel.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- fun_random.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData - **DECLARES_METHOD** -> fun_random.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- fun_random.messenger.formatters.service_channel.MessageData - **DECLARES_PROPERTY** -> fun_random.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)