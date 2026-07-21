# DSA4030 — Secure Backup and Recovery (Group 11)

Simulated ransomware attack, backup, and recovery project for a PostgreSQL database, built using Docker, Duplicati, and PostgreSQL 15.

## Overview

This project implements and tests a secure backup and recovery system that can withstand and recover from a simulated ransomware attack. A 200,000-record Kaggle sales dataset was loaded into PostgreSQL, backed up daily with AES-256 encryption via Duplicati, and successfully restored after a simulated attack (dropping the production table).

## Components

- **PostgreSQL 15** — database container (`g11-postgres`), port 5433
- **Duplicati** — encrypted backup tool (`g11-duplicati`), port 8200
- **Docker Compose** — orchestrates both containers

## Security Controls

- Authentication hardened from `trust` to `scram-sha-256`
- Least-privilege read-only user (`analyst_readonly`)
- AES-256 encrypted, daily scheduled backups
- Integrity verification via Duplicati "Verify Files"
- Network exposure checks (only 5433 and 8200 reachable)

## Repository Structure

├── docker-compose.yml
├── config/pg_hba.conf
├── scripts/ → load_data.py, simulate_attack.sql, restore_check.sql
├── data/ → sample dataset
├── evidence/ → screenshots for each security test
└── docs/ → full project report
