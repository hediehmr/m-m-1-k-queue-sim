import random
import math
import pandas as pd
import heapq

def read_parameters(filename):
    with open(filename, "r") as file:
        lines = file.readlines()

    theta = float(lines[0].strip())
    service_rate = float(lines[1].strip())

    return theta, service_rate
class Event:
    def __init__(self, event_type, time, customer_number):
        self.event_type = event_type
        self.time = time
        self.customer_number = customer_number
    def __lt__(self, other):
        return self.time < other.time

class EventList:
    def __init__(self):
        self.events = []

    def add_event(self, event):
        heapq.heappush(self.events, (event.time, event))

    def get_next_event(self):
        _, event = heapq.heappop(self.events)
        return event

    def is_empty(self):
        return len(self.events) == 0

    def rebuild_heap(self):
        heapq.heapify(self.events)

def exponential_random(lmbda):
    x = random.random()
    return -math.log(1 - x) / lmbda

def simulate_queue(lmbda):
    queue = []
    blocked_customers = 0
    deadline_customers = 0
    Time = 0
    Nc = 0
    removed_customer = set()
    theta = 3
    service_rate = 1
    num_customers = 1000_000
    arrived_customer = 1
    event_list = EventList()
    entry_event = Event("entry", 0, arrived_customer)
    event_list.add_event(entry_event)

    while not event_list.is_empty():
        event = event_list.get_next_event()

        if event.event_type == "deadline" or event.event_type == "departure":
            if event.customer_number in removed_customer:
                removed_customer.remove(event.customer_number)
                continue

        Nc += len(queue) * (event.time - Time)
        Time = event.time

        if event.event_type == "entry":
            if arrived_customer < num_customers:
                arrival_time = Time + exponential_random(lmbda)
                arrived_customer += 1
                entry_event = Event("entry", arrival_time, arrived_customer)
                event_list.add_event(entry_event)

            if 14 > len(queue) >= 0:
              if len(queue) > 0:
                for i in range(len(event_list.events)):
                  _ , event_ = event_list.events[i]
                  if event_.event_type == "departure":
                      event_.time = Time + ((len(queue)+1) / len(queue) * (event_.time - Time))
                      updated_event = Event(event_.event_type, event_.time, event_.customer_number)
                      event_list.events[i] = (updated_event.time, updated_event)
                event_list.rebuild_heap()
              queue.append(event.customer_number)
              service_time = exponential_random(service_rate)
              departure_time = Time + (service_time * len(queue))
              departure_event = Event("departure", departure_time, event.customer_number)
              event_list.add_event(departure_event)
              waiting_time = exponential_random(1 / theta)
              deadline_time = Time + waiting_time
              deadline_event = Event("deadline", deadline_time, event.customer_number)
              event_list.add_event(deadline_event)

            elif len(queue) == 14:
                blocked_customers += 1

        elif event.event_type == "deadline":
            deadline_customers += 1
            queue.remove(event.customer_number)
            removed_customer.add(event.customer_number)
            for i in range(len(event_list.events)):
              _ , event_ = event_list.events[i]
              if event_.event_type == "departure":
                  event_.time = Time + (len(queue) / (len(queue)+1) * (event_.time - Time))
                  updated_event = Event(event_.event_type, event_.time, event_.customer_number)
                  event_list.events[i] = (updated_event.time, updated_event)
            event_list.rebuild_heap()

        elif event.event_type == "departure":
            queue.remove(event.customer_number)
            removed_customer.add(event.customer_number)
            for i in range(len(event_list.events)):
              _ , event_ = event_list.events[i]
              if event_.event_type == "departure":
                  event_.time = Time + (len(queue) / (len(queue)+1) * (event_.time - Time))
                  updated_event = Event(event_.event_type, event_.time, event_.customer_number)
                  event_list.events[i] = (updated_event.time, updated_event)
            event_list.rebuild_heap()

    Nc /= Time

    return blocked_customers / num_customers, deadline_customers / num_customers, Nc

# Read theta and service rate from parameters.conf
theta, service_rate = read_parameters("parameters.conf")

# Create a DataFrame to store simulation results
results_df = pd.DataFrame(columns=["lambda", "Blocked Customers", "Deadline Customers", "Avg Customers in Queue"])

lambdas = [5, 10, 15]

# Open a file for writing
with open("simulation_results_expo.txt", "w") as file:
    # Write table header to the file
    file.write("{:<10s}{:<20s}{:<20s}{:<30s}\n".format("Lambda", "Blocked Customers", "Deadline Customers", "Avg Customers in Queue"))
    file.write("-" * 80 + "\n")

    # Iterate over different values of lambda
    for lmbda in lambdas:
        Pb, Pd, Nc = simulate_queue(lmbda)
        # Write table row to the file
        file.write("{:<10.1f}{:<20.8f}{:<20.8f}{:<30.8f}\n".format(lmbda, Pb, Pd, Nc))

    # Write table footer tothe file
    file.write("-" * 80 + "\n")

# Print a message indicating that the results have been saved
print("Simulation results have been saved to simulation_results.txt.")