# Copyright 2025 SERNTEAM.

"""
This module handles all items and inventory-related logic, including the Abstract Base Class
Item.
"""


from abc import ABC, abstractmethod


class Item(ABC):
    """
    An abstract class that can hold any number of attributes.

    Each Item must have a `name` attribute (a `str`) and can be stackable or not.
    """
    def __init__(self, name: str, stackable: bool=True, dict_args: dict[str, any]=None, **kwargs):
        """
        Assigns this instance the given name and sets itself to be nowhere in the inventory.

        Parameters:
            name (str):       The name of this item
            stackable (bool): Whether this item can be stacked with others of the same type
            dict_args (dict): Any additional attributes to be assigned to this item
            kwargs:           Any additional attributes to be assigned to this item

        Raises:
            ValueError: If the same attribute is set twice (such as the reserved `index`)
        """
        self.name = name
        self.stackable = stackable
        if dict_args is not None:
            for key, value in dict_args.items():
                if hasattr(self, key):
                    raise ValueError(f"Attribute {key} is reserved and cannot be set")
                setattr(self, key, value)
        for key, value in kwargs.items():
            if hasattr(self, key):
                raise ValueError(f"Attribute {key} is reserved and cannot be set")
            setattr(self, key, value)

    def __str__(self):
        return f"Item {self.name}: {self.__dict__}"

    def __eq__(self, other: 'Item') -> bool:
        if self is other:
            return True
        if not isinstance(other, Item):
            return False
        if len(self.__dict__) != len(other.__dict__):
            return False
        for key, value in self.__dict__.items():
            if key != 'index' and (not hasattr(other, key) or value != getattr(other, key, None)):
                return False
        return True

    def is_stackable(self) -> bool:
        """
        Determines whether this item can be stacked with others of the same type.

        If the `stackable` attribute was not set, it is considered to be stackable.

        Returns:
            stackable (bool): Whether this item can be stacked with others of the same type
        """
        return not hasattr(self, "stackable") or self.stackable

    @abstractmethod
    def use(self, **kwargs) -> None:
        """
        Performs any necessary operations in order to use this item.

        Parameters:
            kwargs: Any additional arguments that may be necessary for using this item
        """


