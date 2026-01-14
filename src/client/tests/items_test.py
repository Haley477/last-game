# Copyright 2025 SERNTEAM.

"""
This module poses as a test suite for Last Game's `items` module.
"""


from typing import override

from client.items import Inventory, Item


class DummyItem(Item):
    """
    A dummy Item implementation for testing purposes.
    """
    def __init__(self, name: str, stackable: bool=True, dict_args: dict[str, any]=None, **kwargs):
        self.success = False
        super().__init__(name, stackable=stackable, dict_args=dict_args, **kwargs)

    @override
    def use(self, **kwargs) -> None:
        """
        A dummy method, since it must be implemented to use an ABC.
        """


class TestItem():
    """
    A test suite for the `Item` class.
    """
    def test_init_kwargs_attributes(self):
        """
        Ensures that all given attributes are saved when using kwargs.
        """
        name = "test_name"
        attr0 = "test_attr0"
        attr1 = "test_attr1"
        attr2 = "test_attr2"
        item = DummyItem(name, attr0=attr0, attr1=attr1, attr2=attr2)
        assert item.name == name
        assert getattr(item, "attr0", None) == attr0
        assert getattr(item, "attr1", None) == attr1
        assert getattr(item, "attr2", None) == attr2

    def test_init_dict_attributes(self):
        """
        Ensures that all given attributes are saved when using a string-key dictionary.
        """
        name = "test_name"
        dict_args = {
            "attr0": "test_attr0",
            "attr1": "test_attr1",
            "attr2": "test_attr2",
        }
        item = DummyItem(name, dict_args=dict_args)
        assert item.name == name
        for key, value in dict_args.items():
            assert getattr(item, key, None) == value

    def test_init_dict_with_kwargs(self):
        """
        Ensures that all given attributes are saved when using both a dictionary and kwargs.
        """
        name = "test_name"
        dict_args = {
            "attr0": "test_attr0",
            "attr1": "test_attr1",
        }
        kwargs_0 = "test_kwargs0"
        kwargs_1 = "test_kwargs1"
        item = DummyItem(name, dict_args=dict_args, kwargs_0=kwargs_0, kwargs_1=kwargs_1)
        assert item.name == name
        for key, value in dict_args.items():
            assert getattr(item, key, None) == value
        assert getattr(item, "kwargs_0", None) == kwargs_0
        assert getattr(item, "kwargs_1", None) == kwargs_1

    def test_init_duplicate_values(self):
        """
        Ensures that duplicate keys are not allowed.
        """
        name = "test_name"
        try:
            DummyItem(name, dict_args={"name": "other_name"})
            assert False, "Should raise an error when duplicate values are passed"
        except ValueError:
            pass

        dict_args = {
            "unique_attr": "unique_attr_value",
            "same_attr": "same_attr_value_0",
        }
        kwargs_unique = "unique_kwargs_value"
        same_attr = "same_attr_value_1"
        try:
            DummyItem(name, dict_args=dict_args, kwargs_unique=kwargs_unique, same_attr=same_attr)
            assert False, "Should raise an error when duplicate values are passed"
        except ValueError:
            pass

    def test_eq(self):
        """
        Ensures that the equals operator (`==`) checks all attributes.
        """
        name = "test_name"
        attr0 = "test_attr0"
        attr1 = "test_attr1"
        attr2 = "test_attr2"
        item = DummyItem(name, attr0=attr0, attr1=attr1, attr2=attr2)
        other_item = item
        assert item == other_item, "Should recognize equal to self"

        assert item != "test", "Should recognize not equal to other types"
        assert item != 12, "Should recognize not equal to other types"

        other_item = DummyItem(name, attr0=attr0, attr1=attr1, attr2=attr2)
        assert item == other_item, "Should know when all values are equal"
        other_item = DummyItem(name, attr0=attr0, attr1=attr1, attr2="different_attribute")
        assert item != other_item, "Should know when a value is different"
        other_item = DummyItem(name, attr0=attr0, attr1=attr1)
        assert item != other_item, "Should know when a value is missing"
        other_item = DummyItem(name, attr0=attr0, attr1=attr1, attr2=attr2, attr3="test_attr3")
        assert item != other_item, "should know when a value is extra"


