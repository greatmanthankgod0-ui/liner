def execute(observation):
    auth.evaluation.execute(observation)
    users.evaluation.execute(observation)
    products.evaluation.execute(observation)
    orders.evaluation.execute(observation)
    upload.evaluation.execute(observation)
    health.evaluation.execute(observation)
