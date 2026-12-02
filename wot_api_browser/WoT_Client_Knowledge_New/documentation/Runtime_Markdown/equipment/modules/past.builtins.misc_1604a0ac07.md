# past.builtins.misc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/past.builtins.misc
- **Objects:** 65
- **Updated:** 2026-12-02 11:22:25

## Objects

### past.builtins.misc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/past/builtins/misc.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "Mapping", 
    "PY2", 
    "PY3", 
    "apply", 
    "chr", 
    "cmp", 
    "exec_", 
    "execfile", 
    "inspect", 
    "intern", 
    "math", 
    "numbers", 
    "oct", 
    "raw_input", 
    "reload", 
    "sys", 
    "unichr", 
    "unicode", 
    "unicode_literals", 
    "xrange"
  ]
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.Mapping.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.Mapping"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.apply

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

apply(object[, args[, kwargs]]) -> value

Call a callable object with positional arguments taken from the tuple args,
and keyword arguments taken from the optional dictionary kwargs.
Note that classes are callable, as are instances with a __call__() method.

Deprecated since release 2.3. Instead, use the extended call syntax:
    function(*args, **keywords).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Client-Server Communication

### past.builtins.misc.chr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

chr(i) -> character

Return a string of one character with ordinal i; 0 <= i < 256.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.exec_

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.execfile

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

execfile(filename[, globals[, locals]])

Read and execute a Python script from a file.
The globals and locals are dictionaries, defaulting to the current
globals and locals.  If only globals is given, locals defaults to it.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Vehicle Physics and Movement

### past.builtins.misc.oct

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

oct(number) -> string

Return the octal representation of an integer or long integer.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.raw_input

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input, Platform and System Integration, Python API and Object Model

### past.builtins.misc.reload

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reload(module) -> module

Reload the module.  The module must have been successfully imported before.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### past.builtins.misc.unichr

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode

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

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.decode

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.encode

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.endswith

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.find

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.istitle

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rfind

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rsplit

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.split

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.startswith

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.strip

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.translate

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
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "past.builtins.misc.unicode"
}

**Additional Topics:** Localization and Text, Python API and Object Model

### past.builtins.misc.xrange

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

**Additional Topics:** Python API and Object Model

## Relationships

- past.builtins.misc.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- past.builtins.misc - **IMPORTS** -> inspect (Runtime module namespace reference)
- past.builtins.misc.Mapping - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- past.builtins.misc.Mapping - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- past.builtins.misc.Mapping - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.get (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.keys (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.items (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.values (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.itervalues (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.iteritems (Runtime class dictionary)
- past.builtins.misc.Mapping - **DECLARES_METHOD** -> past.builtins.misc.Mapping.iterkeys (Runtime class dictionary)
- past.builtins.misc - **IMPORTS** -> sys (Runtime module namespace reference)
- past.builtins.misc - **IMPORTS** -> numbers (Runtime module namespace reference)
- past.builtins.misc.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.upper (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isnumeric (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.startswith (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.lstrip (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rpartition (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.replace (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isdigit (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.endswith (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.splitlines (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.expandtabs (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.strip (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.ljust (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isdecimal (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rjust (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isalnum (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rindex (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.capitalize (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.format (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.find (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.decode (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isalpha (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.split (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rstrip (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode._formatter_parser (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.translate (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.istitle (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.index (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.swapcase (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.islower (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.zfill (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rsplit (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.encode (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.count (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.lower (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.join (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.center (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.partition (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.rfind (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isspace (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode._formatter_field_name_split (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.title (Runtime class dictionary)
- past.builtins.misc.unicode - **DECLARES_METHOD** -> past.builtins.misc.unicode.isupper (Runtime class dictionary)
- past.builtins.misc - **IMPORTS** -> math (Runtime module namespace reference)