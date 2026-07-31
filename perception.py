def execute(observation):
    call.auth.perception.execute(observation)
    call.users.perception.execute(observation)
    call.products.perception.execute(observation)
    call.orders.perception.execute(observation)
    call.upload.perception.execute(observation)
    call.health.perception.execute(observation)
