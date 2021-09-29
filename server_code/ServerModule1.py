import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime

@anvil.server.callable
def save_sale(value1, value2, value3):
  app_tables.tbl_sales.add_row(SaleDate=value1, Liters=value2, Sold=value3)
  
@anvil.server.callable
def save_billing(value1, value2):
  app_tables.tbl_billingrates.add_row(TwoLtrs=value1, FiveLtrs=value2)
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  