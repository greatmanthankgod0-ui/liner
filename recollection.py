def execute(observation):
    auth.recollection.execute(observation)
    users.recollection.execute(observation)
    products.recollection.execute(observation)
    orders.recollection.execute(observation)
    upload.recollection.execute(observation)
    health.recollection.execute(observation)
