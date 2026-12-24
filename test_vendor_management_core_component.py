import vendor_management_core_component 

def test_add_vendor():
    vendor_management_core_component.add_vendor()
    
    assert "Pizza Palace" in vendor_management_core_component.vendors
    assert vendor_management_core_component.vendors["Pizza Palace"]["food"] == "Pizza"
    assert vendor_management_core_component.vendors["Pizza Palace"]["location"] == "Pitch 1"
