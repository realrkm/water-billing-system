from ._anvil_designer import MainTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from ..frmSellingPrices import frmSellingPrices
from ..frmSales import frmSales
import anvil.js

class Main(MainTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    anvil.js.call('hideBanner')

  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def btnSellingPrices_click(self, **event_args):
    alert(content=frmSellingPrices(), buttons=[], dismissible=False,large=True)
    self.refresh()
    
  def btnSales_click(self, **event_args):
    alert(content=frmSales(), buttons=[], dismissible=False,large=True)
    self.refresh()
   
  def btnReports_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass




