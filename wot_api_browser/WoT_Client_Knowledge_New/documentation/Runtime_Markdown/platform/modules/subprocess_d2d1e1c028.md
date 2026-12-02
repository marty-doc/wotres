# subprocess

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Platform and System Integration
- **Identifier:** REPL://module/subprocess
- **Objects:** 41
- **Updated:** 2026-12-02 11:23:05

## Objects

### subprocess

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/subprocess.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "CREATE_NEW_CONSOLE", 
    "CREATE_NEW_PROCESS_GROUP", 
    "CalledProcessError", 
    "MAXFD", 
    "PIPE", 
    "Popen", 
    "STARTF_USESHOWWINDOW", 
    "STARTF_USESTDHANDLES", 
    "STARTUPINFO", 
    "STDOUT", 
    "STD_ERROR_HANDLE", 
    "STD_INPUT_HANDLE", 
    "STD_OUTPUT_HANDLE", 
    "SW_HIDE", 
    "_active", 
    "_args_from_interpreter_flags", 
    "_cleanup", 
    "_demo_posix", 
    "_demo_windows", 
    "_eintr_retry_call", 
    "_subprocess", 
    "call", 
    "check_call", 
    "check_output", 
    "errno", 
    "gc", 
    "list2cmdline", 
    "msvcrt", 
    "mswindows", 
    "os", 
    "pywintypes", 
    "signal", 
    "sys", 
    "threading", 
    "traceback", 
    "types"
  ]
}

**Additional Topics:** Equipment and Consumables

### subprocess.CREATE_NEW_CONSOLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.CREATE_NEW_PROCESS_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

512

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.CalledProcessError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### subprocess.MAXFD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

256

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.PIPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_child_created", 
    "_communicate", 
    "_execute_child", 
    "_find_w9xpopen", 
    "_get_handles", 
    "_internal_poll", 
    "_make_inheritable", 
    "_readerthread", 
    "_translate_newlines", 
    "communicate", 
    "kill", 
    "poll", 
    "send_signal", 
    "terminate", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._communicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, input)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._execute_child

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args, executable, preexec_fn, close_fds, cwd, env, universal_newlines, startupinfo, creationflags, shell, to_close, p2cread, p2cwrite, c2pread, c2pwrite, errread, errwrite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._find_w9xpopen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._get_handles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stdin, stdout, stderr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._internal_poll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._make_inheritable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._readerthread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fh, buffer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen._translate_newlines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.communicate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.kill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.poll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.send_signal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.terminate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.Popen.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.Popen"
}

**Additional Topics:** Equipment and Consumables

### subprocess.STARTF_USESHOWWINDOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### subprocess.STARTF_USESTDHANDLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

256

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.STARTUPINFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "dwFlags", 
    "hStdError", 
    "hStdInput", 
    "hStdOutput", 
    "wShowWindow"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### subprocess.STDOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.STD_ERROR_HANDLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.STD_INPUT_HANDLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### subprocess.STD_OUTPUT_HANDLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess.SW_HIDE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### subprocess._args_from_interpreter_flags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### subprocess._cleanup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### subprocess._demo_posix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### subprocess._demo_windows

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### subprocess._eintr_retry_call

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### subprocess.call

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*popenargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### subprocess.check_call

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*popenargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### subprocess.check_output

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*popenargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### subprocess.list2cmdline

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### subprocess.mswindows

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### subprocess.pywintypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "error"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### subprocess.pywintypes.error

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

I/O operation failed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "subprocess.pywintypes"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- subprocess.Popen - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._make_inheritable (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.communicate (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.terminate (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._readerthread (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.kill (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._internal_poll (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._execute_child (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._get_handles (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.poll (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.wait (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._find_w9xpopen (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._translate_newlines (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen._communicate (Runtime class dictionary)
- subprocess.Popen - **DECLARES_METHOD** -> subprocess.Popen.send_signal (Runtime class dictionary)
- subprocess - **IMPORTS** -> sys (Runtime module namespace reference)
- subprocess - **IMPORTS** -> gc (Runtime module namespace reference)
- subprocess.pywintypes - **DECLARES_METHOD** -> subprocess.pywintypes.error (Runtime class dictionary)
- subprocess - **IMPORTS** -> msvcrt (Runtime module namespace reference)
- subprocess - **IMPORTS** -> types (Runtime module namespace reference)
- subprocess - **IMPORTS** -> threading (Runtime module namespace reference)
- subprocess - **IMPORTS** -> errno (Runtime module namespace reference)
- subprocess - **IMPORTS** -> signal (Runtime module namespace reference)
- subprocess - **IMPORTS** -> traceback (Runtime module namespace reference)
- subprocess - **IMPORTS** -> _subprocess (Runtime module namespace reference)
- subprocess.CalledProcessError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- subprocess - **IMPORTS** -> os (Runtime module namespace reference)