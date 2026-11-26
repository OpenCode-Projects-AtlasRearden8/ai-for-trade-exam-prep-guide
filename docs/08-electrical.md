---
title: Electrical
summary: A study map for electrical licensing exams, with the formulas, code habits, and practice questions that matter most.
---

# Electrical

Electrical exams reward three things: understanding the theory, finding the rule in the adopted code, and doing clean calculations. You do not need to memorize the entire National Electrical Code. You do need to know how it is organized, which articles you use most, and how to verify an answer.

This chapter is a study map, not a substitute for your adopted edition. Electrical requirements vary by state, city, and edition. Always confirm the exact rule in the code book your jurisdiction adopted.

## Know your source stack

- **The adopted edition of NFPA 70, the National Electrical Code (NEC).** Confirm the year in your exam bulletin.
- **Your state or local amendments.** These can change or add requirements.
- **The exam candidate bulletin.** It names the exam, the references allowed, and the rules for tabs and notes.
- **A reputable electrical calculations textbook or handbook.** Use it for explanations, not as a substitute for the code.
- **Your employer's safety procedures and the manufacturer's instructions.** These matter on the job and often clarify code requirements.

If you work under a licensed electrician, ask questions. Apprenticeship is part of exam prep.

## The core knowledge map

Most electrical exams draw from a predictable set of domains. The weight of each domain varies by exam.

| Domain | What to study |
| --- | --- |
| Electrical theory | Ohm's law, power, series and parallel circuits, AC basics |
| Wiring methods | Cables, raceways, supports, boxes, enclosures |
| Conductors | Types, insulation, ampacity, adjustment, voltage drop |
| Overcurrent protection | Fuses, breakers, coordination, continuous loads |
| Grounding and bonding | System grounding, equipment grounding, bonding jumpers |
| Devices and outlets | Receptacles, switches, GFCI, AFCI, Boxes |
| Motors and HVAC equipment | Motor circuits, disconnects, overload protection, controls |
| Transformers | Turns ratio, current ratio, protection, grounding |
| Special locations | Bathrooms, kitchens, garages, pools, hazardous locations |
| Services and feeders | Service equipment, feeders, load calculations |
| Safety and code administration | Permits, inspections, AHJ, code language |

You do not need equal depth in every domain. Use your exam outline and your practice test results to decide where to spend time.

## The math toolkit

Electrical exams use a small set of formulas over and over. Learn them well enough to write them from memory, then verify the units.

### Ohm's law

```text
V = I × R
I = V / R
R = V / I
```

Where V is voltage in volts, I is current in amperes, and R is resistance in ohms.

### Power

```text
P = V × I
P = I² × R
P = V² / R
```

Where P is power in watts.

### Series circuits

```text
R_total = R1 + R2 + R3 + ...
I_total = I1 = I2 = I3
V_total = V1 + V2 + V3
```

### Parallel circuits

```text
1 / R_total = 1 / R1 + 1 / R2 + 1 / R3 + ...
V_total = V1 = V2 = V3
I_total = I1 + I2 + I3
```

For two resistors only, the product-over-sum shortcut works:

```text
R_total = (R1 × R2) / (R1 + R2)
```

### Voltage drop

A common single-phase approximation is:

```text
VD = (2 × K × I × L) / CM
```

Where K is a resistivity constant (about 12.9 for copper and 21.2 for aluminum in this common approximation), I is current, L is the one-way length, and CM is the conductor circular mil area. Confirm the method and constants your exam expects, and remember that voltage drop is not the same as ampacity.

### Box fill and conduit fill

Box fill and conduit fill are table-driven. Do not memorize the tables. Learn:

- Where the rules live in your adopted code.
- Which table applies to your situation.
- How to count conductors, devices, clamps, and equipment grounding conductors.
- How to handle different conductor sizes and insulation types.

In the NEC, box fill starts with Article 314.16 and Table 314.16(B). Conduit fill tables are in Chapter 9. Your edition may differ, so verify.

### Ampacity and adjustment

Ampacity questions usually involve:

1. Finding the base ampacity in the applicable table.
2. Applying correction factors for temperature.
3. Applying adjustment factors for the number of current-carrying conductors.
4. Checking termination temperature limits.
5. Checking the overcurrent device and continuous-load rules.

In the 2023 NEC, the common conductor ampacity table is Table 310.16. Older editions used different table numbers. Verify in your book.

## How to study each domain

### Theory

Do ten basic problems a day for a week. Write the formula, substitute the numbers with units, solve, and check whether the answer is physically sensible. If you get 1,200 amperes on a household circuit, you made a mistake.

### Code navigation

Practice with the index and the table of contents. Use the lookup drills in [Code-Book Lookup Practice](05-code-book-lookup.md). Mark the articles you use most, if tabs are allowed. Learn the difference between a requirement, an exception, and an informational note.

### Wiring methods and boxes

Study the common methods in your jurisdiction. Learn how support, protection, box size, and connection rules work together. Practice box-fill questions with a real table.

### Grounding and bonding

This is a high-value topic and a common weak spot. Learn the difference between grounding and bonding, the types of grounding electrodes, equipment grounding conductors, bonding jumpers, and the rules for services and separately derived systems. Draw the concepts from memory.

### Overcurrent protection

Learn the difference between overload, short circuit, and ground fault. Study breaker and fuse types, series ratings, continuous loads, and the rules for tap conductors. Practice reading a one-line diagram.

### Motors and HVAC

Learn the difference between motor branch-circuit protection and overload protection. Study disconnects, controllers, nameplate data, and the tables used for motor calculations. If you work on HVAC equipment, learn the control circuit basics too.

### Transformers

Learn the turns ratio, voltage ratio, current ratio, and the difference between primary and secondary protection. Practice a few basic calculations.

### Special locations

Make a one-page summary for bathrooms, kitchens, garages, outdoors, pools, and hazardous locations. Focus on the concept behind the rule, not a list of numbers.

## Practice questions

These questions are for study. The answers are deliberately short. Verify every code reference in your adopted edition.

### Question 1: Ohm's law

A 120-volt circuit draws 10 amperes. What is the resistance?

**Answer:** R = V / I = 120 / 10 = 12 ohms.

**Verify:** Write the formula and units. Check that the current is continuous or intermittent only if the question asks.

### Question 2: Power

A 240-volt circuit draws 15 amperes. What is the power?

**Answer:** P = V × I = 240 × 15 = 3,600 watts, or 3.6 kilowatts.

**Verify:** Check whether the load is resistive or has a power factor. For a purely resistive load, this is the real power. For AC equipment, the question may require a different calculation.

### Question 3: Parallel resistance

Two 10-ohm resistors are connected in parallel. What is the total resistance?

**Answer:** R_total = (10 × 10) / (10 + 10) = 100 / 20 = 5 ohms.

**Verify:** The total resistance of parallel resistors is always less than the smallest resistor. Five ohms is less than ten, so the answer is sensible.

### Question 4: Voltage drop

A single-phase 120-volt circuit carries 20 amperes through 100 feet of 10 AWG copper conductor. Using the common approximation with K = 12.9 and CM = 10,380, what is the approximate voltage drop?

**Answer:** VD = (2 × 12.9 × 20 × 100) / 10,380 = 51,600 / 10,380 ≈ 4.97 volts, or about 5 volts. That is about 4.1 percent of 120 volts.

**Verify:** Confirm the conductor size, length, current, and the method your exam expects. Voltage drop is separate from ampacity.

### Question 5: Code lookup

Where would you look in the NEC to find the volume allowances for boxes and the rules for counting conductors?

**Answer:** Start with Article 314, specifically the box-fill provisions and Table 314.16(B), then read the surrounding text and exceptions.

**Verify:** Check your adopted edition's article and table numbers. Read the definitions and the exception language.

## An eight-week electrical focus

| Week | Focus | Practice |
| --- | --- | --- |
| 1 | Exam format, Ohm's law, power | 20 calculation problems |
| 2 | Definitions, wiring methods, boxes | 10 box-fill lookups |
| 3 | Conductors, ampacity, overcurrent | 10 table lookups |
| 4 | Grounding, bonding, GFCI, AFCI | Draw diagrams from memory |
| 5 | Practice test one | Log every miss |
| 6 | Motors, transformers, special locations | Rewrite missed questions |
| 7 | Practice test two, voltage drop | Timed lookup drills |
| 8 | Final review and exam logistics | Light retrieval only |

## Common electrical study mistakes

- **Memorizing tables instead of learning where they are.** You can look up values. You need to know which table and how to use it.
- **Skipping grounding and bonding.** It is a large, high-value topic and a common source of missed questions.
- **Ignoring exceptions.** Many exam questions are built around an exception.
- **Using an old edition.** A rule from a previous code cycle may be wrong for your exam.
- **Practicing calculations without units.** Unit errors are the most common math mistake.
- **Not practicing with the actual book.** If the exam allows a code book, your hands should know it.

## Safety note

Electrical work can kill you. This manual is for exam study only. On the job, follow your employer's safety program, OSHA requirements, the adopted code, the manufacturer's instructions, and the direction of the AHJ. De-energize, lock out, test, and use personal protective equipment according to your training. If you are not qualified for a task, stop and ask.

## Chapter checklist

- [ ] I confirmed my adopted NEC edition and local amendments.
- [ ] I wrote the Ohm's law and power formulas from memory.
- [ ] I found the box-fill and conduit-fill tables in my book.
- [ ] I practiced grounding and bonding concepts.
- [ ] I completed five practice questions and verified the citations.

Next: [Plumbing](09-plumbing.md).
