# messenger.gui.Scaleform.data.contacts_vo_converter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.data.contacts_vo_converter
- **Objects:** 311
- **Updated:** 2026-12-02 11:21:49

## Objects

### messenger.gui.Scaleform.data.contacts_vo_converter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/data/contacts_vo_converter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "CONTACTS_ALIASES", 
    "CategoryConverter", 
    "ClanConverter", 
    "ContactConverter", 
    "FriendsGroupsConverter", 
    "FriendsWoGroupConverter", 
    "GroupConverter", 
    "I18N_MESSENGER", 
    "IContactsConverter", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IgnoredConverter", 
    "MessengerStorageDescriptor", 
    "OnlineOnlyCondition", 
    "OnlineTotalCondition", 
    "R", 
    "RES_ICONS", 
    "RqFriendshipConverter", 
    "TotalCondition", 
    "USER_TAG", 
    "UsersStorage", 
    "WG_GAMES", 
    "_CACHED_ICONS_TAGS", 
    "_CATEGORY_I18N_KEY", 
    "_ContactsConverter", 
    "_DEF_RULES", 
    "_FRIENDS_RULES", 
    "_GroupCondition", 
    "_IGNORED_RULES", 
    "_MUTABLE_RULE", 
    "_WOT_GAME_RESOURCE", 
    "_setMutableRule", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "escape", 
    "g_preDefinedHosts", 
    "g_settings", 
    "i18n", 
    "makeClanFullName", 
    "makeContactStatusDescription", 
    "makeHtmlString", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CONTACTS_ALIASES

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_categoryID", 
    "_rules", 
    "_userString", 
    "getCategoryID", 
    "makeBaseVO", 
    "makeVO", 
    "setMutable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.getCategoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeBaseVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.setMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getGuiID", 
    "isEmpty", 
    "setClanAbbrev"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.getGuiID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.setClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanAbbrev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_colors", 
    "_getColors", 
    "getColor", 
    "getGuiResourceID", 
    "getIcons", 
    "lobbyContext", 
    "makeBaseUserProps", 
    "makeIconTag", 
    "makeVO", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter._getColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, isOnline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getGuiResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeBaseUserProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeIconTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_FriendsGroupsConverter__parentCategory", 
    "_conditionClass", 
    "_groups", 
    "_mapping", 
    "_rules", 
    "_showEmptyItem", 
    "clear", 
    "getContacts", 
    "getGroup", 
    "hasContact", 
    "hasContacts", 
    "isEmpty", 
    "makeVO", 
    "removeContact", 
    "removeGroups", 
    "setConditionClass", 
    "setContact", 
    "setGroups", 
    "setMutable", 
    "showEmptyItem", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setConditionClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.showEmptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.FriendsWoGroupConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_GroupConverter__makeBaseVO", 
    "_criteria", 
    "_isOpened", 
    "_name", 
    "_parentCategory", 
    "_rules", 
    "clear", 
    "getCriteria", 
    "getGuiID", 
    "getName", 
    "makeVO", 
    "setMutable", 
    "setOpened", 
    "toggle"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter._GroupConverter__makeBaseVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getGuiID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Progression and Economy

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getContacts", 
    "hasContact", 
    "hasContacts", 
    "makeVO", 
    "removeContact", 
    "setContact"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.getContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.removeContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.setContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Localization and Text

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getGuiID"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter.getGuiID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "set", 
    "validate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_makeHtmlString", 
    "_online", 
    "clear", 
    "remove", 
    "set", 
    "validate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition._makeHtmlString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.gui.Scaleform.data.contacts_vo_converter.R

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

**Additional Topics:** Social Features and Communication, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Hangar and Garage

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Crew and Skills, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Progression and Economy

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Events and Handlers, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, File System and Packages

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Store and Purchases

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Store and Purchases

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Missions and Objectives

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Store and Purchases

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Missions and Objectives

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Missions and Objectives

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Vehicles

### messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getGuiID"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter.getGuiID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeHtmlString"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition._makeHtmlString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.WG_GAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "BLITZ", 
    "GENERALS", 
    "MOB", 
    "TANKS", 
    "WARPLANES", 
    "WARSHIPS", 
    "WEB"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_condition", 
    "_contacts", 
    "_converter", 
    "_makeContactVO", 
    "_matchPattern", 
    "_parent", 
    "_showEmptyItem", 
    "clear", 
    "getContacts", 
    "hasContact", 
    "hasContacts", 
    "isEmpty", 
    "makeEmptyRow", 
    "makeVO", 
    "removeContact", 
    "setConditionClass", 
    "setContact", 
    "showEmptyItem"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._makeContactVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._matchPattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pattern, contacts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.getContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeEmptyRow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.removeContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setConditionClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clazz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setContact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.showEmptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._DEF_RULES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._FRIENDS_RULES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_allIDs", 
    "_htmlString", 
    "_makeHtmlString", 
    "clear", 
    "empty", 
    "exists", 
    "getHtmlString", 
    "remove", 
    "set", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition._makeHtmlString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.exists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.getHtmlString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Security and Validation

### messenger.gui.Scaleform.data.contacts_vo_converter._IGNORED_RULES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._MUTABLE_RULE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter._WOT_GAME_RESOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BUSY", 
    "BUSY_BLIND", 
    "ONLINE", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, Resources and Configuration

### messenger.gui.Scaleform.data.contacts_vo_converter._setMutableRule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rules, flag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.escape

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.makeClanFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanAbbrev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.makeContactStatusDescription

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.data.contacts_vo_converter.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.getHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.exists (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.remove (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition.empty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter._GroupConverter__makeBaseVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.toggle (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.getCriteria (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.setOpened (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeEmptyRow (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setConditionClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._makeContactVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter._matchPattern (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IgnoredConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.removeGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.showEmptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setConditionClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.getGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.FriendsGroupsConverter.setGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getResource (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterNation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getMapPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getLevelIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getFilterLevel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getNationFlag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.FriendsWoGroupConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter._ContactsConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.update (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CONTACTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter._GroupCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.TotalCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.remove (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition._makeHtmlString (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isReady (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.fini (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.init (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.storages (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.options (Runtime property descriptor)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.isEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ClanConverter.setClanAbbrev (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineTotalCondition (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.validate (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.OnlineOnlyCondition.set (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter - **INHERITS** -> messenger.gui.Scaleform.data.contacts_vo_converter.GroupConverter (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.RqFriendshipConverter.getGuiID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.removeContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.getContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.clear (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContacts (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.hasContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.IContactsConverter.setContact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter._WOT_GAME_RESOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getColor (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getGuiResourceID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeIconTag (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.getIcons (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter._getColors (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.setMutable (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.getCategoryID (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeBaseVO (Runtime class dictionary)
- messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.data.contacts_vo_converter.CategoryConverter.makeVO (Runtime class dictionary)