# DeepThought Reflection Tree Assignment

## Overview
This project implements a deterministic reflection system using a decision tree. It guides users through structured self-reflection across three psychological axes.

## Features
- Deterministic decision tree (no LLM at runtime)
- Structured reflection across:
  - Locus of Control
  - Contribution vs Entitlement
  - Self vs Others
- CLI-based agent to simulate interaction
- Sample transcripts demonstrating different user paths

## Project Structure
- `tree/` → Decision tree + diagram  
- `agent/` → CLI runner  
- `transcripts/` → Sample runs  
- `write-up.md` → Design explanation  

## Run the Agent
```bash
cd agent
python main.py
