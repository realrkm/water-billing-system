from ._anvil_designer import frmSellingPricesTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class frmSellingPrices(frmSellingPricesTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def btnClose_click(self, **event_args):
    self.raise_event('x-close-alert', value = True)

  def btnSaveAndNew_click(self, **event_args):
    if self.text_box_1.text is None:
      self.label_messages.text = "Sorry, please enter 2 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
    
    elif self.text_box_2.text is None:
      self.label_messages.text = "Sorry, please enter 5 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_3.text is None:
      self.label_messages.text = "Sorry, please enter 10 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_4.text is None:
      self.label_messages.text = "Sorry, please enter 20 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_5.text is None:
      self.label_messages.text = "Sorry, please enter 25 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
    
    elif self.text_box_6.text is None:
      self.label_messages.text = "Sorry, please enter 30 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_7.text is None:
      self.label_messages.text = "Sorry, please enter 100 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_8.text is None:
      self.label_messages.text = "Sorry, please enter 310 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_9.text is None:
      self.label_messages.text = "Sorry, please enter 5000 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
      
    elif self.text_box_10.text is None:
      self.label_messages.text = "Sorry, please enter 10000 Ltrs selling price to continue."
      self.label_messages.foreground = "Red"
      self.label_messages.font_size = 18
      self.refresh()
    
    else:
      self.label_messages.text = ""
      
      value1 = self.text_box_1.text
      value2 = self.text_box_2.text
      value3 = self.text_box_3.text
      value4 = self.text_box_4.text
      value5 = self.text_box_5.text
      value6 = self.text_box_6.text
      value7 = self.text_box_7.text
      value8 = self.text_box_8.text
      value9 = self.text_box_9.text
      value10 = self.text_box_10.text     
      
      anvil.server.call_s("save_billing_rates", value1)
      #anvil.server.call_s("save_billing_rates", value1, value2, value3, value4, value5, value6, value7, value8, value9, value10)     
      Notification("Data Updated Successfully", title="Success", style = "success",timeout=1).show() 
      self.btnClose_click()