def execute(observation):
    call.auth.observe(observation)
    call.users.observe(observation)
    call.products.observe(observation)
    call.orders.observe(observation)
    call.upload.observe(observation)
    call.health.observe(observation)
