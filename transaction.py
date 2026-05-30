"""Transaction model for the Personal Finance Manager."""


class Transaction:
    """Represents a single income or expense entry."""

    def __init__(self, t_type, amount, category, date, transaction_id=None):
        self.transaction_id = transaction_id
        self.t_type = t_type
        self.amount = float(amount)
        self.category = category
        self.date = date

    def to_dict(self):
        return {
            "id": self.transaction_id,
            "type": self.t_type,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            t_type=data["type"],
            amount=data["amount"],
            category=data["category"],
            date=data["date"],
            transaction_id=data.get("id"),
        )

    def __str__(self):
        tid = self.transaction_id if self.transaction_id is not None else "-"
        return (
            f"{tid:<4} {self.t_type:<9} {self.amount:<10.2f} "
            f"{self.category:<14} {self.date}"
        )
