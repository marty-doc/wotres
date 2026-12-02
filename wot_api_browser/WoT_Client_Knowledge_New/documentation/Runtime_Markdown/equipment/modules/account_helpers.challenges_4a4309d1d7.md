# account_helpers.challenges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.challenges
- **Objects:** 21
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.challenges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/challenges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "CHALLENGES_PDATA_KEY", 
    "Challenges", 
    "_getProxy", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts", 
    "typing"
  ]
}

### account_helpers.challenges.CHALLENGES_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

challenges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.challenges.Challenges

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_Challenges__onGetCacheResponse", 
    "activateChallenge", 
    "completeActiveChallenge", 
    "completeActiveQuest", 
    "failActiveQuest", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetChallengeProgress", 
    "restartChallenge", 
    "setActiveChallengeAttempts", 
    "setChallengeCompletions", 
    "setChallengeRestartsUsed", 
    "surrenderChallenge", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.challenges.Challenges._Challenges__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

**Additional Topics:** Client-Server Communication

### account_helpers.challenges.Challenges.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.completeActiveChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.completeActiveQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

**Additional Topics:** Missions and Objectives

### account_helpers.challenges.Challenges.failActiveQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

**Additional Topics:** Missions and Objectives

### account_helpers.challenges.Challenges.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.resetChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setActiveChallengeAttempts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setChallengeCompletions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.setChallengeRestartsUsed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

### account_helpers.challenges.Challenges.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

**Additional Topics:** Graphics and Rendering

### account_helpers.challenges.Challenges.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.challenges.Challenges"
}

**Additional Topics:** Client-Server Communication

### account_helpers.challenges._getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.challenges.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.challenges.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.challenges.Challenges - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges._Challenges__onGetCacheResponse (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.resetChallengeProgress (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.completeActiveQuest (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.surrenderChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.completeActiveChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.getCache (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.restartChallenge (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.failActiveQuest (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.setActiveChallengeAttempts (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.setChallengeCompletions (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.setChallengeRestartsUsed (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.synchronize (Runtime class dictionary)
- account_helpers.challenges.Challenges - **DECLARES_METHOD** -> account_helpers.challenges.Challenges.activateChallenge (Runtime class dictionary)
- account_helpers.challenges.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.challenges - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.challenges - **IMPORTS** -> typing (Runtime module namespace reference)