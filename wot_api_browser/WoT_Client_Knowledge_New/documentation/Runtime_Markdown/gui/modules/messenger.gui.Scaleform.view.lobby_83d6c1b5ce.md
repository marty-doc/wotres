# messenger.gui.Scaleform.view.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby
- **Objects:** 36
- **Updated:** 2026-12-02 11:21:51

## Objects

### messenger.gui.Scaleform.view.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_CHARS_LENGTH", 
    "ACCOUNT_NAME_MIN_CHARS_LENGTH", 
    "BaseContactView", 
    "CONTACTS_ALIASES", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "ChannelComponent", 
    "ChannelsManagementWindow", 
    "ComponentSettings", 
    "ConnectToSecureChannelWindow", 
    "ContactsCMListener", 
    "ContactsListPopover", 
    "ContactsSettingsView", 
    "ContactsTreeComponent", 
    "EVENT_BUS_SCOPE", 
    "FAQWindow", 
    "GroupDeleteView", 
    "GroupedViewSettings", 
    "LazyChannelWindow", 
    "LobbyChannelWindow", 
    "MESSENGER_VIEW_ALIAS", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "SearchContactView", 
    "SimpleChannelWindow", 
    "WindowLayer", 
    "_MessengerPackageBusinessHandler", 
    "absolute_import", 
    "antispam_message", 
    "app_settings", 
    "contact_manage_note_views", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewName", 
    "getViewSettings", 
    "group_manage_views"
  ]
}

### messenger.gui.Scaleform.view.lobby.ACCOUNT_NAME_MAX_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.ACCOUNT_NAME_MIN_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.CONTACTS_ALIASES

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

### messenger.gui.Scaleform.view.lobby.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ComponentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### messenger.gui.Scaleform.view.lobby.EVENT_BUS_SCOPE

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

### messenger.gui.Scaleform.view.lobby.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### messenger.gui.Scaleform.view.lobby.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.GroupedViewSettings"
}

### messenger.gui.Scaleform.view.lobby.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.GroupedViewSettings"
}

### messenger.gui.Scaleform.view.lobby.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.GroupedViewSettings"
}

### messenger.gui.Scaleform.view.lobby.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.PackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.WindowLayer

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

### messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MessengerPackageBusinessHandler__showLazyChannelWindow", 
    "_MessengerPackageBusinessHandler__showLobbyChannelWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler._MessengerPackageBusinessHandler__showLazyChannelWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler._MessengerPackageBusinessHandler__showLobbyChannelWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler"
}

### messenger.gui.Scaleform.view.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.antispam_message (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.SimpleChannelWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.LobbyChannelWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler._MessengerPackageBusinessHandler__showLazyChannelWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby._MessengerPackageBusinessHandler._MessengerPackageBusinessHandler__showLobbyChannelWindow (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.CONTACTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ContactsListPopover (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.GroupDeleteView (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.group_manage_views (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.SearchContactView (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ContactsSettingsView (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ChannelComponent (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ConnectToSecureChannelWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.FAQWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.BaseContactView (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.LazyChannelWindow (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby - **IMPORTS** -> messenger.gui.Scaleform.view.lobby.ContactsTreeComponent (Runtime module namespace reference)