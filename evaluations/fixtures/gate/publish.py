def sample(state):
    export = {"A": state}
    screen = 7
    queries = []
    attempts = 0
    for second in (0, 5, 10):
        attempts += 1
        if any(job in ("active", "stalled") for job in export.values()):
            continue
        queries.append(2)
        screen = 8
        break
    print(state, "attempts", attempts, "started", len(queries),
          "refused", attempts - len(queries), "query_ms", queries,
          "B sees", screen, "elapsed_ms", second * 1000 + sum(queries))


for phase in ("absent", "active", "stalled", "recovered"):
    sample(phase)
