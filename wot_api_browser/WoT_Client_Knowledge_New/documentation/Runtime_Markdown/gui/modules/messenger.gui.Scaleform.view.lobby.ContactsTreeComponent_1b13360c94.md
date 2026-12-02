# messenger.gui.Scaleform.view.lobby.ContactsTreeComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.ContactsTreeComponent
- **Objects:** 67
- **Updated:** 2026-12-02 11:21:52

## Objects

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/ContactsTreeComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_CHARS_LENGTH", 
    "ACCOUNT_NAME_MIN_CHARS_LENGTH", 
    "ContactsDataProvider", 
    "ContactsTreeComponent", 
    "ContactsTreeComponentMeta", 
    "Event", 
    "MESSENGER", 
    "absolute_import", 
    "makeString", 
    "normalizeGroupId"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ACCOUNT_NAME_MAX_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ACCOUNT_NAME_MIN_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_ContactsDataProvider__me_onClanMembersListChanged", 
    "_ContactsDataProvider__me_onEmptyGroupsChanged", 
    "_ContactsDataProvider__me_onFriendshipRequestsAdded", 
    "_ContactsDataProvider__me_onFriendshipRequestsUpdated", 
    "_ContactsDataProvider__me_onNotesListReceived", 
    "_ContactsDataProvider__me_onUserActionReceived", 
    "_ContactsDataProvider__me_onUserStatusUpdated", 
    "_ContactsDataProvider__me_onUsersListReceived", 
    "_ContactsDataProvider__onSettingsChanged", 
    "_ContactsDataProvider__setEmpty", 
    "_ContactsDataProvider__updateCollection", 
    "_ContactsDataProvider__updateContacts", 
    "_dispose", 
    "addContactsListeners", 
    "buildList", 
    "collection", 
    "emptyItem", 
    "getContactsList", 
    "hasDisplayingContacts", 
    "isEmpty", 
    "pyRequestItemRange", 
    "removeContactsListeners", 
    "setFormationsVisible", 
    "setFriendsGroupMutable", 
    "setFriendsVisible", 
    "setOnlineMode", 
    "setOthersVisible", 
    "setSearchFilter", 
    "setShowEmptyGroups", 
    "settingsCore", 
    "toggleGroup", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, include, exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contacts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contacts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__setEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contacts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.addContactsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.getContactsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.hasDisplayingContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.removeContactsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFormationsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsGroupMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOnlineMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOthersVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setSearchFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, searchCriteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setShowEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.toggleGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LIST_EMPTY_STATE", 
    "_ContactsTreeComponent__onTotalStatusChanged", 
    "_dispose", 
    "_populate", 
    "_setSearchInfo", 
    "_updateListState", 
    "getMainDP", 
    "hasDisplayingContacts", 
    "onGroupSelected", 
    "searchLocalContact", 
    "showContacts"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ContactsTreeComponentMeta.ContactsTreeComponentMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._setSearchInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._updateListState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.getMainDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.hasDisplayingContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.onGroupSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainGroup, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.searchLocalContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.showContacts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_getMainDPS", 
    "as_setInitDataS", 
    "as_updateInfoMessageS", 
    "hasDisplayingContacts", 
    "onGroupSelected", 
    "searchLocalContact"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_getMainDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_updateInfoMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enableSearchInput, title, message, warn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.hasDisplayingContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.onGroupSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainGroup, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.searchLocalContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.normalizeGroupId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.ContactsTreeComponentMeta.ContactsTreeComponentMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.showContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._setSearchInfo (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._ContactsTreeComponent__onTotalStatusChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.searchLocalContact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent._updateListState (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.onGroupSelected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponent.getMainDP (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_updateInfoMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.searchLocalContact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_setInitDataS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.onGroupSelected (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsTreeComponentMeta.as_getMainDPS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsGroupMutable (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setShowEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.addContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.hasDisplayingContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.getContactsList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onFriendshipRequestsAdded (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onNotesListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__setEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.removeContactsListeners (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onEmptyGroupsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOnlineMode (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setSearchFilter (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__onSettingsChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.collection (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFormationsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setOthersVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.pyRequestItemRange (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateCollection (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onClanMembersListChanged (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.toggleGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__updateContacts (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.setFriendsVisible (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent.ContactsDataProvider._ContactsDataProvider__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsTreeComponent - **IMPORTS** -> Event (Runtime module namespace reference)