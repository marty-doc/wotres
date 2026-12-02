# helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers
- **Objects:** 82
- **Updated:** 2026-12-02 11:18:09

## Objects

### helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 98, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ClanQuestButtonHandler", 
    "ClanSupplyQuestButtonHandler", 
    "DecalMap", 
    "EdgeDetectColorController", 
    "EffectMaterialCalculation", 
    "EffectsList", 
    "EntityExtra", 
    "ExitCode", 
    "LOC_VERSION_FILE_PATH", 
    "LOG_CURRENT_EXCEPTION", 
    "LightingGenerationMode", 
    "OfflineMode", 
    "PixieBG", 
    "PixieNode", 
    "RSSDownloader", 
    "ReferralButtonHandler", 
    "ResMgr", 
    "SoftException", 
    "StubCollisionComponent", 
    "VERSION_FILE_PATH", 
    "_CLIENT_VERSION", 
    "_g_alphabetOrderExcept", 
    "_getSymOrderIdx", 
    "absolute_import", 
    "aop", 
    "base64_utils", 
    "blueprint_generator", 
    "bots", 
    "bound_effects", 
    "caches", 
    "collisions", 
    "constants", 
    "dependency", 
    "drr_scale", 
    "enum", 
    "epic_game", 
    "events_handler", 
    "feedparser", 
    "fixed_dict", 
    "func_utils", 
    "gEffectsDisabled", 
    "game_mode_emulator", 
    "getClientLanguage", 
    "getClientOverride", 
    "getClientVersion", 
    "getFullClientVersion", 
    "getHelperServicesConfig", 
    "getLanguageCode", 
    "getLocalizedData", 
    "getPreferencesDirPath", 
    "getShortClientVersion", 
    "getVisibilityControllerMask", 
    "gui_utils", 
    "html", 
    "http", 
    "i18n", 
    "ingame_tournament_helper", 
    "int2roman", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlayerExist", 
    "isShowingKillCam", 
    "laser_sight_matrix_provider", 
    "local_cache", 
    "log", 
    "newFakeModel", 
    "os", 
    "platform", 
    "prefab_effects", 
    "rest_bonus", 
    "ro_property", 
    "round_py2_style_int", 
    "server_settings", 
    "setHangarVisibility", 
    "statistics", 
    "strcmp", 
    "threads", 
    "time_utils", 
    "tips", 
    "trajectory_drawer", 
    "unicode", 
    "unicodeToStr", 
    "unicode_from_utf8", 
    "uniprof", 
    "version", 
    "viewitems", 
    "web"
  ]
}

### helpers.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.ClanQuestButtonHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Missions and Objectives

### helpers.ClanQuestButtonHandler.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.ClanQuestButtonHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Missions and Objectives

### helpers.ClanSupplyQuestButtonHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Missions and Objectives

### helpers.ClanSupplyQuestButtonHandler.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.ClanSupplyQuestButtonHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Missions and Objectives

### helpers.ExitCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### helpers.ExitCode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.ExitCode"
}

**Additional Topics:** Localization and Text

### helpers.LOC_VERSION_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../loc_version.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### helpers.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.ReferralButtonHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### helpers.ReferralButtonHandler.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.ReferralButtonHandler"
}

**Additional Topics:** Events and Handlers

### helpers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### helpers.VERSION_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../version.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### helpers._CLIENT_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

v.2.4.2.1 #1011

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication

### helpers._getSymOrderIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (symbol)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.gEffectsDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### helpers.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Localization and Text

### helpers.getClientOverride

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.getHelperServicesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### helpers.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.getLocalizedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.getPreferencesDirPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### helpers.getShortClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.getVisibilityControllerMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controlModes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Entities and Components

### helpers.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### helpers.isPlayerExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.isShowingKillCam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.newFakeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### helpers.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### helpers.setHangarVisibility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isVisible)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Hangar and Garage

### helpers.strcmp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (word1, word2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.unicode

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

**Additional Topics:** Localization and Text

### helpers.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.decode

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.encode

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.endswith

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.find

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.istitle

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rfind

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rsplit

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.split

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.startswith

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.strip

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.translate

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
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.unicode"
}

**Additional Topics:** Localization and Text

### helpers.unicodeToStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- helpers - **IMPORTS** -> helpers.EdgeDetectColorController (Runtime module namespace reference)
- helpers.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.upper (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isnumeric (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.startswith (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.lstrip (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rpartition (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.replace (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isdigit (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.endswith (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.splitlines (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.expandtabs (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.strip (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.ljust (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isdecimal (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rjust (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isalnum (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rindex (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.capitalize (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.format (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.find (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.decode (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isalpha (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.split (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rstrip (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode._formatter_parser (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.translate (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.istitle (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.index (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.swapcase (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.islower (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.zfill (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rsplit (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.encode (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.count (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.lower (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.join (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.center (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.partition (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.rfind (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isspace (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode._formatter_field_name_split (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.title (Runtime class dictionary)
- helpers.unicode - **DECLARES_METHOD** -> helpers.unicode.isupper (Runtime class dictionary)
- helpers - **IMPORTS** -> helpers.aop (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.bound_effects (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.PixieBG (Runtime module namespace reference)
- helpers.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.fixed_dict (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.DecalMap (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.events_handler (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.platform (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.PixieNode (Runtime module namespace reference)
- helpers.ReferralButtonHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.ReferralButtonHandler - **DECLARES_METHOD** -> helpers.ReferralButtonHandler.invoke (Runtime class dictionary)
- helpers.ClanSupplyQuestButtonHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.ClanSupplyQuestButtonHandler - **DECLARES_METHOD** -> helpers.ClanSupplyQuestButtonHandler.invoke (Runtime class dictionary)
- helpers - **IMPORTS** -> helpers.web (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.caches (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.statistics (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.log (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.blueprint_generator (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.ingame_tournament_helper (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.version (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.ro_property (Runtime module namespace reference)
- helpers - **IMPORTS** -> constants (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.tips (Runtime module namespace reference)
- helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.gui_utils (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.feedparser (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.drr_scale (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.http (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.LightingGenerationMode (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.EntityExtra (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.local_cache (Runtime module namespace reference)
- helpers - **IMPORTS** -> enum (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.StubCollisionComponent (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.epic_game (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.CallbackDelayer (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.rest_bonus (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.trajectory_drawer (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.threads (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.RSSDownloader (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.base64_utils (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.bots (Runtime module namespace reference)
- helpers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers - **IMPORTS** -> helpers.func_utils (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.prefab_effects (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.laser_sight_matrix_provider (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.OfflineMode (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.EffectMaterialCalculation (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.collisions (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- helpers.ClanQuestButtonHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.ClanQuestButtonHandler - **DECLARES_METHOD** -> helpers.ClanQuestButtonHandler.invoke (Runtime class dictionary)
- helpers - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- helpers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.game_mode_emulator (Runtime module namespace reference)
- helpers - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- helpers - **IMPORTS** -> os (Runtime module namespace reference)
- helpers.ExitCode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- helpers.ExitCode - **DECLARES_METHOD** -> helpers.ExitCode._member_type_ (Runtime class dictionary)