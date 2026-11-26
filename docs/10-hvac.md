---
title: HVAC
summary: A study map for HVAC licensing exams, covering heat, airflow, the refrigerant cycle, controls, combustion, and the formulas you will use.
---

# HVAC

HVAC exams ask you to connect physics, equipment, code, and safety. You need to understand how heat moves, how air moves, how refrigerant changes state, and how the controls keep the system safe. You also need to find the rule in your adopted mechanical code.

This chapter is a study map. Your adopted code, local amendments, manufacturer instructions, and exam bulletin are the authority.

## Know your source stack

- **The adopted mechanical code.** Common codes include the International Mechanical Code (IMC) and the mechanical provisions of the International Residential Code (IRC). Some jurisdictions use a state-specific code.
- **Local amendments.** These can change ventilation, clearances, and appliance requirements.
- **The exam candidate bulletin.** Confirm the edition, references, and test rules.
- **Design references.** ACCA Manual J (load calculation), Manual S (equipment selection), and Manual D (duct design) are common design references. They are not the same as the adopted code.
- **Manufacturer instructions.** Equipment-specific clearances, charging procedures, and venting requirements matter.
- **EPA Section 608 certification materials** if you handle refrigerants. This is a separate credential from a state HVAC license, and the rules matter.
- **Your employer's safety procedures.** HVAC work involves electricity, gas, refrigerant, and rotating equipment.

## The core knowledge map

| Domain | What to study |
| --- | --- |
| Heat transfer | Conduction, convection, radiation, sensible and latent heat |
| Load basics | Manual J concepts, heating and cooling load, infiltration, internal gains |
| Airflow | CFM, static pressure, duct sizing, return air, filters |
| Refrigerant cycle | Compressor, condenser, metering device, evaporator, superheat, subcooling |
| Electrical controls | Thermostats, contactors, relays, capacitors, motors, safety switches |
| Combustion | Fuel gas, burners, combustion air, venting, carbon monoxide |
| Indoor air quality | Ventilation, filtration, humidity, exhaust |
| Heat pumps | Reversing valve, defrost, auxiliary heat, balance point |
| Codes and standards | IMC or IRC, ASHRAE references, local amendments |
| Safety | Lockout, PPE, refrigerant handling, combustion safety |

The weights vary by exam. Use your outline and practice tests.

## The math toolkit

### Sensible heat and airflow

A common approximation for standard air at sea level is:

```text
BTU/h (sensible) = 1.08 × CFM × ΔT
```

Where ΔT is the temperature difference between the return air and the supply air.

Example: 400 CFM with a 20°F temperature difference:

```text
BTU/h = 1.08 × 400 × 20 = 8,640 BTU/h
```

To find airflow when you know the sensible heat and ΔT:

```text
CFM = BTU/h / (1.08 × ΔT)
```

Example: 10,000 BTU/h with a 20°F difference:

```text
CFM = 10,000 / (1.08 × 20) ≈ 463 CFM
```

The 1.08 factor assumes standard air. Altitude, temperature, and moisture change the exact value. Use the method your textbook and exam expect.

### Total heat and enthalpy

For total heat, a common approximation is:

```text
BTU/h (total) = 4.5 × CFM × Δh
```

Where Δh is the change in enthalpy between the return and supply air. Enthalpy accounts for both sensible and latent heat. You will need a psychrometric chart or table for real values.

### Superheat

```text
Superheat = actual suction line temperature − saturation temperature at suction pressure
```

Superheat tells you how far the vapor is above its saturation point. It is used with the manufacturer's charging procedure.

### Subcooling

```text
Subcooling = saturation temperature at liquid pressure − actual liquid line temperature
```

Subcooling tells you how far the liquid is below its saturation point. It is also used with the manufacturer's charging procedure.

### Temperature difference

```text
ΔT = return air temperature − supply air temperature
```

A very high or very low ΔT can indicate an airflow or charge problem. Always compare to the equipment's design and the manufacturer's guidance.

### Unit conversions

Learn the common ones:

```text
1 ton of cooling = 12,000 BTU/h
1 kW = 3,412 BTU/h
1 CFM = about 0.0004719 cubic meters per second
1 inch of water column = about 249 pascals
```

Check the units your exam uses. Do not mix them.

## How to study each domain

### Heat transfer

Learn the three modes of heat transfer and the difference between sensible and latent heat. Practice explaining why a coil removes both heat and moisture.

### Load basics

Learn what goes into a load calculation: windows, walls, roof, infiltration, occupants, appliances, and duct gains. You do not need to be a software expert. You do need to understand why a load calculation comes before equipment selection.

### Airflow and ducts

Learn the relationship between CFM, static pressure, and duct size. Study return air, filter pressure drop, and the difference between design airflow and actual airflow. Practice reading a duct layout.

