# Agent Memory & Forgetting System

## Overview
This project implements an autonomous agent with:
- Short-term memory
- Long-term vector memory
- Automated controlled forgetting

## Memory Types
- STM: Task-level temporary context
- LTM: Persistent vector-based storage (ChromaDB)

## Forgetting Strategy
Memories are scored using:
- Relevance
- Recency
- Frequency
- Task success contribution

Memories below a threshold are deleted automatically.

## Logs
All memory lifecycle events are logged:
- Creation
- Access
- Deletion

## How to Run
```bash
pip install -r requirements.txt
python demo.py
