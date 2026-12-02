# Odoo 18 Real Estate Modules

Custom Odoo 18 addons for managing real estate listings, buyer offers, invoicing integration, PDF reports, and an OWL dashboard.

## Modules

- `addons/estate`: Property listings, property types, buyer offers, computed metrics (`total_area`, `best_price`, `price_per_sqm`), validation constraints, `res.users` view inheritance, QWeb PDF report, OWL dashboard, and unit tests.
- `addons/estate_account`: Link module depending on `estate` and `account` that generates a draft customer invoice (6% commission + administrative fees) when a property is marked as sold.

## Quick Start (Docker)

```bash
docker compose up -d
```

Open `http://localhost:8069`, create a database, enable Developer Mode, update the Apps list, and activate **Real Estate** and **Real Estate Accounting**.

## Running Tests

```bash
docker compose exec odoo odoo -d <db_name> --http-port=8070 --test-tags /estate --stop-after-init
```
