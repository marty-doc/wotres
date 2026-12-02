# gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui
- **Objects:** 91
- **Updated:** 2026-12-02 11:00:39

## Objects

### gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 136, 
  "attribute_names": [
    "ALL_NATION_INDEX", 
    "ARENA_PERIOD", 
    "ActiveVehicleSeasonType", 
    "ClientHangarSpace", 
    "ClientUpdateManager", 
    "DEPTH_OF_Aim", 
    "DEPTH_OF_Battle", 
    "DEPTH_OF_BotsMenu", 
    "DEPTH_OF_GunMarker", 
    "DEPTH_OF_PlayerBonusesPanel", 
    "DEPTH_OF_Statistic", 
    "DEPTH_OF_VehicleMarker", 
    "DialogsInterface", 
    "GUI_CTRL_MODE_FLAG", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_NATIONS_ORDER_INDEX_REVERSED", 
    "GUI_NATIONS_ORDER_INDICES", 
    "GUI_SETTINGS", 
    "GuiSettings", 
    "HAS_DEV_RESOURCES", 
    "HTML_TEMPLATES_DIR_PATH", 
    "HTML_TEMPLATES_PATH_DELIMITER", 
    "HtmlTemplatesCache", 
    "IS_DEVELOPMENT", 
    "IngameSoundNotifications", 
    "InputHandler", 
    "NONE_NATION_NAME", 
    "Scaleform", 
    "SystemMessages", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "XMLCollection", 
    "_GuiSettings", 
    "_logger", 
    "_nationSortKeyByName", 
    "absolute_import", 
    "achievements", 
    "active_vehicle", 
    "anonymizer", 
    "app_loader", 
    "armor_flashlight", 
    "awards", 
    "badges", 
    "battle_control", 
    "battle_hints", 
    "battle_pass", 
    "battle_results", 
    "browser", 
    "challenges", 
    "clans", 
    "collection", 
    "customization", 
    "defaultdict", 
    "doc_loaders", 
    "dog_tag_composer", 
    "easy_tank_equip", 
    "entitlements", 
    "event_boards", 
    "filters", 
    "g_guiResetters", 
    "g_htmlTemplates", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_repeatKeyHandlers", 
    "g_tankActiveCamouflage", 
    "game_control", 
    "game_loading", 
    "getGuiServicesConfig", 
    "getNationIndex", 
    "gift_system", 
    "goodies", 
    "graphics_optimization_controller", 
    "hangar_cam_settings", 
    "hangar_cameras", 
    "hangar_config", 
    "hangar_presets", 
    "hangar_vehicle_appearance", 
    "hangar_vehicle_appearance_system", 
    "i", 
    "impl", 
    "ingame_help", 
    "integrated_auction", 
    "limited_ui", 
    "lobby_context", 
    "lobby_ctx_listener", 
    "lobby_state_machine", 
    "logging", 
    "login", 
    "lootbox_system", 
    "macroses", 
    "makeHtmlString", 
    "mapbox", 
    "marathon", 
    "mods", 
    "n", 
    "nationSortKeyByIndex", 
    "nations", 
    "new_order_list", 
    "offers", 
    "onRepeatKeyEvent", 
    "override_scaleform_views_manager", 
    "periodic_battles", 
    "pet_system", 
    "platform", 
    "prb_control", 
    "prebattle_hints", 
    "prestige", 
    "promo", 
    "ranked_battles", 
    "referral_program", 
    "selectable_reward", 
    "server_events", 
    "shared", 
    "shop", 
    "simple_turret_rotator", 
    "sounds", 
    "subhangar", 
    "tournament", 
    "training_room_external_handlers", 
    "turret_gun_angles", 
    "unicode", 
    "veh_mechanics", 
    "veh_post_progression", 
    "vehicle_view_states", 
    "viewvalues", 
    "wgcg", 
    "wgnc", 
    "winback", 
    "x"
  ]
}

**Additional Topics:** User Interface

### gui.ALL_NATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.ActiveVehicleSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActiveVehicleSeasonType__onSetActiveVehSeason", 
    "_ActiveVehicleSeasonType__updateServer", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

**Additional Topics:** User Interface, Vehicles

### gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.ActiveVehicleSeasonType.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeDescr, defaultSeasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

**Additional Topics:** User Interface, Vehicles

### gui.DEPTH_OF_Aim

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.DEPTH_OF_Battle

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, User Interface

### gui.DEPTH_OF_BotsMenu

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.DEPTH_OF_GunMarker

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.56

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Battle Interface and HUD, Turrets and Guns

### gui.DEPTH_OF_PlayerBonusesPanel

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.DEPTH_OF_Statistic

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.DEPTH_OF_VehicleMarker

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Interface and HUD, User Interface, Vehicles

### gui.GUI_CTRL_MODE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.HTML_TEMPLATES_DIR_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/{0:>s}.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, User Interface

### gui.HTML_TEMPLATES_PATH_DELIMITER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, User Interface

### gui.HtmlTemplatesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

**Additional Topics:** User Interface

### gui.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.NONE_NATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

none

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.XMLCollection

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

**Additional Topics:** User Interface

### gui.XMLCollection._make

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.XMLCollection"
}

**Additional Topics:** User Interface

### gui.XMLCollection.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.XMLCollection"
}

**Additional Topics:** User Interface

