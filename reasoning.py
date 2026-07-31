def execute(observation):
    auth.reasoning.execute(observation)
    users.reasoning.execute(observation)
    products.reasoning.execute(observation)
    orders.reasoning.execute(observation)
    upload.reasoning.execute(observation)
    health.reasoning.execute(observation)
