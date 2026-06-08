# DataDeck 🃏

Abstract Card Architecture & Battle Strategies

A Python project from the 42 curriculum focused on abstract factories, capability systems, strategy patterns, polymorphism, and scalable object-oriented architecture.

---

# Overview

`DataDeck` is an advanced object-oriented programming project that simulates a modular creature-card battle system inspired by strategy and monster-collection games.

The project explores several professional software-design patterns used in real-world scalable systems:

- Abstract Factory Pattern
- Strategy Pattern
- Polymorphism
- Multiple Inheritance
- Capability Composition
- Interface-Based Architecture
- Runtime Behavior Selection

Instead of building a simple battle game, the project focuses on designing a flexible architecture capable of supporting:
- multiple creature families
- evolving entities
- reusable capabilities
- interchangeable battle behaviors
- scalable tournament systems

The goal is to think like a software architect rather than only implementing isolated classes.

---

# Repository Structure

```bash
datadeck_repo/
    Common-core---DataDeck-ffb25e27-c9ba-4032-a325-c9882793fc0d-main/
        __init__.py
        ex0/
            Card.py
            CreatureCard.py
            __init__.py
            main.py
        ex1/
            ArtifactCard.py
            Deck.py
            SpellCard.py
            __init__.py
            main.py
        ex2/
            Combatable.py
            EliteCard.py
            Magical.py
            __init__.py
            main.py
        ex3/
            AggressiveStrategy.py
            CardFactory.py
            FantasyCardFactory.py
            GameEngine.py
            GameStrategy.py
            __init__.py
            main.py
        ex4/
            Rankable.py
            TournamentCard.py
            TournamentPlatform.py
            __init__.py
            main.py
```

---

# Core Concepts

# Abstract Factory Pattern

The first part of the project introduces the Abstract Factory design pattern.

Factories create related creature families without exposing concrete implementations directly.

Example:

```python
factory.create_base()
factory.create_evolved()
```

This architecture:
- hides implementation details
- groups related objects
- improves scalability
- centralizes object creation

---

# Polymorphism

All creatures share a common interface through the abstract `Creature` base class.

Each creature:
- overrides `attack()`
- customizes behaviors
- keeps shared interfaces consistent

This allows battle systems to interact with creatures generically without knowing exact subclasses.

---

# Multiple Inheritance & Capabilities

The second exercise introduces capability systems through multiple inheritance.

Capabilities remain independent from creatures:

```python
class HealCapability
class TransformCapability
```

Creatures combine:
- creature identity
- special abilities

without tightly coupling systems together.

This demonstrates composition-oriented architecture and reusable behavior systems.

---

# Strategy Pattern

The final exercise introduces the Strategy design pattern.

Instead of hardcoding battle logic into creatures, strategies define behavior dynamically:

```python
NormalStrategy
AggressiveStrategy
DefensiveStrategy
```

This allows:
- interchangeable combat logic
- runtime behavior selection
- cleaner tournament orchestration
- scalable battle systems

---

# Exercise 0 — Creature Factory

## Objective

Build a modular creature-generation system using abstract factories.

---

## Creature Base Class

The project introduces an abstract `Creature` class containing:
- creature name
- creature type
- abstract attack behavior
- generic description system

Example concepts:

```python
attack()
describe()
```

---

## Creature Families

Different creature families are implemented through specialized subclasses.

Examples include:
- Flameling
- Pyrodon
- Aquabub
- Torragon

Each creature overrides:
- attack behavior
- type information
- evolution identity

---

## Factory System

The architecture separates creation logic into factories:

```python
FlameFactory
AquaFactory
```

Each factory:
- creates base creatures
- creates evolved creatures
- encapsulates family logic

This mirrors real-world software systems where object creation becomes centralized and configurable.

---

## Encapsulation Design

One important architectural constraint is that concrete creatures are hidden from external users.

The package exposes:
- factories only

This demonstrates API exposure control and clean package design.

---

# Exercise 1 — Capabilities

