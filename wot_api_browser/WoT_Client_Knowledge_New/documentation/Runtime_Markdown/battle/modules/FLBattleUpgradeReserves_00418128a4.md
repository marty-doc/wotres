# FLBattleUpgradeReserves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/FLBattleUpgradeReserves
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:50

## Objects

### FLBattleUpgradeReserves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/FLBattleUpgradeReserves.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "FLBattleUpgradeReserves", 
    "absolute_import", 
    "randomReservesEvents"
  ]
}

**Additional Topics:** Equipment and Consumables

### FLBattleUpgradeReserves.FLBattleUpgradeReserves

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_upgradeReadinessTime"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
}

**Additional Topics:** Equipment and Consumables

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
}

**Additional Topics:** Equipment and Consumables

### FLBattleUpgradeReserves.FLBattleUpgradeReserves.set_upgradeReadinessTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLBattleUpgradeReserves.FLBattleUpgradeReserves"
}

**Additional Topics:** Equipment and Consumables

### FLBattleUpgradeReserves.randomReservesEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- FLBattleUpgradeReserves - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves - **DECLARES_METHOD** -> FLBattleUpgradeReserves.FLBattleUpgradeReserves.set_upgradeReadinessTime (Runtime class dictionary)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves - **DECLARES_METHOD** -> FLBattleUpgradeReserves.FLBattleUpgradeReserves.onEnterWorld (Runtime class dictionary)
- FLBattleUpgradeReserves.FLBattleUpgradeReserves - **DECLARES_METHOD** -> FLBattleUpgradeReserves.FLBattleUpgradeReserves.onLeaveWorld (Runtime class dictionary)
- FLBattleUpgradeReserves - **IMPORTS** -> BigWorld (Runtime module namespace reference)