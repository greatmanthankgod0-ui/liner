def execute(observation):
    auth.initial_response.execute(observation)
    users.initial_response.execute(observation)
    products.initial_response.execute(observation)
    orders.initial_response.execute(observation)
    upload.initial_response.execute(observation)
    health.initial_response.execute(observation)