class TestInventorySlot():
    """
    A test suite for `Inventory`'s nested `Slot` class.
    """
    def test_init(self):
        """
        Ensures that a slot can be initialized with the correct values.
        """
        item = DummyItem("test_item", stackable=True)
        slot = Inventory.Slot(item)
        assert slot.item is item
        assert slot.inventory_index is None
        assert slot.quantity == 1

        index = 12
        slot = Inventory.Slot(item, inventory_index=index)
        assert slot.item is item
        assert slot.inventory_index == index
        assert slot.quantity == 1

        quantity = 7
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.item is item
        assert slot.inventory_index is None
        assert slot.quantity == quantity

    def test_init_stackable(self):
        """
        Ensures that a slot checks for stackablility on creation.
        """
        stackable_item = DummyItem("test_item", stackable=True)
        quantity = 7
        slot = Inventory.Slot(stackable_item, quantity=quantity)
        assert slot.item is stackable_item
        assert slot.quantity == quantity

        unstackable_item = DummyItem("test_item", stackable=False)
        # 1 item for an unstackable item should be no problem
        slot = Inventory.Slot(unstackable_item, quantity=1)
        assert slot.item is unstackable_item
        assert slot.quantity == 1

        try:
            Inventory.Slot(unstackable_item, quantity=quantity)
            assert False, "Should raise an error when trying to stack an unstackable item"
        except ValueError:
            pass

    def test_init_quantities(self):
        """
        Ensures that a slot adequately handles various item quantities on creation.
        """
        item = DummyItem("test_item", stackable=True)
        quantity = 7
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.quantity == quantity, "Should have no issues with normal quantities"

        # This would normally be a stupid choice, but it's been left in as a feature, just in case
        quantity = 0
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.quantity == quantity, "Should have no issues with zero items"

        quantity = 2**32  # arbitrarily large number
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.quantity == quantity, "Should have no issues with large quantities"

        quantity = -1
        try:
            Inventory.Slot(item, quantity=quantity)
            assert False, "Should raise an error when quantity is negative"
        except ValueError:
            pass

    def test_add(self):
        """
        Ensures that more of the same type of item can be added to a slot.
        """
        item = DummyItem("test_item", stackable=True)
        quantity = 7
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.quantity == quantity

        add_quantity = 21
        new_quantity = quantity + add_quantity
        assert slot.add(add_quantity) == new_quantity
        assert slot.quantity == new_quantity

        add_quantity = 3
        new_quantity += add_quantity
        assert slot.add(add_quantity) == new_quantity
        assert slot.quantity == new_quantity

        add_quantity = 0
        assert slot.add(add_quantity) == new_quantity

        add_quantity = -1
        try:
            slot.add(add_quantity)
            assert False, "Should raise an error when adding a negative quantity"
        except ValueError:
            assert slot.quantity == new_quantity

    def test_add_unstackable(self):
        """
        Ensures that the slot checks for whether its item can be stacked when adding more than 1.
        """
        unstackable_item = DummyItem("test_item", stackable=False)
        quantity = 1
        slot = Inventory.Slot(unstackable_item, quantity=quantity)
        assert slot.quantity == quantity

        add_quantity = 7
        try:
            slot.add(add_quantity)
            assert False, "Should raise an error when trying to stack an unstackable item"
        except ValueError:
            assert slot.quantity == quantity

        add_quantity = 0
        assert slot.add(add_quantity) == quantity
        assert slot.quantity == quantity

        slot = Inventory.Slot(unstackable_item, quantity=0)
        assert slot.add(quantity) == quantity
        assert slot.quantity == quantity

        slot = Inventory.Slot(unstackable_item, quantity=0)
        add_quantity = 7
        try:
            slot.add(add_quantity)
            assert False, "Should raise an error when trying to stack an unstackable item"
        except ValueError:
            assert slot.quantity == 0

    def test_remove(self):
        """
        Ensures that items can be removed from a slot.
        """
        item = DummyItem("test_item", stackable=True)
        quantity = 7
        slot = Inventory.Slot(item, quantity=quantity)
        assert slot.quantity == quantity

        remove_quantity = 3
        new_quantity = quantity - remove_quantity
        assert slot.remove(remove_quantity) == new_quantity
        assert slot.quantity == new_quantity

        # Down to 0 (can remove all items)
        remove_quantity = new_quantity
        new_quantity = 0
        assert slot.remove(remove_quantity) == new_quantity
        assert slot.quantity == new_quantity

    def test_remove_errors(self):
        """
        Ensures that various invalid inputs are handled correctly.
        """
        item = DummyItem("test_item", stackable=True)
        quantity = 7
        slot = Inventory.Slot(item, quantity=quantity)

        remove_quantity = quantity + 1
        try:
            slot.remove(remove_quantity)
            assert False, "Should raise an error when removing more items than are present"
        except ValueError:
            assert slot.quantity == quantity

        remove_quantity = 0
        assert slot.remove(remove_quantity) == quantity
        assert slot.quantity == quantity

        remove_quantity = -1
        try:
            slot.remove(remove_quantity)
            assert False, "Should raise an error when removing a negative quantity"
        except ValueError:
            assert slot.quantity == quantity

    def test_move(self):
        """
        Ensures that a slot's index is updated when it is "moved".
        """
        item = DummyItem("test_item", stackable=True)
        index = 12
        slot = Inventory.Slot(item, inventory_index=index)
        assert slot.inventory_index == index

        new_index = 7
        slot.move(new_index)
        assert slot.inventory_index == new_index