### Refrigerant cycle

Learn the four main components and what happens to pressure and temperature at each one. Study superheat and subcooling as diagnostic measurements, not as magic numbers. Learn the safety rules for handling refrigerant.

### Electrical controls

Learn the common components: thermostat, transformer, contactor, relay, capacitor, motor, pressure switch, float switch, and limit switch. Practice tracing a simple circuit from the thermostat to the equipment. Learn lockout and safe testing.

### Combustion and venting

This is a safety-critical topic. Learn the difference between complete and incomplete combustion, the signs of carbon monoxide, the role of combustion air, and the venting requirements in your code. Learn why a blocked flue or a backdrafting appliance is dangerous. Use a combustion analyzer according to your training and employer's procedures.

### Heat pumps

Learn the reversing valve, defrost cycle, auxiliary heat, and balance point. Practice explaining why a heat pump needs a defrost cycle in cold weather.

### Indoor air quality

Learn ventilation, filtration, humidity control, and exhaust. Study the code requirements for bathroom and kitchen exhaust, and the difference between local exhaust and general ventilation.

## Practice questions

Verify every answer in your adopted code and the manufacturer's instructions.

### Question 1: Sensible heat

A system moves 400 CFM with a 20°F temperature difference. What is the sensible heat in BTU/h?

**Answer:** 1.08 × 400 × 20 = 8,640 BTU/h.

**Verify:** Confirm that the question is asking for sensible heat, not total heat. The 1.08 factor assumes standard air.

### Question 2: Airflow

A system needs to move 10,000 BTU/h of sensible heat with a 20°F temperature difference. What airflow is required?

**Answer:** CFM = 10,000 / (1.08 × 20) ≈ 463 CFM.

**Verify:** Check the units and the assumptions. Round to a sensible number for the equipment.

### Question 3: Superheat

The suction line temperature is 50°F and the saturation temperature at the suction pressure is 40°F. What is the superheat?

**Answer:** 50 − 40 = 10°F.

**Verify:** Use the manufacturer's charging chart or procedure. The target superheat depends on indoor and outdoor conditions.

### Question 4: Component function

What is the function of the metering device?

**Answer:** It creates a pressure drop and controls the flow of refrigerant into the evaporator. That pressure drop lowers the refrigerant's boiling point so it can absorb heat.

**Verify:** Read the manufacturer's description for the specific device. There are several types, including thermostatic expansion valves, electronic expansion valves, and fixed orifices.

### Question 5: Combustion safety

Why is combustion air important?

**Answer:** Fuel-burning appliances need enough air for complete combustion and safe venting. Without adequate combustion air, the appliance can produce carbon monoxide and the venting system may not work correctly.

**Verify:** Read the combustion air and venting requirements in your adopted code and the appliance's installation instructions.

## An eight-week HVAC focus

| Week | Focus | Practice |
| --- | --- | --- |
| 1 | Exam format, heat transfer, units | 20 conversion problems |
| 2 | Load basics, airflow, duct design | Sketch airflow paths |
| 3 | Refrigerant cycle, superheat, subcooling | 10 gauge scenarios |
| 4 | Electrical controls and safety devices | Trace two circuits |
| 5 | Practice test one | Log every miss |
| 6 | Combustion, venting, indoor air quality | 10 code lookups |
| 7 | Practice test two, airflow and efficiency math | Timed lookup drills |
| 8 | Final review and exam logistics | Light retrieval only |

## Common HVAC study mistakes

- **Memorizing superheat and subcooling targets.** Targets depend on conditions and the manufacturer's procedure.
- **Ignoring airflow.** Many "refrigerant problems" are actually airflow problems.
- **Skipping combustion safety.** Carbon monoxide is a life-safety issue. Learn it thoroughly.
- **Mixing design manuals with code.** Manual J, S, and D are design references. The adopted code is the legal requirement.
- **Forgetting electrical basics.** Controls and motors are a large part of the trade.
- **Not reading the manufacturer's instructions.** The code often points to them.

## Safety note

HVAC work can expose you to electrical shock, refrigerant, fuel gas, carbon monoxide, and rotating equipment. This manual is for exam study only. Follow your employer's safety program, OSHA requirements, the adopted code, the manufacturer's instructions, and the direction of the AHJ. Use lockout, PPE, and proper ventilation. Handle refrigerants according to EPA rules. If you are not qualified for a task, stop and ask.

## Chapter checklist

- [ ] I confirmed my adopted mechanical code and amendments.
- [ ] I practiced sensible heat, airflow, superheat, and subcooling calculations.
- [ ] I can trace a simple control circuit.
- [ ] I studied combustion air and venting safety.
- [ ] I completed five practice questions and verified the citations.

Next: [CDL](11-cdl.md).
