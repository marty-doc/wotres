# helpers.threads

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.threads
- **Objects:** 26
- **Updated:** 2026-12-02 11:18:20

## Objects

### helpers.threads

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/threads.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "INFINITE_QUEUE_SIZE", 
    "Job", 
    "PriorityQueue", 
    "QueueEmptyError", 
    "TerminateJob", 
    "ThreadPool", 
    "Worker", 
    "_DEFAULT_PRIORITY", 
    "_LOW_PRIORITY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "threading", 
    "time", 
    "weakref", 
    "xrange"
  ]
}

### helpers.threads.INFINITE_QUEUE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.Job

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.threads.Job.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.Job"
}

### helpers.threads.PriorityQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize"
  ], 
  "bases": [
    "Queue.Queue"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.PriorityQueue._get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.PriorityQueue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.PriorityQueue._put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.PriorityQueue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.PriorityQueue"
}

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.QueueEmptyError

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

**Additional Topics:** Matchmaker and Matchmaking

### helpers.threads.TerminateJob

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "helpers.threads.Job"
  ]
}

### helpers.threads.TerminateJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.TerminateJob"
}

### helpers.threads.ThreadPool

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createNewWorker", 
    "isRunning", 
    "putJob", 
    "putLowPriorityJob", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.threads.ThreadPool._createNewWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.putJob

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, job)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.putLowPriorityJob

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, job)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.ThreadPool.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.ThreadPool"
}

### helpers.threads.Worker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "run", 
    "terminate"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### helpers.threads.Worker.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.Worker"
}

### helpers.threads.Worker.terminate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.threads.Worker"
}

### helpers.threads._DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.threads._LOW_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.threads._logger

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

**Additional Topics:** Logging and Diagnostics

### helpers.threads.xrange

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

## Relationships

- helpers.threads.QueueEmptyError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.threads - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.threads.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.threads.ThreadPool - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.threads.ThreadPool - **DECLARES_PROPERTY** -> helpers.threads.ThreadPool.isRunning (Runtime property descriptor)
- helpers.threads.ThreadPool - **DECLARES_METHOD** -> helpers.threads.ThreadPool._createNewWorker (Runtime class dictionary)
- helpers.threads.ThreadPool - **DECLARES_METHOD** -> helpers.threads.ThreadPool.stop (Runtime class dictionary)
- helpers.threads.ThreadPool - **DECLARES_METHOD** -> helpers.threads.ThreadPool.start (Runtime class dictionary)
- helpers.threads.ThreadPool - **DECLARES_METHOD** -> helpers.threads.ThreadPool.putLowPriorityJob (Runtime class dictionary)
- helpers.threads.ThreadPool - **DECLARES_METHOD** -> helpers.threads.ThreadPool.putJob (Runtime class dictionary)
- helpers.threads.Worker - **INHERITS** -> threading.Thread (Runtime class __bases__)
- helpers.threads.Worker - **DECLARES_METHOD** -> helpers.threads.Worker.run (Runtime class dictionary)
- helpers.threads.Worker - **DECLARES_METHOD** -> helpers.threads.Worker.terminate (Runtime class dictionary)
- helpers.threads - **IMPORTS** -> weakref (Runtime module namespace reference)
- helpers.threads - **IMPORTS** -> threading (Runtime module namespace reference)
- helpers.threads.Job - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.threads.Job - **DECLARES_METHOD** -> helpers.threads.Job.doWork (Runtime class dictionary)
- helpers.threads - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.threads.TerminateJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- helpers.threads.TerminateJob - **DECLARES_METHOD** -> helpers.threads.TerminateJob.doWork (Runtime class dictionary)
- helpers.threads - **IMPORTS** -> time (Runtime module namespace reference)
- helpers.threads.PriorityQueue - **INHERITS** -> Queue.Queue (Runtime class __bases__)
- helpers.threads.PriorityQueue - **DECLARES_METHOD** -> helpers.threads.PriorityQueue._qsize (Runtime class dictionary)
- helpers.threads.PriorityQueue - **DECLARES_METHOD** -> helpers.threads.PriorityQueue._init (Runtime class dictionary)
- helpers.threads.PriorityQueue - **DECLARES_METHOD** -> helpers.threads.PriorityQueue._put (Runtime class dictionary)
- helpers.threads.PriorityQueue - **DECLARES_METHOD** -> helpers.threads.PriorityQueue._get (Runtime class dictionary)