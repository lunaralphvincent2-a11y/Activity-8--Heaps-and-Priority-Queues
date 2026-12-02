import heapq


def priority_scheduler(jobs):
    queue = []
    for order, (job, priority) in enumerate(jobs):
        heapq.heappush(queue, (-priority, order, job))
    release_order = []
    while queue:
        priority, order, job = heapq.heappop(queue)
        release_order.append(job)
        print("Released Job:", job, "| Priority:", -priority)
    return release_order


if __name__ == "__main__":
    tests = [[("Job A", 2), ("Job B", 5), ("Job C", 1), ("Job D", 4), ("Job E", 3)],
             [], [("Job A", 1)],
             [("Job A", 5), ("Job B", 5), ("Job C", 5)]]
    for jobs in tests:
        print("Jobs:", jobs)
        print("Release Order:", priority_scheduler(jobs))
        print()
