# tempfile

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tempfile
- **Objects:** 70
- **Updated:** 2026-12-02 11:23:05

## Objects

### tempfile

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/tempfile.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "NamedTemporaryFile", 
    "SpooledTemporaryFile", 
    "TMP_MAX", 
    "TemporaryFile", 
    "_Random", 
    "_RandomNameSequence", 
    "_StringIO", 
    "_TemporaryFileWrapper", 
    "_allocate_lock", 
    "_bin_openflags", 
    "_candidate_tempdir_list", 
    "_errno", 
    "_exists", 
    "_get_candidate_names", 
    "_get_default_tempdir", 
    "_io", 
    "_mkstemp_inner", 
    "_name_sequence", 
    "_once_lock", 
    "_os", 
    "_set_cloexec", 
    "_stat", 
    "_text_openflags", 
    "_thread", 
    "gettempdir", 
    "gettempprefix", 
    "mkdtemp", 
    "mkstemp", 
    "mktemp", 
    "tempdir", 
    "template"
  ]
}

### tempfile.NamedTemporaryFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mode=w+b, bufsize=-1, suffix=, prefix=tmp, dir=, delete=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.SpooledTemporaryFile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_check", 
    "_rolled", 
    "close", 
    "closed", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "rollover", 
    "seek", 
    "softspace", 
    "tell", 
    "truncate", 
    "write", 
    "writelines", 
    "xreadlines"
  ], 
  "bases": []
}

### tempfile.SpooledTemporaryFile._check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, file)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.closed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.fileno

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.isatty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.mode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

**Additional Topics:** Battle Modes and Scenarios

### tempfile.SpooledTemporaryFile.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.readline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.readlines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.rollover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.seek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.softspace

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.tell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.truncate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, s)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.SpooledTemporaryFile.xreadlines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile.SpooledTemporaryFile"
}

### tempfile.TMP_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2147483647

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tempfile.TemporaryFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mode=w+b, bufsize=-1, suffix=, prefix=tmp, dir=, delete=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._Random

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "VERSION", 
    "_randbelow", 
    "betavariate", 
    "choice", 
    "expovariate", 
    "gammavariate", 
    "gauss", 
    "getstate", 
    "jumpahead", 
    "lognormvariate", 
    "normalvariate", 
    "paretovariate", 
    "randint", 
    "randrange", 
    "sample", 
    "seed", 
    "setstate", 
    "shuffle", 
    "triangular", 
    "uniform", 
    "vonmisesvariate", 
    "weibullvariate"
  ], 
  "bases": [
    "_random.Random"
  ]
}

### tempfile._Random._randbelow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.betavariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha, beta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.choice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.expovariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lambd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.gammavariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha, beta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.gauss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mu, sigma)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.getstate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.jumpahead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, n)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.lognormvariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mu, sigma)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.normalvariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mu, sigma)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.paretovariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.randint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.randrange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.sample

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, population, k)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.seed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.setstate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.shuffle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.triangular

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.uniform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.vonmisesvariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mu, kappa)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._Random.weibullvariate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha, beta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._Random"
}

### tempfile._RandomNameSequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "characters", 
    "next", 
    "rng"
  ], 
  "bases": []
}

### tempfile._RandomNameSequence.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "tempfile._RandomNameSequence"
}

### tempfile._RandomNameSequence.rng

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tempfile._RandomNameSequence"
}

### tempfile._StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._TemporaryFileWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": []
}

### tempfile._allocate_lock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._bin_openflags

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

34178

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### tempfile._candidate_tempdir_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._exists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._get_candidate_names

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._get_default_tempdir

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._mkstemp_inner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dir, pre, suf, flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._name_sequence

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### tempfile._set_cloexec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fd)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile._stat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

lstat(path) -> stat result

Like stat(path), but do not follow symbolic links.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### tempfile._text_openflags

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1410

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Localization and Text

### tempfile.gettempdir

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.gettempprefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.mkdtemp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (suffix=, prefix=tmp, dir=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.mkstemp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (suffix=, prefix=tmp, dir=, text=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.mktemp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (suffix=, prefix=tmp, dir=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### tempfile.tempdir

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### tempfile.template

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tmp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- tempfile.SpooledTemporaryFile - **DECLARES_PROPERTY** -> tempfile.SpooledTemporaryFile.softspace (Runtime property descriptor)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.truncate (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.read (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.flush (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.readlines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.xreadlines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.close (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.isatty (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.readline (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.rollover (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.seek (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.fileno (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile._check (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.writelines (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_PROPERTY** -> tempfile.SpooledTemporaryFile.name (Runtime property descriptor)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.next (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.write (Runtime class dictionary)
- tempfile.SpooledTemporaryFile - **DECLARES_PROPERTY** -> tempfile.SpooledTemporaryFile.mode (Runtime property descriptor)
- tempfile.SpooledTemporaryFile - **DECLARES_PROPERTY** -> tempfile.SpooledTemporaryFile.closed (Runtime property descriptor)
- tempfile.SpooledTemporaryFile - **DECLARES_METHOD** -> tempfile.SpooledTemporaryFile.tell (Runtime class dictionary)
- tempfile - **IMPORTS** -> thread (Runtime module namespace reference)
- tempfile - **IMPORTS** -> os (Runtime module namespace reference)
- tempfile - **IMPORTS** -> errno (Runtime module namespace reference)
- tempfile._Random - **INHERITS** -> _random.Random (Runtime class __bases__)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.shuffle (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.randrange (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.betavariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.triangular (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.gauss (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.choice (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.sample (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.weibullvariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.normalvariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.jumpahead (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.paretovariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.seed (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.getstate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.randint (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.vonmisesvariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.gammavariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.uniform (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.expovariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.lognormvariate (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random._randbelow (Runtime class dictionary)
- tempfile._Random - **DECLARES_METHOD** -> tempfile._Random.setstate (Runtime class dictionary)
- tempfile - **IMPORTS** -> io (Runtime module namespace reference)
- tempfile._RandomNameSequence - **DECLARES_METHOD** -> tempfile._RandomNameSequence.next (Runtime class dictionary)
- tempfile._RandomNameSequence - **DECLARES_PROPERTY** -> tempfile._RandomNameSequence.rng (Runtime property descriptor)