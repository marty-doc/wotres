# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters
- **Objects:** 16
- **Updated:** 2026-12-02 10:59:01

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel_filters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FLRentedCriteriaGroup", 
    "FL_RENT", 
    "PredicateCondition", 
    "RequestCriteria", 
    "RoleCriteriesGroup", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FL_RENT

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setRolesCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.BasicCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup._setRolesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.BasicCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup._setRolesCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RoleCriteriesGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition - **INHERITS** -> gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.lookInInventory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup - **INHERITS** -> gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.FLRentedCriteriaGroup.isApplicableFor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.lookInInventory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.getConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel_filters.RequestCriteria.conditions (Runtime property descriptor)