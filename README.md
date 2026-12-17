# payment-system-alesya

An asynchronous Python command-line demo that processes several purchases concurrently using a local PayPal simulator.

## Description

For each purchase, `PaymentService` looks up the item, applies the discount, calculates tax on the discounted price, and requests a payment. After a successful charge, it notifies the configured listeners. The demo keeps payments in memory and prints simulated emails to the terminal. It requires no PayPal credentials and moves no money.

### Architecture and design patterns

The application lives in [src/payment_system_alesya](src/payment_system_alesya/).

| Package or module | Responsibility | Architectural role or pattern |
| --- | --- | --- |
| `main.py`, `config.py` | Read the command-line arguments and environment settings, then start the demo. | Application entry point |
| `factories` | Build the configured components and pass them to the `PaymentService` constructor. | Factory functions and Dependency Injection |
| `services` | Coordinate item lookup, pricing, payment, and notifications in `process_payment()`. | Service Layer |
| `repositories` | Load and validate the JSON catalog and find items by ID. | Repository |
| `pricing` | Supply a pricing strategy and wrap it with optional `DiscountFeature` and `TaxFeature` calculations. | Strategy and Decorator |
| `providers` | Adapt the PayPal API to the `PaymentProvider` interface and convert responses to `PaymentInfo`. | Adapter |
| `mock_apis` | Simulate PayPal requests and store transactions for the duration of a run. | In-memory API simulator |
| `notifier` | Notify subscribed email and file listeners concurrently after each successful payment. | Observer |

## Getting Started

Run all commands from the project root.

### Dependencies

The project requires Python 3.13 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/). Install the project and its dependencies using the versions in [uv.lock](uv.lock).

```bash
uv sync --locked
```

This creates a virtual environment in `.venv` and installs Pydantic for validation, python-dotenv for configuration, and Rich for console logging. The commands below use `uv run`, so you can leave the environment inactive.

### Installing

#### 1. Configure the item catalog

The included [data/items.json](data/items.json) already contains five items. To customize it, edit the JSON array. For example, these three items cover all the default payments.

```json
[
  { "id": "1", "name": "Помада", "price_cents": 1100 },
  { "id": "2", "name": "Тушь", "price_cents": 700 },
  { "id": "3", "name": "Пудра", "price_cents": 2500 }
]
```

Use a unique string `id` and a non-empty string `name` for each item. Set `price_cents` to an integer in US cents. For example, `1100` means $11.00. The catalog accepts zero, but the mock provider requires a positive final charge.

#### 2. Configure the environment

If you don't already have a `.env` file, copy the [example](.env-example).

```bash
cp .env-example .env
```

Edit `.env`

```dotenv
PAYMENT_PROVIDER=paypal
ITEMS_PATH=data/items.json
DISCOUNT_PERCENT=5
TAX_PERCENT=20
PAYPAL_BASE_API_URL=https://api-m.sandbox.paypal.com/
NOTIFICATION_EMAIL=demo@example.com
NOTIFICATION_MESSAGE="Payment received"
LOG_FILE=
```

- `PAYMENT_PROVIDER` is required. Only `paypal` is implemented. The simulator ignores `PAYPAL_BASE_API_URL`.
- Use whole numbers for both percentages. Set either to `0` to disable it. A 100% discount produces a zero charge, which the provider rejects.
- `NOTIFICATION_EMAIL` sets the recipient shown in the simulated email. Leave it empty to disable email notifications.
- `NOTIFICATION_MESSAGE` sets the message for both listeners. Set `LOG_FILE=payments.log` to append notifications to a file, or leave it empty to disable file logging.

#### 3. Choose the payments for `run()`

Edit `DEMO_PAYMENTS` near the top of [main.py](src/payment_system_alesya/main.py). Each pair contains a `user_id` and an `item_id`, both strings. The second value must match an `id` in the catalog.

```python
DEMO_PAYMENTS = (
    ("007", "1"),
    ("008", "2"),
    ("009", "3"),
)
```

To add another purchase for user `007`, add `("007", "4"),` before the closing parenthesis if item `"4"` is in your catalog. The `run()` function uses `asyncio.gather()` to process all pairs concurrently. Results may appear in any order.

### Executing program

Run the demo with the default `.env` file.

```bash
uv run payment-system-alesya
```

To use a different configuration, pass its path as the first argument.

```bash
uv run payment-system-alesya .env.local
```

With the example settings, expect three `Payment successful` entries. For item `"1"`, the 5% discount reduces $11.00 to $10.45. Adding 20% tax brings the total to $12.54, shown as `amount_cents=1254`.

Run the test suite with the standard library's test runner.

```bash
uv run python -m unittest discover -v
```

## Authors

Alesya Yarmosh
