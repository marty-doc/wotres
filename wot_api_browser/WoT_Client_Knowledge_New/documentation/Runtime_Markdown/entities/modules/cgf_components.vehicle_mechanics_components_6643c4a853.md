# cgf_components.vehicle_mechanics_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.vehicle_mechanics_components
- **Objects:** 31
- **Updated:** 2026-12-02 10:57:56

## Objects

### cgf_components.vehicle_mechanics_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/vehicle_mechanics_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AccuracyStacksEffects", 
    "AccuracyStacksRTPCComponent", 
    "AutoreloaderSurgeEffects", 
    "BattleFuryModeEffects", 
    "BustleFeedEffects", 
    "CGF", 
    "ChargeShotEffects", 
    "CombatThrottleEffects", 
    "ComponentProperty", 
    "ConcentrationModeEffects", 
    "HeatingZonesGunEffects", 
    "OverheatGunEffects", 
    "OverheatStacksEffects", 
    "PowerModeEffects", 
    "PropellantGunEffects", 
    "RechargeableNitroEffects", 
    "ShellCalibrationEffects", 
    "ShellParamsSwitcherGunEffects", 
    "SightPointerEffects", 
    "StanceDanceEffects", 
    "StationaryReloadEffects", 
    "SupportWeaponEffects", 
    "TargetDesignatorEffects", 
    "VehicleMechanicSimpleActivationSounds", 
    "_VEHICLE_MECHANICS_CATEGORY", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.AccuracyStacksEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundGainStack", 
    "soundGainStacksPause", 
    "soundGainStacksResume", 
    "soundGainStacksStart", 
    "soundGainStacksStop", 
    "soundStacksLimitReached", 
    "soundWarningNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.AccuracyStacksRTPCComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "RTPCName", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.AutoreloaderSurgeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationStart", 
    "soundChargeAlmostReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.BattleFuryModeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundDropStack", 
    "soundGainStack", 
    "soundRefreshStack", 
    "soundStacksLimitReached"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Equipment and Consumables

### cgf_components.vehicle_mechanics_components.BustleFeedEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActive", 
    "soundDeactivation", 
    "soundInactive", 
    "soundNotReady", 
    "soundStopUtility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ChargeShotEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundChargeLevel1", 
    "soundChargeLevel2", 
    "soundChargeLevelMax", 
    "soundChargeStart", 
    "soundMechanicStop", 
    "soundOverheat", 
    "soundShootLevel0", 
    "soundShootLevel1", 
    "soundShootLevel2", 
    "soundShootLevelMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.CombatThrottleEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundActivationNPC", 
    "soundActivationPC", 
    "soundDeactivationNPC", 
    "soundDeactivationPC", 
    "soundTransitionBlocked", 
    "soundTransitionReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.vehicle_mechanics_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ConcentrationModeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundObservationActiveStart", 
    "soundObservationActiveStop", 
    "soundStateConcentration", 
    "soundStateConcentrationOff", 
    "soundStateConcentrationOn", 
    "soundTransitionBrake", 
    "soundTransitionReady", 
    "soundTransitionStart", 
    "soundTransitionStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.HeatingZonesGunEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundHeatingDropMarker", 
    "soundHeatingIdleMarker", 
    "soundHeatingOff", 
    "soundHeatingOn", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Maps and Environment

