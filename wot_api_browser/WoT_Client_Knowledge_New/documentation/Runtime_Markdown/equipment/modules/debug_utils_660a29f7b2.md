# debug_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/debug_utils
- **Objects:** 108
- **Updated:** 2026-12-02 10:58:50

## Objects

### debug_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/debug_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "BigWorld", 
    "CRITICAL_ERROR", 
    "CURRENT_REALM", 
    "CriticalError", 
    "GCDUMP_CROWBAR_SWITCH", 
    "HandledError", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LEAKS_DETECTOR_MAX_EXECUTION_TIME", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_DEBUG_DEV_NICE", 
    "LOG_ERROR", 
    "LOG_ERROR_DEV", 
    "LOG_EXPECTED_EXCEPTION", 
    "LOG_LEVEL", 
    "LOG_NOTE", 
    "LOG_OBSOLETE", 
    "LOG_SENTRY", 
    "LOG_UNEXPECTED", 
    "LOG_WARNING", 
    "LOG_WRAPPED_CURRENT_EXCEPTION", 
    "LOG_WRONG_CLIENT", 
    "RLock", 
    "SentryError", 
    "_LogWrapper", 
    "_PLAIN_LEVEL_CATEGORIES", 
    "_addTagsToMsg", 
    "_doLog", 
    "_doLogFmt", 
    "_g_logLock", 
    "_g_logMapping", 
    "_logLevel", 
    "_makeMsgHeader", 
    "_src_file_trim_to", 
    "absolute_import", 
    "contextmanager", 
    "defaultdict", 
    "deprecated", 
    "disabled", 
    "disabled_if", 
    "dump_garbage", 
    "dump_garbage_2", 
    "excepthook", 
    "gcDump", 
    "init", 
    "initMemoryLeaksLogging", 
    "inspect", 
    "listitems", 
    "lzip", 
    "makeFuncLocationString", 
    "makeVehicleLogTag", 
    "memoryLeaksSafeDump", 
    "printConnections", 
    "printProcesses", 
    "print_function", 
    "re", 
    "subprocess", 
    "suppress", 
    "sys", 
    "time", 
    "trace", 
    "traceCalls", 
    "traceMethodCalls", 
    "traceback", 
    "unicode", 
    "verify", 
    "viewitems", 
    "warn_explicit", 
    "wg_extract_stack", 
    "wraps", 
    "xrange"
  ]
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.CRITICAL_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### debug_utils.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.CriticalError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### debug_utils.GCDUMP_CROWBAR_SWITCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.HandledError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Logging and Diagnostics

### debug_utils.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Logging and Diagnostics

### debug_utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### debug_utils.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LEAKS_DETECTOR_MAX_EXECUTION_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Detection and Visibility, Logging and Diagnostics

### debug_utils.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_DEBUG_DEV_NICE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_ERROR_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_EXPECTED_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CT", 
    "DEV", 
    "RELEASE", 
    "ST", 
    "SVR_RELEASE"
  ], 
  "bases": []
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_OBSOLETE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_SENTRY

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_UNEXPECTED

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_WRAPPED_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wrapperName, orgName, orgSource, orgLineno)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.LOG_WRONG_CLIENT

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### debug_utils.RLock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.SentryError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._LogWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._addTagsToMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._doLog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._doLogFmt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefix, fmt, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._g_logLock

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._logLevel

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils._makeMsgHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (frame)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.defaultdict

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

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### debug_utils.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.defaultdict"
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.deprecated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.disabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.disabled_if

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.dump_garbage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (source=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.dump_garbage_2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (verbose=True, generation=2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.gcDump

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.initMemoryLeaksLogging

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (repeatOffset=300)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.makeFuncLocationString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.makeVehicleLogTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### debug_utils.memoryLeaksSafeDump

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.printConnections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ports)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Networking and Protocols

### debug_utils.printProcesses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### debug_utils.suppress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.trace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.traceCalls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### debug_utils.traceMethodCalls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, *names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### debug_utils.unicode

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

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.decode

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.encode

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.endswith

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.find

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.istitle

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rfind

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rsplit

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.split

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.startswith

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.strip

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.translate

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
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "debug_utils.unicode"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### debug_utils.verify

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (expression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### debug_utils.warn_explicit

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Low-level inferface to warnings functionality.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.wg_extract_stack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f=, limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### debug_utils.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- debug_utils.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- debug_utils.CriticalError - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- debug_utils - **IMPORTS** -> subprocess (Runtime module namespace reference)
- debug_utils.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.upper (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isnumeric (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.startswith (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.lstrip (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rpartition (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.replace (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isdigit (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.endswith (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.splitlines (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.expandtabs (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.strip (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.ljust (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isdecimal (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rjust (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isalnum (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rindex (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.capitalize (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.format (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.find (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.decode (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isalpha (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.split (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rstrip (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode._formatter_parser (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.translate (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.istitle (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.index (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.swapcase (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.islower (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.zfill (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rsplit (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.encode (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.count (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.lower (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.join (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.center (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.partition (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.rfind (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isspace (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode._formatter_field_name_split (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.title (Runtime class dictionary)
- debug_utils.unicode - **DECLARES_METHOD** -> debug_utils.unicode.isupper (Runtime class dictionary)
- debug_utils - **IMPORTS** -> excepthook (Runtime module namespace reference)
- debug_utils - **IMPORTS** -> re (Runtime module namespace reference)
- debug_utils._LogWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- debug_utils - **EXPOSES_RUNTIME_INSTANCE** -> threading._RLock (Instance found in module global namespace)
- debug_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- debug_utils.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- debug_utils.defaultdict - **DECLARES_METHOD** -> debug_utils.defaultdict.copy (Runtime class dictionary)
- debug_utils - **IMPORTS** -> inspect (Runtime module namespace reference)
- debug_utils.HandledError - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- debug_utils - **IMPORTS** -> sys (Runtime module namespace reference)
- debug_utils - **IMPORTS** -> traceback (Runtime module namespace reference)
- debug_utils.SentryError - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- debug_utils - **IMPORTS** -> time (Runtime module namespace reference)