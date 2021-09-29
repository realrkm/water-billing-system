import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime

#@anvil.server.callable
#def save_billing_rates(value1, value2, value3, value4, value5, value6, value7, value8, value9, value10):
# app_tables.tbl_billingrates.add_row(2Ltrs=value1,5Ltrs=value2,10Ltrs=value3,20Ltrs=value4,25Ltrs=value5,30Ltrs=value6,100Ltrs=value7,310Ltrs=value8,5000Ltrs=value9,10000Ltrs=value10)
  
@anvil.server.callable
def save_sale(value1, value2, value3):
  app_tables.tbl_sales.add_row(SaleDate=value1, Liters=value2, Sold=value3)
  
  
  
  
  
  
  
  
  
  
  
  