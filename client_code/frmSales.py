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

  def btnClose_click(self, **event_args):
    self.raise_event('x-close-alert', value = True)

 