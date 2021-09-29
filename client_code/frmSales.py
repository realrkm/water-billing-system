from ._anvil_designer import frmSalesTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frmSales(frmSalesTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def btnClose_click(self, **event_args):
    self.raise_event('x-close-alert', value = True)
    
  def btnSaveAndNew_click(self, **event_args):
    if self.date_picker_1.date is None:
      self.label_messages.text = "Sorry, please enter date to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
    
    elif self.drop_down_1.selected_value is not None:
      self.label_messages.text = "Sorry, please select liters to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_sold.text is None:
      self.label_messages.text = "Sorry, please enter quantity sold to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
    
    else:
      self.label_messages.text = ""
      
      value1 = self.date_picker_1.date
      value2 = self.drop_down_1.selected_value
      value3 = self.text_box_sold.text
      
      anvil.server.call_s("save_sale", value1, value2, value3)
      #anvil.server.call_s("save_billing_rates", value1, value2, value3, value4, value5, value6, value7, value8, value9, value10)     
      Notification("Data Updated Successfully", title="Success", style = "success",timeout=1).show() 
      self.btnClose_click()

  

 