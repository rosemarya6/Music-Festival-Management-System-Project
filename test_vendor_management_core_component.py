import vendor_management_core_component 

def test_add_vendor():
    vendor_management_core_component.add_vendor()
    
    assert "Pizza Palace" in vendor_management_core_component.vendors
    assert vendor_management_core_component.vendors["Pizza Palace"]["food"] == "Pizza"
    assert vendor_management_core_component.vendors["Pizza Palace"]["location"] == "Pitch A"

def test_delete_vendor():
    #Add a vendor first so there is something to delete
    vendor_management_core_component.vendors["Pizza Palace"] = {
        "food": "Pizza",
        "location": "Pitch A"
        
    }
    
    #Call the function
    vendor_management_core_component.delete_vendor()
    
    #Check vendor has been removed
    assert "Pizza Palace" not in vendor_management_core_component.vendors 
    
def test_view_vendor(capsys):
    vendor_management_core_component.vendors["Pizza Palace"] = {
        "food": "Pizza",
        "location": "Pitch A"
    } 
    
    vendor_management_core_component.view_vendor()
    
    captured = capsys.readouterr()
    assert captured.out == "Pizza Palace | Pizza | Pitch A\n"
    
def test_update_vendor():
    vendor_management_core_component.vendors["Pizza Palace"] = {
        "food": "Pizza",
        "location": "Pitch A"
    
    }
    vendor_management_core_component.update_vendor()
    
    assert vendor_management_core_component.vendors["Pizza Palace"]["food"] == "Burgers"
    assert vendor_management_core_component.vendors["Pizza Palace"]["location"] == "Pitch B"
    #put Pizza Palace to update, then input the new food type as Burgers and the new location as Pitch B 
    
def test_vendor_functions_can_be_called():
    assert callable(vendor_management_core_component.add_vendor)
    assert callable(vendor_management_core_component.update_vendor)
    assert callable(vendor_management_core_component.delete_vendor)
    assert callable(vendor_management_core_component.view_vendor)
    
    