## Objective

Extend creatures dynamically using reusable capability systems.

---

## Healing Capability

The project introduces:

```python
HealCapability
```

This abstract capability defines healing behavior independently from creatures.

Creatures using healing capabilities:
- inherit creature behavior
- inherit healing functionality
- remain compatible with battle systems

Examples:
- Sproutling
- Bloomelle

---

## Transform Capability

The second capability introduces stateful transformations:

```python
TransformCapability
```

Transforming creatures:
- modify internal state
- change attack behavior dynamically
- revert back after transformations

Examples:
- Shiftling
- Morphagon

This demonstrates state-dependent polymorphism.

---

## Multiple Inheritance

Creatures combine multiple systems:

```python
Creature + Capability
```

This allows:
- reusable behaviors
- extensible architecture
- independent feature systems

without duplicating logic.

---

# Exercise 2 — Abstract Strategy

## Objective

Create a scalable tournament system using interchangeable battle strategies.

---

## Battle Strategies

The project introduces abstract battle orchestration through:

```python
BattleStrategy
```

Each strategy determines how creatures behave during tournaments.

---

## Normal Strategy

```python
NormalStrategy
```

Behavior:
- simple direct attacks

Compatible with:
- all creatures

---

## Aggressive Strategy

```python
AggressiveStrategy
```

Behavior:
- transform
- attack
- revert

Compatible with:
- transform-capable creatures

---

## Defensive Strategy

```python
DefensiveStrategy
```

Behavior:
- attack
- heal

Compatible with:
- healing-capable creatures

---

## Validation System

Strategies validate compatibility dynamically:

```python
is_valid()
```

Invalid combinations raise dedicated exceptions with explicit error messages.

This introduces:
- defensive programming
- runtime validation
- safe architecture design

---

## Tournament Engine

The tournament system:
- receives multiple opponents
- dynamically applies strategies
- organizes creature battles
- handles runtime errors safely

This simulates scalable orchestration systems commonly used in enterprise software.

---

# Design Patterns Used

| Pattern | Purpose |
|---|---|
| Abstract Factory | Create related creature families |
| Strategy Pattern | Dynamic battle behavior |
| Polymorphism | Shared interfaces with specialized behaviors |
| Multiple Inheritance | Combine capabilities dynamically |
| Encapsulation | Hide implementation details |
| Runtime Validation | Safe strategy execution |

---

# Technical Requirements

According to the project rules:

- Python 3.10+
- flake8 compliance
- mandatory type hints
- mypy compatibility
- graceful exception handling
- no external libraries
- package-based architecture

The project emphasizes clean software architecture and reusable object-oriented design.

---

# Running the Project

## Exercise 0

```bash
python3 battle.py
```

## Exercise 1

```bash
python3 capacitor.py
```

## Exercise 2

```bash
python3 tournament.py
```

---

# Skills Developed

Through this project, students practice:

- Advanced Object-Oriented Programming
- Abstract Classes
- Design Patterns
- Strategy Pattern
- Abstract Factory Pattern
- Multiple Inheritance
- Runtime Polymorphism
- Capability Systems
- Defensive Programming
- Package Architecture
- Tournament Orchestration

---

# Real-World Relevance

The architectural ideas explored in this project directly apply to:

- game engines
- plugin systems
- backend architectures
- workflow orchestration
- enterprise software
- AI behavior systems
- distributed services
- scalable APIs

The Strategy Pattern and Abstract Factory Pattern are heavily used in:
- large-scale backend systems
- game development
- simulation software
- extensible frameworks

---

# What I Learned

Through `DataDeck`, I learned:

- how abstract factories centralize object creation
- how strategy systems decouple behaviors from entities
- how multiple inheritance enables reusable capabilities
- how polymorphism simplifies large architectures
- how runtime validation protects systems from invalid states
- how scalable software systems separate responsibilities cleanly

This project significantly strengthened my understanding of professional object-oriented architecture and advanced software design patterns.

