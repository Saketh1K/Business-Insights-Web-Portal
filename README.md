Business Insights Web Portal - Walkthrough
Overview
This project satisfies the requirements for a scalable Business Insights Web Portal using Flask, MySQL, Docker, and Plotly.

Architecture
The application follows a Modular Architecture:

Controller Layer (app/controllers): Handles HTTP requests and responses.
Service Layer (app/services): Contains business logic (Ingestion, Analytics).
DAO Layer (app/dao): Manages direct database interactions using mysql-connector-python pooling.
Database Design & Scalability
MySQL Schema
Normalization: Separated regions and products to minimize redundancy.
Indexing:
sales(sale_date): Optimizes time-series queries.
sales(product_id, region_id): speeds up joins for analytics.
products(category): Optimizes category-based filtering.
Scalability Strategies
Connection Pooling: Implemented in BaseDAO to handle concurrent requests efficiently.
Dockerization: The app is containerized, allowing horizontal scaling behind a load balancer (e.g., Nginx).
Bulk Insert: The IngestionService uses executemany for efficient data loading.
User Interface
Dashboard Mockup
Review
Dashboard Mockup

The dashboard features:

Sales by Region: Bar chart comparing performance across regions.
Sales by Category: Pie chart showing product category distribution.
Monthly Sales Trend: Line chart visualizing revenue growth over time.
Running the Application
Prerequisites
Docker & Docker Compose
Steps
Build and Run:
bash
docker-compose up --build
Access Dashboard: Open http://localhost:5000 in your browser.
Generate Data: Click "Generate Data" in the sidebar to populate the database.
View Insights: Refresh the dashboard to see Plotly visualizations.
Testing
Run unit tests with pytest:

bash
pytest tests/

