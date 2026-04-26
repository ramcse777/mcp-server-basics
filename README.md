# MCP Server Basics

A working MCP (Model Context Protocol) server built with Python.
Connects to Claude Desktop and exposes 5 tools.

## Tools
- `ping` — health check
- `add_numbers` — adds two numbers
- `get_current_datetime` — returns current date and time
- `read_file` — reads a text file
- `check_bnpl_eligibility` — BNPL credit decision tool (FinTech domain)

## Setup
pip install mcp

## Run in MCP Inspector
mcp dev server.py

## Stack
Python 3.14 · MCP SDK · Claude Desktop