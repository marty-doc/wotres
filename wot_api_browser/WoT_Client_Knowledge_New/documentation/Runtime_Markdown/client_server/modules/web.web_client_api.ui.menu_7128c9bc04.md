# web.web_client_api.ui.menu

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.menu
- **Objects:** 48
- **Updated:** 2026-12-02 11:23:47

## Objects

### web.web_client_api.ui.menu

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/menu.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CustomUserCMHandler", 
    "Field", 
    "IAppLoader", 
    "IBrowserController", 
    "UserMenuWebApiMixin", 
    "W2CSchema", 
    "WebCommandException", 
    "_UserMenuSchema", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "long", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.CONTEXT_MENU_HANDLER_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### web.web_client_api.ui.menu.CustomUserCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_addCustomInfo", 
    "_excludeOptions", 
    "_generateOptions", 
    "fini", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.CustomUserCMHandler._addCustomInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.CustomUserCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.CustomUserCMHandler._excludeOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.CustomUserCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.CustomUserCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.CustomUserCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.CustomUserCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.CustomUserCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.CustomUserCMHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.CustomUserCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader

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

### web.web_client_api.ui.menu.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.menu.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.menu.UserMenuWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "browserController", 
    "userMenu"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.UserMenuWebApiMixin.userMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.UserMenuWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.menu._UserMenuSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "clan_abbrev", 
    "custom_items", 
    "custom_items_after_end", 
    "excluded_items", 
    "spa_id", 
    "user_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.menu.long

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.menu.long.bit_length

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
  "owner_class": "web.web_client_api.ui.menu.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.menu.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.menu.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.menu.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.long - **DECLARES_METHOD** -> web.web_client_api.ui.menu.long.conjugate (Runtime class dictionary)
- web.web_client_api.ui.menu.long - **DECLARES_METHOD** -> web.web_client_api.ui.menu.long.bit_length (Runtime class dictionary)
- web.web_client_api.ui.menu.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.Field - **DECLARES_METHOD** -> web.web_client_api.ui.menu.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.menu.Field - **DECLARES_METHOD** -> web.web_client_api.ui.menu.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.menu.CustomUserCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- web.web_client_api.ui.menu.CustomUserCMHandler - **DECLARES_METHOD** -> web.web_client_api.ui.menu.CustomUserCMHandler.fini (Runtime class dictionary)
- web.web_client_api.ui.menu.CustomUserCMHandler - **DECLARES_METHOD** -> web.web_client_api.ui.menu.CustomUserCMHandler.onOptionSelect (Runtime class dictionary)
- web.web_client_api.ui.menu.CustomUserCMHandler - **DECLARES_METHOD** -> web.web_client_api.ui.menu.CustomUserCMHandler._excludeOptions (Runtime class dictionary)
- web.web_client_api.ui.menu.CustomUserCMHandler - **DECLARES_METHOD** -> web.web_client_api.ui.menu.CustomUserCMHandler._generateOptions (Runtime class dictionary)
- web.web_client_api.ui.menu.CustomUserCMHandler - **DECLARES_METHOD** -> web.web_client_api.ui.menu.CustomUserCMHandler._addCustomInfo (Runtime class dictionary)
- web.web_client_api.ui.menu - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.menu.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.menu.UserMenuWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.UserMenuWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.menu.UserMenuWebApiMixin.userMenu (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.load (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.getAllBrowsers (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.removeFilterHandler (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.addFilterHandler (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.getBrowser (Runtime class dictionary)
- web.web_client_api.ui.menu.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IBrowserController.delBrowser (Runtime class dictionary)
- web.web_client_api.ui.menu.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.menu.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.changeSpace (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getWaitingWorker (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.createBattle (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.switchAccountEntity (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.attachCursor (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getAppStateID (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.fini (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.createLobby (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.detachCursor (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.showLobby (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getSpaceID (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.syncCursor (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.destroyLobby (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getDefBattleApp (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.init (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.getApp (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.handleKey (Runtime class dictionary)
- web.web_client_api.ui.menu.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.menu.IAppLoader.destroyBattle (Runtime class dictionary)
- web.web_client_api.ui.menu._UserMenuSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)