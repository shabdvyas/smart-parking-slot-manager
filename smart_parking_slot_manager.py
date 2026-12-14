"""Smart Parking Slot Manager - simulator with allocation, billing and occupancy."""
import math
from dataclasses import dataclass, field

HOURLY_RATE = {"car": 40, "bike": 15, "ev": 50}  # rupees per hour
SLOT_TYPES = {"car": "C", "bike": "B", "ev": "E"}


@dataclass
class Slot:
    slot_id: str
    vehicle_type: str
    vehicle_no: str = ""
    entry_hour: float = 0.0

    @property
    def occupied(self):
        return bool(self.vehicle_no)


@dataclass
class ParkingLot:
    name: str
    slots: list = field(default_factory=list)
    revenue: float = 0.0
    served: int = 0

    @classmethod
    def build(cls, name, counts):
        slots = []
        for vtype, count in counts.items():
            slots += [Slot(f"{SLOT_TYPES[vtype]}{i + 1}", vtype) for i in range(count)]
        return cls(name, slots)

    def park(self, vehicle_no, vehicle_type, entry_hour):
        for slot in self.slots:
            if slot.vehicle_type == vehicle_type and not slot.occupied:
                slot.vehicle_no, slot.entry_hour = vehicle_no, entry_hour
                return slot.slot_id
        return None

    def exit(self, vehicle_no, exit_hour):
        for slot in self.slots:
            if slot.vehicle_no == vehicle_no:
                hours = max(1, math.ceil(exit_hour - slot.entry_hour))
                fee = hours * HOURLY_RATE[slot.vehicle_type]
                slot.vehicle_no = ""
                self.revenue += fee
                self.served += 1
                return slot.slot_id, hours, fee
        return None

    def occupancy(self):
        by_type = {}
        for vtype in SLOT_TYPES:
            group = [s for s in self.slots if s.vehicle_type == vtype]
            used = sum(s.occupied for s in group)
            by_type[vtype] = (used, len(group))
        return by_type

    def nearest_free(self, vehicle_type):
        free = [s.slot_id for s in self.slots if s.vehicle_type == vehicle_type and not s.occupied]
        return free[0] if free else None


def main():
    lot = ParkingLot.build("Shin Mall Parking", {"car": 4, "bike": 3, "ev": 2})
    print("Smart Parking Slot Manager -", lot.name)
    events = [("park", "RJ27-CA-1234", "car", 9.0), ("park", "RJ27-BK-555", "bike", 9.5),
              ("park", "DL8C-EV-9001", "ev", 10.0), ("park", "RJ14-CB-777", "car", 10.25),
              ("park", "RJ27-CA-2222", "car", 11.0), ("park", "RJ27-CA-3333", "car", 11.5),
              ("park", "RJ27-CA-4444", "car", 12.0)]
    for _, plate, vtype, hour in events:
        slot = lot.park(plate, vtype, hour)
        print(f"  {hour:05.2f}h {plate} ({vtype}) -> {slot or 'FULL - turned away'}")
    print("\nOccupancy at peak:")
    for vtype, (used, total) in lot.occupancy().items():
        bar = "#" * used + "-" * (total - used)
        print(f"  {vtype:<5} [{bar}] {used}/{total}")
    print("\nExits and billing (ceil to full hour):")
    for plate, hour in [("RJ27-CA-1234", 13.4), ("RJ27-BK-555", 12.0), ("DL8C-EV-9001", 15.1)]:
        slot, hours, fee = lot.exit(plate, hour)
        print(f"  {plate} left slot {slot} after {hours}h - fee Rs {fee}")
    print(f"\nRevenue so far: Rs {lot.revenue:.0f} from {lot.served} vehicles")
    print("Nearest free car slot now:", lot.nearest_free("car"))


if __name__ == "__main__":
    main()
