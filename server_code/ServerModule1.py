import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime

@anvil.server.callable
def save_sale(value1, value2, value3):
  app_tables.tbl_sales.add_row(SaleDate=value1, Liters=value2, Sold=value3)
  
@anvil.server.callable
def save_billing(value1, value2, value3, value4 ,value5, value6, value7, value8, value9 ,value10):
  app_tables.tbl_billingrates.add_row(Ltrs2=value1, Ltrs5=value2, Ltrs10=value3, Ltrs20=value4, Ltrs25=value5, Ltrs30=value6, Ltrs100=value7, Ltrs310=value8, Ltrs5000=value9,Ltrs10000=value10)

  
  
  
  
  
  
  
  
  
  
  