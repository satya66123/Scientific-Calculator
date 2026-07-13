from utils.exporter import Exporter

history = [

    {
        "timestamp":"2026-07-14 10:00",
        "expression":"2+3",
        "result":"5"
    },

    {
        "timestamp":"2026-07-14 10:05",
        "expression":"sqrt(144)",
        "result":"12"
    }

]

print(
    Exporter.export_txt(history)
)

print(
    Exporter.export_json(history)
)

print(
    Exporter.export_csv(history)
)

print(
    Exporter.export_markdown(history)
)