class TestInventory():
    """
    A test suite for the `Inventory` class.
    """
    def test_init_capacity(self):
        """
        Ensures that an inventory can be initialized with a given capacity.
        """
        capacity = 32
        inventory = Inventory(capacity=capacity)
        assert inventory.capacity == capacity
        assert len(inventory.get_inventory()) == capacity
        assert all(slot is None for slot in inventory.get_inventory())

        capacity = 16
        inventory = Inventory(capacity=capacity)
        assert inventory.capacity == capacity
        assert len(inventory.get_inventory()) == capacity
        assert all(slot is None for slot in inventory.get_inventory())

        capacity = 0
        inventory = Inventory(capacity=capacity)
        assert inventory.capacity == capacity
        assert len(inventory.get_inventory()) == capacity

        capacity = -1
        try:
            Inventory(capacity=capacity)
            assert False, "Should raise an error when capacity is negative"
        except ValueError:
            pass

    def test_init_item_list(self):
        """
        Ensures that the inventory handles a starting list of items correctly.
        """
        capacity = 16
        item_list = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=item_list)
        assert inventory.capacity == capacity
        assert len(inventory.get_inventory()) == len(item_list)
        for i, slot in enumerate(inventory.get_inventory()):
            assert slot.item == item_list[i]

        capacity = len(item_list) * 2
        inventory = Inventory(capacity=capacity, items=item_list)
        assert inventory.capacity == capacity
        for i, slot in enumerate(inventory.get_inventory()):
            if i < len(item_list):
                assert slot.item == item_list[i]
            else:
                assert slot is None

        capacity = len(item_list) - 1
        try:
            Inventory(capacity=capacity, items=item_list)
            assert False, "Should raise an error when the capacity is smaller than the item list"
        except ValueError:
            pass

    def test_add(self):
        """
        Ensures that items can be added to an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        item = DummyItem("test_item")
        slot = inventory.add_item(item)
        assert slot is not None
        assert slot.item == item
        assert slot.quantity == 1
        assert slot in inventory.get_inventory()
        assert inventory.get_all_items() == [slot]

        other_item = DummyItem("other_item")
        other_slot = inventory.add_item(other_item, quantity=0)
        assert other_slot is None
        assert slot in inventory.get_inventory()
        assert inventory.get_all_items() == [slot]

    def test_add_stackable(self):
        """
        Ensures that stackable items are handled correctly when added to an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        stackable_item = DummyItem("test_stackable_item", stackable=True)
        quantity = 7

        stackable_slot = inventory.add_item(stackable_item, quantity=quantity)
        assert stackable_slot is not None
        assert stackable_slot.item == stackable_item
        assert stackable_slot.quantity == quantity
        assert stackable_slot in inventory.get_inventory()
        assert inventory.get_all_items() == [stackable_slot]

        add_quantity = 3
        new_quantity = quantity + add_quantity
        assert inventory.add_item(stackable_item, quantity=add_quantity) is stackable_slot
        assert stackable_slot.quantity == new_quantity
        assert stackable_slot in inventory.get_inventory()
        assert inventory.get_all_items() == [stackable_slot]

        assert inventory.add_item(stackable_item, quantity=0) is stackable_slot
        assert stackable_slot.quantity == new_quantity
        assert stackable_slot in inventory.get_inventory()
        assert inventory.get_all_items() == [stackable_slot]

    def test_add_unstackable(self):
        """
        Ensures that unstackable items are handled correctly when added to an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        unstackable_item = DummyItem("test_unstackable_item", stackable=False)

        unstackable_slot = inventory.add_item(unstackable_item)
        assert unstackable_slot is not None
        assert unstackable_slot.item == unstackable_item
        assert unstackable_slot in inventory.get_inventory()
        assert inventory.get_all_items() == [unstackable_slot]

        try:
            inventory.add_item(unstackable_item, quantity=3)
            assert False, "Should raise an error when trying to add multiple unstackable items"
        except ValueError:
            assert unstackable_slot in inventory.get_inventory()
            assert inventory.get_all_items() == [unstackable_slot]

        new_unstackable_slot = inventory.add_item(unstackable_item)
        assert new_unstackable_slot is not None
        assert new_unstackable_slot is not unstackable_slot
        assert new_unstackable_slot.item == unstackable_item
        assert new_unstackable_slot in inventory.get_inventory()
        assert unstackable_slot in inventory.get_inventory()
        items = inventory.get_all_items()
        assert len(items) == 2
        assert unstackable_slot in items
        assert new_unstackable_slot in items

    def test_add_invalid_inputs(self):
        """
        Ensures that invalid input is handled correctly when adding items to an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        item = DummyItem("test_item")

        try:
            inventory.add_item(item, quantity=-1)
            assert False, "Should raise an error when trying to add a negative quantity"
        except ValueError:
            pass

        try:
            inventory.add_item("not_an_Item")
            assert False, "Should raise an error when trying to add a non-Item"
        except TypeError:
            pass

    def test_add_full_inventory(self):
        """
        Ensures that the inventory behaves as expected when adding to a full one.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity,
                              items=[DummyItem(f"test_item_{i}") for i in range(capacity)])
        new_item = DummyItem("test_item", stackable=False)

        assert inventory.add_item(new_item) is None, "Inventory out of space"

    def test_add_same_name(self):
        """
        Ensures that different items bearing the same name are not stacked together.
        """
        capacity = 16
        inventory = Inventory(capacity=capacity)
        item_name = "test_item"
        items = [DummyItem(item_name, stackable=True, id=index) for index in range(capacity)]
        slots: list[Inventory.Slot] = []
        for count, item in enumerate(items):
            quantity = count + 1
            slot = inventory.add_item(item, quantity=quantity)
            assert slot not in slots
            assert slot in inventory.get_inventory()
            assert slot.quantity == quantity
            slots.append(slot)

        assert len(inventory.get_inventory()) == capacity
        assert len(inventory.get_all_items()) == capacity

    def test_get(self):
        """
        Ensures that an item slot's details can be retrieved.
        """
        capacity = 4
        items = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        for item in items:
            slot = inventory.get_item(item_name=item.name)
            assert slot is not None
            assert slot in inventory.get_inventory()
            assert slot in inventory.get_all_items()
            assert slot.item == item
            assert slot is inventory.get_item(inventory_index=slot.inventory_index)
            assert slot is inventory.get_item(inventory_index=slot.inventory_index,
                                              item_name=item.name)

        assert inventory.get_item(item_name="not_a_real_item") is None

        inventory = Inventory(capacity=capacity)
        for i in range(capacity):
            assert inventory.get_item(inventory_index=i) is None

    def test_get_invalid_inputs(self):
        """
        Ensures that the `get_item` method handles invalid inputs correctly.
        """
        capacity = 4
        items = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        try:
            inventory.get_item()
            assert False, "Should raise an error when no arguments are passed"
        except ValueError:
            pass

        try:
            inventory.get_item(inventory_index=capacity)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

        try:
            inventory.get_item(inventory_index=-1)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

    def test_get_by_name(self):
        """
        Ensures that all item slots with the same name can be retrieved.
        """
        capacity = 4
        item_name = "test_name"
        items = [DummyItem(item_name, id=i) for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        item_slots = inventory.get_item(item_name=item_name)
        assert item_slots is not None
        assert isinstance(item_slots, list)
        assert len(item_slots) == capacity  # i.e., all matching names in the inventory
        for slot in item_slots:
            assert slot.item.name == item_name

        # If the item name exists, but mismatches the requested index, it should return None
        items = [DummyItem(f"{item_name}_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)
        assert inventory.get_item(inventory_index=0, item_name="other_name") is None
        assert inventory.get_item(inventory_index=0, item_name=f"{item_name}_1") is None
        assert inventory.get_item(inventory_index=2, item_name=f"{item_name}_0") is None

    def test_move(self):
        """
        Ensures that an item can be moved within an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        slot = inventory.add_item(DummyItem("test_item"))

        assert inventory.get_inventory() == [slot, None, None, None]
        assert slot.inventory_index == 0
        assert inventory.move_item(0, 1)
        assert inventory.get_inventory() == [None, slot, None, None]
        assert slot.inventory_index == 1
        assert inventory.move_item(1, 3)
        assert inventory.get_inventory() == [None, None, None, slot]
        assert slot.inventory_index == 3
        assert inventory.move_item(3, 0)
        assert inventory.get_inventory() == [slot, None, None, None]
        assert slot.inventory_index == 0

        # Test that a None cannot be moved
        assert not inventory.move_item(1, 2)
        assert inventory.get_inventory() == [slot, None, None, None]
        assert slot.inventory_index == 0
        assert not inventory.move_item(3, 0)
        assert inventory.get_inventory() == [slot, None, None, None]
        assert slot.inventory_index == 0

    def test_move_swap(self):
        """
        Ensures that an item can be swapped with another within an inventory.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity)
        slot = inventory.add_item(DummyItem("test_item"))
        other_slot = inventory.add_item(DummyItem("other_item"))

        assert inventory.get_inventory() == [slot, other_slot, None, None]
        assert slot.inventory_index == 0
        assert other_slot.inventory_index == 1
        assert inventory.move_item(0, 1)
        assert inventory.get_inventory() == [other_slot, slot, None, None]
        assert slot.inventory_index == 1
        assert other_slot.inventory_index == 0
        assert inventory.move_item(0, 3)
        assert inventory.get_inventory() == [None, slot, None, other_slot]
        assert slot.inventory_index == 1
        assert other_slot.inventory_index == 3
        assert inventory.move_item(3, 1)
        assert inventory.get_inventory() == [None, other_slot, None, slot]
        assert slot.inventory_index == 3
        assert other_slot.inventory_index == 1

        # Ensure that it can be moved to itself
        assert inventory.move_item(3, 3)
        assert inventory.get_inventory() == [None, other_slot, None, slot]
        assert slot.inventory_index == 3
        assert other_slot.inventory_index == 1

    def test_move_invalid_input(self):
        """
        Ensures that the `move_item` method handles invalid inputs correctly.
        """
        capacity = 4
        inventory = Inventory(capacity=capacity,
                              items=[DummyItem(f"test_item_{i}") for i in range(capacity)])

        try:
            inventory.move_item(capacity, 0)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

        try:
            inventory.move_item(-1, 0)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

        try:
            inventory.move_item(0, capacity)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

        try:
            inventory.move_item(0, -1)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

    def test_remove(self):
        """
        Ensures that items can be removed from an inventory based on name.
        """
        capacity = 4
        items = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        for item in items:
            slot = inventory.remove_item(item_name=item.name)
            assert slot is not None
            assert slot not in inventory.get_inventory()
            assert slot not in inventory.get_all_items()
        assert inventory.remove_item(item_name="not_a_real_item") is None

    def test_remove_index(self):
        """
        Ensures that items can be removed from an inventory based on inventory index.
        """
        capacity = 4
        items = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        for i in range(capacity):
            slot = inventory.remove_item(inventory_index=i)
            assert slot is not None
            assert slot not in inventory.get_inventory()
            assert slot not in inventory.get_all_items()
            assert len(inventory.get_all_items()) == capacity - i - 1
        for i in range(capacity):
            assert inventory.remove_item(inventory_index=i) is None

    def test_remove_quantity(self):
        """
        Ensures that multiple items can be removed from a slot, all at once.
        """
        capacity = 4
        item = DummyItem("test_item", stackable=True)
        inventory = Inventory(capacity=capacity)
        quantity = 7
        slot = inventory.add_item(item, quantity=quantity)

        remove_quantity = 4
        new_quantity = quantity - remove_quantity
        assert inventory.remove_item(item_name=item.name, quantity=remove_quantity) is slot
        assert slot.quantity == new_quantity
        assert slot in inventory.get_inventory()

        remove_quantity = new_quantity
        assert inventory.remove_item(item_name=item.name, quantity=remove_quantity) is slot
        assert slot.quantity == 0
        assert slot not in inventory.get_inventory()

        slot = inventory.add_item(item, quantity=quantity)
        remove_quantity = 0
        assert inventory.remove_item(item_name=item.name, quantity=remove_quantity) is slot
        assert slot.quantity == quantity
        assert slot in inventory.get_inventory()

        remove_quantity = -1
        assert inventory.remove_item(item_name=item.name, quantity=remove_quantity) is None
        assert slot.quantity == quantity
        assert slot in inventory.get_inventory()

        remove_quantity = quantity + 1
        assert inventory.remove_item(item_name=item.name, quantity=remove_quantity) is None
        assert slot.quantity == quantity
        assert slot in inventory.get_inventory()

    def test_remove_shared_name(self):
        """
        Ensures that the system does not accidentally delete the wrong item when multiple items
        share the same name (it just aborts if it doesn't know what to do).
        """
        capacity = 4
        item_name = "test_name"
        inventory = Inventory(capacity=capacity, items=[DummyItem(item_name, id=i)
                                                        for i in range(capacity)])

        try:
            inventory.remove_item(item_name=item_name)
            assert False, "Should raise an error when multiple items share the same name"
        except ValueError:
            pass

        assert inventory.remove_item(inventory_index=0, item_name=item_name) is not None

    def test_remove_invalid_input(self):
        """
        Ensures that the `remove_item` method handles invalid inputs correctly.
        """
        capacity = 4
        items = [DummyItem(f"test_item_{i}") for i in range(capacity)]
        inventory = Inventory(capacity=capacity, items=items)

        try:
            inventory.remove_item()
            assert False, "Should raise an error when no arguments are passed"
        except ValueError:
            pass

        try:
            inventory.remove_item(inventory_index=capacity)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass

        try:
            inventory.remove_item(inventory_index=-1)
            assert False, "Should raise an error when the index is out of range"
        except ValueError:
            pass