### gui._GuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GuiSettings__applyMacros", 
    "_GuiSettings__checkAndReplaceMacros", 
    "checkAndReplaceWebBridgeMacros", 
    "checkAndReplaceWebShopMacros", 
    "isEmpty", 
    "isGuiEnabled", 
    "isShowLanguageBar", 
    "lookup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings._GuiSettings__applyMacros

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings._GuiSettings__checkAndReplaceMacros

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootUrlName, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings.checkAndReplaceWebBridgeMacros

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings.checkAndReplaceWebShopMacros

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui._GuiSettings.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings.isGuiEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings.isShowLanguageBar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui._GuiSettings.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui._GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui._nationSortKeyByName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.defaultdict"
}

**Additional Topics:** User Interface

### gui.g_htmlTemplates

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.HtmlTemplatesCache"
}

**Additional Topics:** User Interface

### gui.g_tankActiveCamouflage

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.getGuiServicesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.getNationIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationOrderIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.i

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.n

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

italy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.nationSortKeyByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.onRepeatKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** Localization and Text, User Interface

### gui.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.unicode"
}

**Additional Topics:** User Interface, Localization and Text

### gui.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui - **IMPORTS** -> gui.shop (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.battle_results (Runtime module namespace reference)
- gui.HtmlTemplatesCache - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- gui - **IMPORTS** -> gui.lobby_context (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.entitlements (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.pet_system (Runtime module namespace reference)
- gui - **IMPORTS** -> nations (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.simple_turret_rotator (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.vehicle_view_states (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.customization (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.active_vehicle (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.sounds (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.integrated_auction (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.badges (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.ingame_help (Runtime module namespace reference)
- gui.GUI_CTRL_MODE_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui - **IMPORTS** -> gui.periodic_battles (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.game_control (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.Scaleform (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.battle_hints (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.filters (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.ranked_battles (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.graphics_optimization_controller (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.platform (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.override_scaleform_views_manager (Runtime module namespace reference)
- gui - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui - **IMPORTS** -> gui.server_events (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.armor_flashlight (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.tournament (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.GuiSettings (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.mapbox (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.wgcg (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.prb_control (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_presets (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.winback (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_cam_settings (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.clans (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.dog_tag_composer (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.IngameSoundNotifications (Runtime module namespace reference)
- gui.XMLCollection - **INHERITS** -> helpers.html.templates.Collection (Runtime class __bases__)
- gui.XMLCollection - **DECLARES_METHOD** -> gui.XMLCollection.load (Runtime class dictionary)
- gui.XMLCollection - **DECLARES_METHOD** -> gui.XMLCollection._make (Runtime class dictionary)
- gui - **IMPORTS** -> gui.mods (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_cameras (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.veh_post_progression (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.offers (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.doc_loaders (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.event_boards (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.browser (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.achievements (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.turret_gun_angles (Runtime module namespace reference)
- gui.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.upper (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isnumeric (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.startswith (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.lstrip (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rpartition (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.replace (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isdigit (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.endswith (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.splitlines (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.expandtabs (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.strip (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.ljust (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isdecimal (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rjust (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isalnum (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rindex (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.capitalize (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.format (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.find (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.decode (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isalpha (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.split (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rstrip (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode._formatter_parser (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.translate (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.istitle (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.index (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.swapcase (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.islower (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.zfill (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rsplit (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.encode (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.count (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.lower (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.join (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.center (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.partition (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.rfind (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isspace (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode._formatter_field_name_split (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.title (Runtime class dictionary)
- gui.unicode - **DECLARES_METHOD** -> gui.unicode.isupper (Runtime class dictionary)
- gui - **IMPORTS** -> gui.selectable_reward (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.app_loader (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.prebattle_hints (Runtime module namespace reference)
- gui._GuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings.isGuiEnabled (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings.checkAndReplaceWebShopMacros (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings._GuiSettings__checkAndReplaceMacros (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings.checkAndReplaceWebBridgeMacros (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings.isEmpty (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_PROPERTY** -> gui._GuiSettings.isShowLanguageBar (Runtime property descriptor)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings._GuiSettings__applyMacros (Runtime class dictionary)
- gui._GuiSettings - **DECLARES_METHOD** -> gui._GuiSettings.lookup (Runtime class dictionary)
- gui - **IMPORTS** -> gui.veh_mechanics (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.battle_control (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.lootbox_system (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.challenges (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.limited_ui (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.ClientHangarSpace (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.game_loading (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.subhangar (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.marathon (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.wgnc (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.lobby_ctx_listener (Runtime module namespace reference)
- gui - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui - **IMPORTS** -> gui.easy_tank_equip (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.referral_program (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.shared (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.ActiveVehicleSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason (Runtime class dictionary)
- gui.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer (Runtime class dictionary)
- gui.ActiveVehicleSeasonType - **DECLARES_METHOD** -> gui.ActiveVehicleSeasonType.get (Runtime class dictionary)
- gui.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.defaultdict - **DECLARES_METHOD** -> gui.defaultdict.copy (Runtime class dictionary)
- gui - **IMPORTS** -> gui.promo (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.ClientUpdateManager (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_vehicle_appearance (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.battle_pass (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.collection (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_vehicle_appearance_system (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.hangar_config (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.prestige (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.anonymizer (Runtime module namespace reference)
- gui - **EXPOSES_RUNTIME_INSTANCE** -> gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui - **IMPORTS** -> gui.macroses (Runtime module namespace reference)
- gui - **IMPORTS** -> logging (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.training_room_external_handlers (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.goodies (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.gift_system (Runtime module namespace reference)
- gui - **EXPOSES_RUNTIME_INSTANCE** -> gui.HtmlTemplatesCache (Instance found in module global namespace)
- gui - **IMPORTS** -> gui.impl (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.awards (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.login (Runtime module namespace reference)
- gui - **IMPORTS** -> gui.lobby_state_machine (Runtime module namespace reference)