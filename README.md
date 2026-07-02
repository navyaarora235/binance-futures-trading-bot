# Simple Binance Futures Testnet Trading Engine

A lightweight, production-grade Python script built for placing orders onto the Binance Futures Testnet (USDT-M) utilizing custom signing logic, strict local input validation, and separate clean structural execution layers.

## Setup Requirements

1. **Clone project layout**: Ensure you maintain the exact directory footprint structure.
2. **Configure Virtual Sandbox and Dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows run: .\venv\Scripts\activate
   pip install -r requirements.txt