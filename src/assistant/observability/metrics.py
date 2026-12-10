from collections import Counter

events = Counter()


def count_event(name):
    events[name] += 1


def prometheus_text():
    lines = ["# HELP assistant_graph_events_total Graph events in the API process.",
             "# TYPE assistant_graph_events_total counter"]
    lines.extend(f'assistant_graph_events_total{{event="{name}"}} {count}' for name, count in sorted(events.items()))
    return "\n".join(lines) + "\n"