### cgf_components.vehicle_mechanics_components.OverheatGunEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundCooled", 
    "soundCooling", 
    "soundHeating", 
    "soundIdle", 
    "soundOverheatWarning", 
    "soundOverheated", 
    "soundPreCooled", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.OverheatStacksEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "RTPCChargingProcess", 
    "category", 
    "domain", 
    "editorTitle", 
    "eventChargingOff", 
    "eventChargingOn", 
    "eventChargingSilentInterrupt", 
    "soundChargeMax", 
    "soundDelayTimerDown", 
    "soundDelayTimerUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.PowerModeEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endNodesList", 
    "idleNodesList", 
    "soundPowerModeActivation", 
    "soundPowerModeActivationNPC", 
    "soundPowerModeDeactivation", 
    "soundPowerModeDeactivationNPC", 
    "soundPowerModeLoop", 
    "soundPowerModeLoopNPC", 
    "soundPowerModeStop", 
    "soundPowerModeStopNPC", 
    "startNodesList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.PropellantGunEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationDisabled", 
    "soundChargeMax", 
    "soundChargeMin", 
    "soundDropOvercharge", 
    "soundPreCharge", 
    "soundPreOvercharge", 
    "soundReachCharge", 
    "soundReachOvercharge", 
    "soundShotExitOvercharge", 
    "soundShotFromMinCharge", 
    "soundShotNocharge", 
    "soundStartOvercharge", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.RechargeableNitroEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "end", 
    "endSwitch", 
    "eventRTPCStart", 
    "eventRTPCStop", 
    "idle", 
    "nearEnd", 
    "rtpcHolder", 
    "soundActiveNPC", 
    "soundActivePC", 
    "soundDelayEnded", 
    "soundDisable", 
    "soundExhausted", 
    "soundNodes", 
    "soundReady", 
    "soundStopNPC", 
    "soundStopPC", 
    "start", 
    "startFail"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.ShellCalibrationEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundShellCalibrationDamageActivation", 
    "soundShellCalibrationPenetrationActivation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.ShellParamsSwitcherGunEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivationDisabled", 
    "soundBroken", 
    "soundCharge2Noncharge", 
    "soundFinish", 
    "soundNoncharge2Charge", 
    "soundTriggered", 
    "soundUtilityStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.vehicle_mechanics_components.SightPointerEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivate", 
    "soundActivateButton", 
    "soundActivationFail", 
    "soundConeOff", 
    "soundConeOn", 
    "soundEnemyEnterSector", 
    "soundEnemyLeftSector", 
    "soundRTPCStage", 
    "soundReady", 
    "soundStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.StanceDanceEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sound3DTurboActivatedNPC", 
    "sound3DTurboActivatedPC", 
    "sound3DTurboDeactivatedNPC", 
    "sound3DTurboDeactivatedPC", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundFightActivated", 
    "soundFightDeactivated", 
    "soundFightFullEnergy", 
    "soundFightModeOn", 
    "soundMechanicStopNPC", 
    "soundMechanicStopPC", 
    "soundSwitch", 
    "soundTurboFullEnergy", 
    "soundTurboModeOn"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.StationaryReloadEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundDelayStart", 
    "soundDelayStop", 
    "soundTurretBrake", 
    "soundTurretLoadStop", 
    "soundTurretMoveEnd", 
    "soundTurretMoveStart", 
    "soundTurretStopUtility"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.SupportWeaponEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "category", 
    "delayedReloadMaxTime", 
    "delayedReloadMinTime", 
    "domain", 
    "editorTitle", 
    "soundDelayedReload", 
    "soundDelayedReloadCancel", 
    "soundGeneralUtilityStop", 
    "soundTransitionBreak", 
    "soundTransitionReady", 
    "soundTransitionStart", 
    "soundTransitionStop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.TargetDesignatorEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundActivation", 
    "soundActivationDisabled", 
    "soundActiveState", 
    "soundCooldownState", 
    "soundMechanicStop", 
    "soundReadyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.VehicleMechanicSimpleActivationSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "soundNotReady", 
    "soundTrigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components._VEHICLE_MECHANICS_CATEGORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Vehicle Mechanics

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.vehicle_mechanics_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.vehicle_mechanics_components.AutoreloaderSurgeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.SightPointerEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.CombatThrottleEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.HeatingZonesGunEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.PowerModeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.VehicleMechanicSimpleActivationSounds - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.OverheatGunEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.AccuracyStacksRTPCComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ChargeShotEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.TargetDesignatorEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.vehicle_mechanics_components.BattleFuryModeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.PropellantGunEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ConcentrationModeEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.SupportWeaponEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ShellCalibrationEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.OverheatStacksEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_mechanics_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_mechanics_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.vehicle_mechanics_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_mechanics_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.vehicle_mechanics_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.vehicle_mechanics_components.ShellParamsSwitcherGunEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.BustleFeedEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.StanceDanceEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.StationaryReloadEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.RechargeableNitroEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.vehicle_mechanics_components.AccuracyStacksEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)