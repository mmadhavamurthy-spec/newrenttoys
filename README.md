# RentToys & Rent — Streamlit landing page

A responsive, interactive rental marketplace landing page concept for toys and everyday rental products.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## What's included
- Hero landing section and rental categories
- Product cards with sample INR per-day rental rates
- Search and category filters
- Rental duration and start-date selection
- Session-based cart and estimated rental total
- Booking request form (demo only)
- Locally bundled image assets

## Important before launch
- Product rates, ratings, inventory and contact details are illustrative placeholders.
- The booking form does not send or persist orders. Connect a backend/database and notification service.
- Add real inventory, delivery zones, rental terms, deposits, late fees, cancellation/refund policy, identity verification and payment gateway.
- Replace the demo email/phone and review all legal/privacy requirements.
