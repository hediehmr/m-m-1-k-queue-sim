# M/M/1/K Queue Simulation with Processor Sharing and Deadlines

This project implements both simulation and analytical models for an M/M/1/K queueing system with processor sharing, limited capacity ($K=14$), Poisson arrivals, exponential service times, and customer deadlines. Deadlines can be either exponentially distributed or fixed. The system models key performance metrics such as blocking probability ($P_b$), deadline miss probability ($P_d$), and average number of customers in the queue ($N_c$) across varying arrival rates ($\lambda$).

The simulation uses an event-driven approach with a priority queue to handle arrivals, departures, and deadlines efficiently. Analytical models derive steady-state probabilities using queueing theory formulas to validate the simulation results.

## Features
- **Simulation Models**: Event-driven simulation for exponential and fixed deadline distributions.
- **Analytical Models**: Closed-form calculations for $P_b$, $P_d$, and $N_c$.
- **Validation Artifacts**: Automatically generates Excel (`.xlsx`) reports comparing Simulation results against Analytical Theory to calculate Absolute and Relative Errors.
- **Configurable Parameters**: Arrival rate ($\lambda$), deadline parameter ($\theta$), service rate ($\mu$), queue capacity ($K$), and number of customers.
- **Specific Computations**: Outputs for $\theta = 5, 10, 15$ and specific $\lambda$ values.
- **Modular Structure**: Organized codebase separating logic, data, and documentation.

## Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/mm1k-queue-simulation.git](https://github.com/yourusername/mm1k-queue-simulation.git)
   cd mm1k-queue-simulation

2. Install dependencies:
```bash
pip install -r requirements.txt

```


*(Requires Python 3.8+, pandas, openpyxl, matplotlib, heapq)*

## Usage

Parameters like  and  are read from `data/parameters.conf` (format:  on line 1,  on line 2).

### Running Simulations

* For exponential deadlines:
```bash
python src/simulation/exponential.py

```


* For fixed deadlines:
```bash
python src/simulation/fixed.py

```



### Running Analytical Models

* Exponential:
```bash
python src/analytical/exponential.py

```


* Fixed:
```bash
python src/analytical/fixed.py

```



## Outputs & Results

The execution generates several types of output for analysis:

1. **Console Tables**: Real-time metrics printed to stdout for .
2. **Text Reports**: detailed logs saved to `data/simulation_results_*.txt`.
3. **Validation Spreadsheets**: Excel files containing side-by-side comparisons of Simulation vs. Analytic results, including error margins.
* `PS-K14-thetaExp.xlsx`
* `PS-K14-thetaFixed.xlsx`



### Sample Output (Exponential Deadline, )

| Lambda | Blocked Customers | Deadline Customers | Avg Customers in Queue |
| --- | --- | --- | --- |
| 1.0 | 0.00000000 | 0.12345678 | 2.34567890 |

