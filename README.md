This project is a Monte Carlo simulation-based system developed to estimate the probability of loan approval using applicant details such as salary, loan amount, and age. It was created as part of a High Performance Computing (HPC) course to demonstrate how parallel computing can significantly improve performance for large-scale simulations.

The program introduces real-world uncertainty by applying random variations to the input values. Salary and loan amount are varied using a normal distribution with a 10% deviation, while age is also adjusted to simulate realistic fluctuations. A risk score is then calculated using the formula:

score = (income / loan) * 100

This score is further adjusted based on age conditions, where younger applicants (below 25) and older applicants (above 50) receive slight penalties. If the final score exceeds a defined threshold, the loan is considered approved for that simulation run.

To achieve accurate probability estimation, the simulation is repeated thousands or even millions of times. The approval probability is calculated as the percentage of successful approvals across all simulations.

A key highlight of this project is the comparison between sequential and parallel execution. In sequential mode, simulations run one after another, which can be slow for large inputs. In parallel mode, Python’s multiprocessing module is used to distribute the workload across multiple CPU cores, significantly reducing execution time and improving efficiency.

The program also measures performance metrics including total execution time for both approaches and calculates the speedup achieved through parallelization. This demonstrates the practical benefits of HPC in solving computationally intensive problems.

Technologies used in this project include Python, NumPy for numerical computations, and the multiprocessing library for parallel execution.

This project showcases the application of HPC concepts in finance, highlights the importance of simulation-based decision-making, and provides hands-on experience with performance optimization techniques.
