# End-to-End Supply Chain Replenishment System & Analytics Control Tower

## 📌 Project Overview
This repository contains a production-grade data engineering pipeline and analytics control tower designed to optimize inventory levels for a multi-warehouse distribution center. The system processes raw data, segments inventory based on velocity, implements relational constraints, builds advanced analytical database views (FIFO queues and safety thresholds), and surfaces real-time insights via an executive-level interactive application.

The core objective is to minimize **Out-of-Stock Percentage (OOS%)** and systematically stabilize **Days of Inventory (DOI)** using algorithmic and relational rule engines.

---

## 🛠️ Tech Stack & Architecture
* **Data Tiering & Analytics:** Python (Pandas Engine)
* **Database Management System:** SQL (SQLite Relational Engine)
* **Business Intelligence:** Power BI Desktop & Service (DAX Architecture)

```text
[ Raw Supply Chain CSVs ] ──> [ Python: ABC Velocity Tiering ] ──> [ Relational SQL Database ]
                                                                             │
                                                                 (Advanced Operational Views)
                                                                             │
                                                                             ▼
                                                                [ Power BI Control Tower ]
Core Technical Implementations
1. Algorithmic SKU Rationalization (Python)
Applied the Pareto Principle (80/20 Rule) to calculate cumulative revenue contributions across historical sales.

Automated classification of inventory into distinct operational velocity categories:

Class A: Generates the top 80% of cumulative revenue (High-velocity items requiring tight safety stock tracking).

Class B: Generates the next 15% of cumulative revenue (Moderate-velocity items).

Class C: Generates the lowest 5% of cumulative revenue (Low-velocity items targeted for liquidation or stock control).

2. Relational Schema Engineering & Advanced SQL Logic Views
Constructed a fully relational multi-table database schema establishing explicit primary/foreign key configurations, indexes, and cascades.

FIFO Stock Queue: Engineered an advanced data depletion view utilizing window functions (ROW_NUMBER() OVER (PARTITION BY sku_id ORDER BY received_date ASC)) to map absolute inventory picking priority based on batch arrival.

Replenishment Threshold Triggers: Authored nested case statements that continuously evaluate current stock levels against calculated safety parameters to surface real-time warnings: OUT OF STOCK, REORDER, and HEALTHY.

3. Interactive Analytics Control Tower (Power BI)
Developed a dynamic, fully color-themed, high-density dashboard optimized for executive and procurement review:

Custom Business Logic DAX Measures: Coded explicit metrics like Out-of-Stock Percentage (OOS%) and Days of Inventory (DOI) using robust, error-tolerant division handlers.

High-Density Volumetrics: Deployed an interactive Treemap representing total stock distribution across product categories to pinpoint asset distribution instantly.

Advanced UI & Conditional Formatting: Integrated visual card depth via drop-shadow mechanics and mapped strict rule-based row coloring (Pastel Red for OUT OF STOCK, Pastel Yellow for REORDER) to serve as a scannable, actionable checklist.

📊 Dashboard Control Tower Interface
Below is the live structure of the interactive application interface. Clicking on any warehouse tile or product category blocks dynamically shifts calculations across all KPIs instantly:

💡 How to Interact: > * Slicing via the interactive warehouse buttons (WH-North, WH-South, WH-East) recalculates metrics on the fly.

Clicking directly into a category section on the Treemap dynamically cross-filters the underlying operational table to show only specific at-risk items.

📁 Repository Structure
Plaintext
Supply-Chain-Replenishment-System/
│
├── data/                            # Processed transactional and catalog datasets
├── scripts/
│   ├── abc_analysis.py              # Algorithmic Pareto-tiering Python script
│   └── database_setup.sql           # SQL Relational Schema and analytical logic views
│
├── dashboard/
│   ├── replenishment_analytics.pbix # Interactive Power BI control tower application
│   └── dashboard_preview.jpg        # Operational dashboard capture image
│
└── README.md                        # Project architecture documentation