class Inventory:
    """
    A container class for Items.
    """
    class Slot:
        """
        Represents a single slot in an Inventory, holding an Item and its quantity, as well as where
        in the inventory this slot is located.
        """
        def __init__(self, item: Item, inventory_index: int=None, quantity: int=1):
            """
            Parameters:
                item (Item):           The item type this slot represents
                inventory_index (int): The index of this slot in the inventory
                quantity (int):        The number of items in this slot (must be at least 0)

            Raises:
                ValueError: If the quantity is negative or exceeds the item's stackability
            """
            self.item = item
            self.inventory_index = inventory_index
            if quantity < 0:
                raise ValueError("Cannot have negative items")
            if quantity > 1 and not item.is_stackable():
                raise ValueError(f"Item {item.name} is not stackable; attempted to stack "
                                 f"{quantity}")
            self.quantity = quantity

        def __str__(self):
            return f"{self.item.name} (x{self.quantity})"

        def add(self, quantity: int=1) -> int:
            """
            Stacks the given quantity of objects into this slot, if there is room to do so.

            Parameters:
                quantity (int): The number of items to add to this slot (must be at least 0)

            Returns:
                new_quantity (int): The new total number of items in this slot

            Raises:
                ValueError: If the quantity is negative or exceeds the item's stackability
            """
            if quantity < 0:
                raise ValueError("Cannot add negative items; use remove(quantity) instead")
            # Only throw if adding the requested quantity would put us at more than 1 item
            if not self.item.is_stackable() and self.quantity + quantity > 1:
                raise ValueError(f"Item {self.item.name} is not stackable")
            self.quantity += quantity
            return self.quantity

        def move(self, new_index: int) -> None:
            """
            Saves this slot's new inventory index (does not move the slot in the inventory itself).

            Parameters:
                new_index (int): The new index in the inventory to which this slot is being moved
            """
            self.inventory_index = new_index

        def remove(self, quantity: int=1) -> int:
            """
            Removes the given quantity of objects from this slot, if enough items exist to do so.

            Parameters:
                quantity (int): The number of items to remove from this slot (must be at least 0)

            Returns:
                new_quantity (int): The new total number of items in this slot

            Raises:
                ValueError: If the quantity is negative or exceeds the number of items in this slot
            """
            if quantity < 0:
                raise ValueError("Cannot remove negative items; use add(quantity) instead")
            if self.quantity < quantity:
                raise ValueError(f"Cannot remove {quantity} items; only {self.quantity} available")
            self.quantity -= quantity
            return self.quantity


    def __init__(self, capacity: int=32, items: list[Item] | None=None):
        """
        Creates a new Inventory with a certain capacity, adding the provided items if any.

        Parameters:
            capacity (int):     The maximum number of items that can be held in this inventory
            items (list[Item]): The items to add to this inventory to start

        Raises:
            ValueError: If the number of items provided exceeds the inventory capacity
        """
        if capacity < 0:
            raise ValueError("Inventory capacity must be at least 0")
        self.slots: list[Inventory.Slot | None] = [None] * capacity
        self.capacity = capacity
        if items is not None:
            for item in items:
                if self.add_item(item) is None:
                    raise ValueError("Too many unique items added to inventory to start")

    def __str__(self):
        items = self.get_all_items()
        inventory_size = len(items)
        return f"Inventory ({inventory_size}/{self.capacity}): {','.join(items)}"

    def get_inventory(self) -> list[Slot]:
        """
        Returns:
            items (list[Slot]): All items in the inventory, including empty slots
        """
        return self.slots

    def add_item(self, item: Item, quantity: int=1) -> Slot | None:
        """
        Adds the given item to the inventory if there is space.

        Parameters:
            item (Item): The item to add to the inventory

        Returns:
            item_slot (Slot): The inventory slot where the item was added
            None: if the item could not be added due to lack of space

        Raises:
            TypeError:  if the given item is not an Item type
            ValueError: if the quantity is negative, or the item is not stackable and quantity > 1
        """
        if not isinstance(item, Item):
            raise TypeError(f"Expected Item type, got {type(item)} ({item})")
        stackable = item.is_stackable()
        if quantity < 0:
            raise ValueError("Cannot add negative items; use remove_item instead")
        if quantity > 1 and not stackable:
            raise ValueError(f"Item {item.name} is not stackable; call add_item multiple times")

        # Stack the item if it's stackable and one is already found in the inventory
        item_slot = self.get_item(item_name=item.name)
        if isinstance(item_slot, list):
            for slot in item_slot:
                if slot.item == item:
                    item_slot = slot
                    break
            if isinstance(item_slot, list):  # i.e., we never found the right item
                item_slot = None
        if quantity == 0:
            return item_slot  # either a slot or None; either way, nothing was added
        if item_slot is not None and item_slot.item == item and stackable:
            item_slot.add(quantity)
            return item_slot

        # If there is a blank space in the inventory, add the item as its own slot
        if None in self.slots:
            index = self.slots.index(None)
            item_slot = Inventory.Slot(item, inventory_index=index, quantity=quantity)
            self.slots[index] = item_slot
            return item_slot

        return None

    def get_all_items(self) -> list[Slot]:
        """
        Returns:
            items (list[Slot]): All items in the inventory, excluding empty slots
        """
        return [slot for slot in self.slots if slot is not None]

    def get_item(self, inventory_index: int | None=None, item_name: str | None=None) \
            -> Slot | list[Slot] | None:
        """
        Attempts to locate an item with the given name or at the given index, returning the
        correlating inventory slot if found.

        Because we're only searching by item name, if multiple items share a name, a list of
        all of their slots will be returned.

        Parameters:
            inventory_index (int): The index of the item in the inventory
            item_name (str):       The name of the item to locate

        Returns:
            item_slot (Slot):   The slot in the inventory where the item was found
            slots (list[Slot]): A list of slots where the item name was found
            None: if the item could not be found

        Raises:
            ValueError: if neither index nor item name was provided, or the index is out of bounds
        """
        if inventory_index is None and item_name is None:
            raise ValueError("Either inventory_index or item_name must be provided")

        # If we were given the inventory index to seek out
        if inventory_index is not None:
            if not 0 <= inventory_index < self.capacity:
                raise ValueError(f"Invalid inventory index {inventory_index} "
                                 f"(bounds 0-{self.capacity})")
            item_slot = self.slots[inventory_index]
            # Ensure the requested item name matches with the item at the given index
            if item_name is not None and (item_slot.item is None
                                          or item_slot.item.name != item_name):
                return None
            return item_slot

        # Else we were given the item name to seek out
        slots: list[Slot] = []  # use a list in case multiple items have the same name
        for item_slot in self.get_all_items():
            if item_slot.item.name == item_name:
                slots.append(item_slot)
        return None if not slots else slots[0] if len(slots) == 1 else slots

    def move_item(self, from_index: int, to_index: int) -> bool:
        """
        Attempts to move the item at the given index to the new index, swapping the two if
        necessary.

        Parameters:
            from_index (int): The index of the item to move
            to_index (int):   The index where the item should be moved

        Returns:
            success (bool): Whether the item(s) was/were successfully moved

        Raises:
            ValueError: if either index is out of bounds
        """
        slot_to_move = self.get_item(inventory_index=from_index)
        if slot_to_move is None:
            return False
        destination_slot = self.get_item(inventory_index=to_index)

        slot_to_move.move(to_index)
        if destination_slot is not None:
            destination_slot.move(from_index)
        self.slots[to_index] = slot_to_move
        self.slots[from_index] = destination_slot
        return True

    def remove_item(self, inventory_index: int | None=None, item_name: str | None=None,
                    quantity: int=1) -> Slot | None:
        """
        Attempts to remove the requested item from the inventory, returning it if one was removed.

        Parameters:
            inventory_index (int): The index of the item in the inventory, if known
            item_name (str):       The name of the item to locate and remove
            quantity (int):        The number of items to remove from the inventory

        Returns:
            item_slot (Slot): The slot in the inventory where the item(s) was/were found \
                                       and from which it/they was/were removed
            None: if the item could not be found

        Raises:
            ValueError: if neither index nor item name was provided, or the index is out of bounds
        """
        item_slot = self.get_item(inventory_index=inventory_index, item_name=item_name)
        if isinstance(item_slot, list):
            raise ValueError("Couldn't determine which item is being removed; use inventory_index")

        if item_slot is not None:  # the requested item was found successfully
            try:
                if item_slot.remove(quantity) == 0:
                    self.slots[item_slot.inventory_index] = None
                return item_slot
            except ValueError:
                pass
        return None
