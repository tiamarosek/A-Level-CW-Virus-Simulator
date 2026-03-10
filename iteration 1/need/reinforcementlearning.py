import random

def init_q_table():
    """initialise q table"""

    #empty q table
    Q = {}

    for infection in range(3):      # low, medium, high
        for growth in range(3):     # decreasing, stable, increasing
            for days in range(6):   # days since lockdown (0–5+)

                Q[(infection, growth, days)] = [0, 0]
                # action 0 = no intervention
                # action 1 = lockdown

    return Q

def get_infection_state(infected, population):
    """discretise infection levels"""
    ratio = infected / max(population,1) # ensures no 0 error

    if ratio < 0.1:
        return 0      # low
    elif ratio < 0.3:
        return 1      # medium
    else:
        return 2      # high

def get_growth_state(growth):
    """discretise growth levels"""
    if growth < -0.05:
        return 0      # decreasing
    elif growth < 0.05:
        return 1      # stable
    else:
        return 2      # increasing

def get_state(infected, population, growth, days_since_lockdown):
    """turn raw result data into states for agent"""
    infection_state = get_infection_state(infected, population)
    growth_state = get_growth_state(growth)

    days_state = min(days_since_lockdown, 5)

    return (infection_state, growth_state, days_state)


def choose_action(Q, state, epsilon):
    """use epsilon greedy to derive best action
    explores or exploits based on random
    """
    if random.random() < epsilon:
        return random.choice([0,1]) #explore options (don't pick yet)

    return Q[state].index(max(Q[state])) #exploit options (pick w/ highest reward)

def calculate_reward(infected, intervention_cost):
    """reward function. aim to minimise infections levels and cost"""
    #weight infection and cost differently
    infection_penalty = infected * -1 #Lower infections = higher reward.
    cost_penalty = intervention_cost * -0.1

    reward = infection_penalty + cost_penalty

    return reward

# core eqn: Q(s,a) ← Q(s,a) + α [ R + γ max Q(s',a') − Q(s,a) ]

def update_q(Q, state, action, reward, next_state, alpha, gamma):
    """update q table
    alpha = learning rate
    gamma = discount factor
    """
    best_future = max(Q[next_state])

    Q[state][action] = Q[state][action] + alpha * (
        reward + gamma * best_future - Q[state][action]
    )

# def train_agent(Q, episodes, alpha, gamma):
#     """agent learns by running many simulations"""
#     for episode in range(episodes):
#
#         infected, population, growth, days_since_lockdown = reset_simulation()
#         state = get_state(infected, population, growth, days_since_lockdown)
#
#         for step in range(100):
#
#             action = choose_action(Q, state, epsilon=0.1)
#
#             next_state, infected, cost = simulate_step(action)
#
#             reward = calculate_reward(infected, cost)
#
#             update_q(Q, state, action, reward, next_state, alpha, gamma)
#
#             state = next_state

def derive_policy(Q):
    """optimal policy"""
    policy = {}

    for state in Q:

        policy[state] = Q[state].index(max(Q[state]))

    return policy