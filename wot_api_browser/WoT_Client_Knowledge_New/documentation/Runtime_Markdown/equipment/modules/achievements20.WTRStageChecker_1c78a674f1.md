# achievements20.WTRStageChecker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/achievements20.WTRStageChecker
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:17

## Objects

### achievements20.WTRStageChecker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/achievements20/WTRStageChecker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "WTRStageChecker", 
    "absolute_import", 
    "bisect_right"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.WTRStageChecker.WTRStageChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### achievements20.WTRStageChecker.WTRStageChecker.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wtr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "achievements20.WTRStageChecker.WTRStageChecker"
}

**Additional Topics:** Progression and Economy

### achievements20.WTRStageChecker.bisect_right

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- achievements20.WTRStageChecker.WTRStageChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- achievements20.WTRStageChecker.WTRStageChecker - **DECLARES_METHOD** -> achievements20.WTRStageChecker.WTRStageChecker.getStage (Runtime class dictionary)