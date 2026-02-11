from app.dao.sales_dao import SalesDAO

class AnalyticsService:
    def __init__(self):
        self.sales_dao = SalesDAO()

    def get_sales_by_region(self):
        return self.sales_dao.get_total_sales_by_region()

    def get_sales_by_category(self):
        return self.sales_dao.get_total_sales_by_category()

    def get_monthly_trend(self):
        return self.sales_dao.get_monthly_sales_trend()
