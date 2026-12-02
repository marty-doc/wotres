# messenger.m_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.m_settings
- **Objects:** 97
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.m_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/m_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "Event", 
    "ISettingsCore", 
    "LOG_ERROR", 
    "MessageTemplates", 
    "MessengerSettings", 
    "XMLCollection", 
    "_BattleMessageLifeCycle", 
    "_BattleSettings", 
    "_ColorScheme", 
    "_LobbySettings", 
    "_ServiceChannelSettings", 
    "_UserPrefs", 
    "_getAccountRepository", 
    "_makeDefUserPrefs", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "doc_loaders", 
    "namedtuple", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_make", 
    "_makeBgIconsData", 
    "_makeButtonData", 
    "format", 
    "groupID", 
    "lifeTime", 
    "priority"
  ], 
  "bases": [
    "helpers.html.templates.XMLCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates._makeBgIconsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates._makeButtonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceID, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates.groupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates.lifeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessageTemplates.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessageTemplates"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_MessengerSettings__accs_onSettingsChanged", 
    "_MessengerSettings__colorsSchemes", 
    "_MessengerSettings__defaultUserPrefsSnapshot", 
    "_MessengerSettings__eManager", 
    "_MessengerSettings__isUserPrefsInited", 
    "_MessengerSettings__messageFormatters", 
    "battle", 
    "fini", 
    "getColorScheme", 
    "htmlTemplates", 
    "init", 
    "lobby", 
    "msgTemplates", 
    "onColorsSchemesUpdated", 
    "onUserPreferencesUpdated", 
    "resetBattleReceiverIfNeed", 
    "resetUserPreferences", 
    "saveUserPreferences", 
    "server", 
    "settingsCore", 
    "update", 
    "userPrefs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings._MessengerSettings__accs_onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.resetBattleReceiverIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.resetUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.saveUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.MessengerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.MessengerSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.XMLCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_make", 
    "load"
  ], 
  "bases": [
    "helpers.html.templates.Collection"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.XMLCollection._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.XMLCollection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.XMLCollection.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.XMLCollection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._BattleMessageLifeCycle

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_MessageInBattle(lifeTime, alphaSpeed)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alphaSpeed", 
    "lifeTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement

### messenger.m_settings._BattleMessageLifeCycle._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._BattleMessageLifeCycle._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _MessageInBattle object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._BattleMessageLifeCycle._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _MessageInBattle object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._BattleMessageLifeCycle.alphaSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement

### messenger.m_settings._BattleMessageLifeCycle.lifeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._BattleSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "alphaForLastMessages", 
    "battleRoyaleTooltip", 
    "chatIsLockedCountryControlToolTipText", 
    "chatIsLockedOtherControlToolTipText", 
    "chatIsLockedParentalControlToolTipText", 
    "chatIsLockedToolTipText", 
    "hintText", 
    "inactiveStateAlpha", 
    "lastReceiver", 
    "lifeTimeRecoveredMessages", 
    "messageFormat", 
    "messageLifeCycle", 
    "numberOfMessagesInHistory", 
    "receivers", 
    "recoveredLatestMessages", 
    "targetFormat", 
    "toolTipText", 
    "toolTipTextWithMuteInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getColor", 
    "getColors", 
    "getColorsNames", 
    "getDefColorName", 
    "getHexStr", 
    "iterColors", 
    "iterHexs", 
    "setCurrent"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.getColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.getColorsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.getDefColorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.getHexStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.iterColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.iterHexs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ColorScheme.setCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ColorScheme"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._LobbySettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LobbySettings__messageFormats", 
    "badWordFormat", 
    "getMessageFormat", 
    "messageRawFormat", 
    "onSettingsLoaded", 
    "serviceChannel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._LobbySettings.getMessageFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._LobbySettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._LobbySettings.onSettingsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, root)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._LobbySettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ServiceChannelSettings(highPriorityMsgLifeTime, highPriorityMsgAlphaSpeed, mediumPriorityMsgLifeTime, mediumPriorityMsgAlphaSpeed, stackLength, padding)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "highPriorityMsgAlphaSpeed", 
    "highPriorityMsgLifeTime", 
    "mediumPriorityMsgAlphaSpeed", 
    "mediumPriorityMsgLifeTime", 
    "padding", 
    "stackLength"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ServiceChannelSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ServiceChannelSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.highPriorityMsgAlphaSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.highPriorityMsgLifeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgAlphaSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgLifeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.padding

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._ServiceChannelSettings.stackLength

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_UserPrefs(version, datetimeIdx, enableOlFilter, enableSpamFilter, invitesFromFriendsOnly, storeReceiverInBattle, disableBattleChat, chatContactsListOnly, receiveFriendshipRequest, receiveInvitesInBattle)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatContactsListOnly", 
    "datetimeIdx", 
    "disableBattleChat", 
    "enableOlFilter", 
    "enableSpamFilter", 
    "invitesFromFriendsOnly", 
    "receiveFriendshipRequest", 
    "receiveInvitesInBattle", 
    "storeReceiverInBattle", 
    "version"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.m_settings._UserPrefs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _UserPrefs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _UserPrefs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.chatContactsListOnly

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.datetimeIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.disableBattleChat

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.enableOlFilter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.enableSpamFilter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.invitesFromFriendsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.receiveFriendshipRequest

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### messenger.m_settings._UserPrefs.receiveInvitesInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._UserPrefs.storeReceiverInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### messenger.m_settings._UserPrefs.version

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._getAccountRepository

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings._makeDefUserPrefs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.m_settings.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### messenger.m_settings.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- messenger.m_settings.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.m_settings.defaultdict - **DECLARES_METHOD** -> messenger.m_settings.defaultdict.copy (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings._BattleMessageLifeCycle - **DECLARES_METHOD** -> messenger.m_settings._BattleMessageLifeCycle._make (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle - **DECLARES_METHOD** -> messenger.m_settings._BattleMessageLifeCycle._replace (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle - **DECLARES_METHOD** -> messenger.m_settings._BattleMessageLifeCycle._asdict (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle - **DECLARES_PROPERTY** -> messenger.m_settings._BattleMessageLifeCycle.lifeTime (Runtime property descriptor)
- messenger.m_settings._BattleMessageLifeCycle - **DECLARES_PROPERTY** -> messenger.m_settings._BattleMessageLifeCycle.alphaSpeed (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgLifeTime (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.padding (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_METHOD** -> messenger.m_settings._ServiceChannelSettings._replace (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_METHOD** -> messenger.m_settings._ServiceChannelSettings._asdict (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.stackLength (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.highPriorityMsgLifeTime (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgAlphaSpeed (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_METHOD** -> messenger.m_settings._ServiceChannelSettings._make (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings - **DECLARES_PROPERTY** -> messenger.m_settings._ServiceChannelSettings.highPriorityMsgAlphaSpeed (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_PROPERTY** -> messenger.m_settings.ISettingsCore.isReady (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.fini (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_PROPERTY** -> messenger.m_settings.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.clear (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_PROPERTY** -> messenger.m_settings.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.init (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_PROPERTY** -> messenger.m_settings.ISettingsCore.storages (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **DECLARES_PROPERTY** -> messenger.m_settings.ISettingsCore.options (Runtime property descriptor)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore - **DECLARES_METHOD** -> messenger.m_settings.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings._MessengerSettings__accs_onSettingsChanged (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.resetBattleReceiverIfNeed (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.update (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.fini (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.saveUserPreferences (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.getColorScheme (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.init (Runtime class dictionary)
- messenger.m_settings.MessengerSettings - **DECLARES_METHOD** -> messenger.m_settings.MessengerSettings.resetUserPreferences (Runtime class dictionary)
- messenger.m_settings.XMLCollection - **INHERITS** -> helpers.html.templates.Collection (Runtime class __bases__)
- messenger.m_settings.XMLCollection - **DECLARES_METHOD** -> messenger.m_settings.XMLCollection.load (Runtime class dictionary)
- messenger.m_settings.XMLCollection - **DECLARES_METHOD** -> messenger.m_settings.XMLCollection._make (Runtime class dictionary)
- messenger.m_settings.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_settings.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.m_settings.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.m_settings.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.m_settings.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **INHERITS** -> helpers.html.templates.XMLCollection (Runtime class __bases__)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates.format (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates._make (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates._makeButtonData (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates.priority (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates.lifeTime (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates._makeBgIconsData (Runtime class dictionary)
- messenger.m_settings.MessageTemplates - **DECLARES_METHOD** -> messenger.m_settings.MessageTemplates.groupID (Runtime class dictionary)
- messenger.m_settings - **IMPORTS** -> messenger.doc_loaders (Runtime module namespace reference)
- messenger.m_settings._BattleSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.m_settings._ColorScheme - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.iterColors (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.getColor (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.getColorsNames (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.getDefColorName (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.getHexStr (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.getColors (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.iterHexs (Runtime class dictionary)
- messenger.m_settings._ColorScheme - **DECLARES_METHOD** -> messenger.m_settings._ColorScheme.setCurrent (Runtime class dictionary)
- messenger.m_settings._UserPrefs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.chatContactsListOnly (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_METHOD** -> messenger.m_settings._UserPrefs._make (Runtime class dictionary)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.storeReceiverInBattle (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_METHOD** -> messenger.m_settings._UserPrefs._replace (Runtime class dictionary)
- messenger.m_settings._UserPrefs - **DECLARES_METHOD** -> messenger.m_settings._UserPrefs._asdict (Runtime class dictionary)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.enableOlFilter (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.invitesFromFriendsOnly (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.receiveInvitesInBattle (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.datetimeIdx (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.enableSpamFilter (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.disableBattleChat (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.receiveFriendshipRequest (Runtime property descriptor)
- messenger.m_settings._UserPrefs - **DECLARES_PROPERTY** -> messenger.m_settings._UserPrefs.version (Runtime property descriptor)
- messenger.m_settings._LobbySettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.m_settings._LobbySettings - **DECLARES_METHOD** -> messenger.m_settings._LobbySettings.onSettingsLoaded (Runtime class dictionary)
- messenger.m_settings._LobbySettings - **DECLARES_METHOD** -> messenger.m_settings._LobbySettings.getMessageFormat (Runtime class dictionary)
- messenger.m_settings - **IMPORTS** -> Event (Runtime module namespace reference)