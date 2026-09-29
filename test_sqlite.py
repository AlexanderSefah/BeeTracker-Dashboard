from datetime import datetime, timezone

from sqlalchemy import insert, select

from sqlite_database import (
    engine,
    bees,
    bee_frame_observation,
)


# Insert one fake observation.
# Notice: we are NOT manually creating Bee 7 first.
with engine.begin() as connection:
    connection.execute(
        insert(bee_frame_observation),
        {
            "bee_id": 7,
            "frame": 100,
            "time_stamp": datetime.now(timezone.utc),
            "x_coord": 500.0,
            "y_coord": 300.0,
            "speed": 0.012,
        },
    )


# Read it back
with engine.connect() as connection:
    bee_rows = connection.execute(
        select(bees)
    ).all()

    observation_rows = connection.execute(
        select(bee_frame_observation)
    ).all()


print("Bees:")
for row in bee_rows:
    print(row)

print("\nObservations:")
for row in observation_rows:
    print(row)