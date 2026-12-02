# messenger.gui.Scaleform.view.lobby.ContactsListPopover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.ContactsListPopover
- **Objects:** 202
- **Updated:** 2026-12-02 11:21:52

## Objects

### messenger.gui.Scaleform.view.lobby.ContactsListPopover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/ContactsListPopover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "CONTACTS", 
    "CONTACTS_ALIASES", 
    "ContactsCMListener", 
    "ContactsListPopover", 
    "ContactsListPopoverMeta", 
    "ILobbyContext", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "R", 
    "UsersStorage", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "long", 
    "normalizeGroupId", 
    "proto_getter", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CONTACTS

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "CAN_MOVE_TO_FRIENDS_GROUPS_IDS", 
    "CLAN_GROUP_RESERVED_ID", 
    "CONTACTS_LIST_GROUP_CATEGORY_LINKAGE", 
    "CONTACTS_LIST_MAIN_CATEGORY_LINKAGE", 
    "CONTACTS_LIST_USER_ROSTER_ITEM_RENDERER_LINKAGE", 
    "CONTACTS_MENAGE_MESSAGES_GROUP", 
    "CONTACTS_MENAGE_MESSAGES_NORMALLY", 
    "CONTACTS_POPOVER", 
    "CONTACTS_SETTINGS_VIEW_ALIAS", 
    "CONTACTS_SETTINGS_VIEW_LINKAGE", 
    "CONTACTS_TREE", 
    "CONTACT_CREATE_NOTE_VIEW_ALIAS", 
    "CONTACT_EDIT_NOTE_VIEW_ALIAS", 
    "CONTACT_NOTE_MANAGE_LINKAGE", 
    "FIND_CONTACT_VIEW_ALIAS", 
    "FIND_CONTACT_VIEW_LINKAGE", 
    "GROUP_CAN_BE_MANAGED", 
    "GROUP_CREATE_VIEW_ALIAS", 
    "GROUP_DELETE_VIEW_ALIAS", 
    "GROUP_DELETE_VIEW_LINKAGE", 
    "GROUP_FORMATIONS_CATEGORY_ID", 
    "GROUP_FRIENDS_CATEGORY_ID", 
    "GROUP_IS_DROP_ALLOWED", 
    "GROUP_IS_RESIZABLE", 
    "GROUP_MANAGE_VIEW_LINKAGE", 
    "GROUP_OTHER_CATEGORY_ID", 
    "GROUP_RENAME_VIEW_ALIAS", 
    "IGNORED_GROUP_RESERVED_ID", 
    "PENDING_FRIENDS_GROUP_RESERVED_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRemoveGroup", 
    "startListenContextMenu", 
    "stopListenContextMenu"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onCreateContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onRemoveGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.startListenContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.stopListenContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ContactsListPopover__moveToFriendProcess", 
    "_ContactsListPopover__moveToGroupProcess", 
    "_ContactsListPopover__onEmptyGroupsChanged", 
    "_ContactsListPopover__onGroupToggled", 
    "_ContactsListPopover__onPluginConnected", 
    "_ContactsListPopover__onPluginDisconnected", 
    "_ContactsListPopover__onSettingsChanged", 
    "_dispose", 
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRegisterFlashComponent", 
    "_onRemoveGroup", 
    "_populate", 
    "addToFriends", 
    "addToIgnored", 
    "as_showWaitingS", 
    "changeGroup", 
    "copyIntoGroup", 
    "getContactListSettings", 
    "isEnabledInRoaming", 
    "lobbyContext", 
    "onWindowClose", 
    "proto", 
    "pyTree", 
    "settingsCore", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta", 
    "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToFriendProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, contactName, targetGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToGroupProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, targetGroupId, excludeGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onEmptyGroupsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, include, exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onGroupToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID, groupName, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protoType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onCreateContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRemoveGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.changeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbId, contactName, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.copyIntoGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contactDbId, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.getContactListSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.isEnabledInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.pyTree

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addToFriends", 
    "addToIgnored", 
    "as_createContactNoteS", 
    "as_editContactNoteS", 
    "as_editGroupS", 
    "as_removeGroupS", 
    "as_setInitInfoS", 
    "changeGroup", 
    "copyIntoGroup", 
    "isEnabledInRoaming"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_createContactNoteS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editContactNoteS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editGroupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_removeGroupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_setInitInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.changeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbId, contactName, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.copyIntoGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contactDbId, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.isEnabledInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.R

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

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.long"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.long"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.normalizeGroupId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsListPopover.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.view.lobby.ContactsListPopover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.update (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.CONTACTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **INHERITS** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **INHERITS** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.getContactListSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginConnected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onGroupToggled (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onPluginDisconnected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToGroupProcess (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.pyTree (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onSettingsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__onEmptyGroupsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover._ContactsListPopover__moveToFriendProcess (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.as_showWaitingS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopover.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.stopListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener.startListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsCMListener._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.long - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.long.conjugate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.long - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.long.bit_length (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNotificationDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilterDefaults (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._getValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.completeVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearCache (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCounters (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNotifications (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setNewbieHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._readUserSection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isCleanPC (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getUIFlag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.rebindKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.convert (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFavorites (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getSettingsDefault (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleHints (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getManualData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings._setValue (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.onSettingsChanging (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearVersionedRules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.AccountSettings.setSessionSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_setInitInfoS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_removeGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_createContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.ContactsListPopoverMeta.as_editContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover.proto_getter.get (Runtime class dictionary)