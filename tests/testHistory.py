from utils.history import HistoryManager

HistoryManager.initialize()

HistoryManager.add(
    "2+2",
    "4"
)

HistoryManager.add(
    "sqrt(144)",
    "12"
)

print(
    HistoryManager.get_all()
)

print(
    HistoryManager.count()
)

print(
    HistoryManager.latest()
)

print(
    HistoryManager.search("sqrt")
)

HistoryManager.delete(0)

HistoryManager.clear()