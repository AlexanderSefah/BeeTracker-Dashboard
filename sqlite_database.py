"""
Schema:

CREATE TABLE bees (
    bee_id INTEGER PRIMARY KEY
);

CREATE TABLE bee_frame_observation (
    observation_id BIGINT PRIMARY KEY,
    bee_id INTEGER NOT NULL REFERENCES bees(bee_id),
    frame INTEGER NOT NULL,
    time_stamp TIMESTAMPTZ NOT NULL,
    date DATE GENERATED ALWAYS AS ((time_stamp AT TIME ZONE 'UTC')::date) STORED,
    x_coord DOUBLE PRECISION,
    y_coord DOUBLE PRECISION,
    speed DOUBLE PRECISION
);

CREATE INDEX idx_bfo_timestamp
ON bee_frame_observation(time_stamp);

CREATE INDEX idx_bfo_bee_timestamp
ON bee_frame_observation(bee_id, time_stamp);

CREATE TABLE bees_summary_per_minute (
    bee_id INTEGER NOT NULL REFERENCES bees(bee_id),
    minute_bucket TIMESTAMPTZ NOT NULL,
    PRIMARY KEY (bee_id, minute_bucket),
    avg_speed DOUBLE PRECISION,
    mean_huddling DOUBLE PRECISION
);

CREATE TABLE environment_summary_per_minute (
    minute_bucket TIMESTAMPTZ PRIMARY KEY,
    avg_temp DOUBLE PRECISION,
    avg_humidity DOUBLE PRECISION
);

CREATE TABLE colony_summary_hourly (
    hour_bucket TIMESTAMPTZ PRIMARY KEY,
    avg_colony_speed DOUBLE PRECISION,
    total_huddle_clusters INTEGER,
    avg_cluster_size DOUBLE PRECISION
);
"""


from pathlib import Path

from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    BigInteger,
    Float,
    DateTime,
    Date,
    ForeignKey,
    Index,
    Computed,
    event,
)


# ---------------------------------------------------------
# Database location
# ---------------------------------------------------------

DB_PATH = Path(__file__).with_name("bee_tracker.db")

engine = create_engine(
    f"sqlite:///{DB_PATH}"
)


# ---------------------------------------------------------
# Enable SQLite foreign-key enforcement
# ---------------------------------------------------------

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


metadata = MetaData()


# ---------------------------------------------------------
# bees
# ---------------------------------------------------------

bees = Table(
    "bees",
    metadata,

    Column(
        "bee_id",
        Integer,
        primary_key=True,
    ),
)


# ---------------------------------------------------------
# bee_frame_observation
# ---------------------------------------------------------

bee_frame_observation = Table(
    "bee_frame_observation",
    metadata,

    # SQLite needs INTEGER PRIMARY KEY for automatic ID generation.
    # This still represents the PostgreSQL BIGINT conceptually.
    Column(
        "observation_id",
        BigInteger().with_variant(Integer, "sqlite"),
        primary_key=True,
        autoincrement=True,
    ),

    Column(
        "bee_id",
        Integer,
        ForeignKey("bees.bee_id"),
        nullable=False,
    ),

    Column(
        "frame",
        Integer,
        nullable=False,
    ),

    Column(
        "time_stamp",
        DateTime(timezone=True),
        nullable=False,
    ),

    # SQLite equivalent of:
    # (time_stamp AT TIME ZONE 'UTC')::date
    Column(
        "date",
        Date,
        Computed("date(time_stamp)", persisted=True),
    ),

    Column(
        "x_coord",
        Float,
    ),

    Column(
        "y_coord",
        Float,
    ),

    Column(
        "speed",
        Float,
    ),
)


# Index:
# CREATE INDEX idx_bfo_timestamp
# ON bee_frame_observation(time_stamp);

Index(
    "idx_bfo_timestamp",
    bee_frame_observation.c.time_stamp,
)


# Index:
# CREATE INDEX idx_bfo_bee_timestamp
# ON bee_frame_observation(bee_id, time_stamp);

Index(
    "idx_bfo_bee_timestamp",
    bee_frame_observation.c.bee_id,
    bee_frame_observation.c.time_stamp,
)


# ---------------------------------------------------------
# bees_summary_per_minute
# ---------------------------------------------------------

bees_summary_per_minute = Table(
    "bees_summary_per_minute",
    metadata,

    Column(
        "bee_id",
        Integer,
        ForeignKey("bees.bee_id"),
        primary_key=True,
    ),

    Column(
        "minute_bucket",
        DateTime(timezone=True),
        primary_key=True,
    ),

    Column(
        "avg_speed",
        Float,
    ),

    Column(
        "mean_huddling",
        Float,
    ),
)


# ---------------------------------------------------------
# environment_summary_per_minute
# ---------------------------------------------------------

environment_summary_per_minute = Table(
    "environment_summary_per_minute",
    metadata,

    Column(
        "minute_bucket",
        DateTime(timezone=True),
        primary_key=True,
    ),

    Column(
        "avg_temp",
        Float,
    ),

    Column(
        "avg_humidity",
        Float,
    ),
)


# ---------------------------------------------------------
# colony_summary_hourly
# ---------------------------------------------------------

colony_summary_hourly = Table(
    "colony_summary_hourly",
    metadata,

    Column(
        "hour_bucket",
        DateTime(timezone=True),
        primary_key=True,
    ),

    Column(
        "avg_colony_speed",
        Float,
    ),

    Column(
        "total_huddle_clusters",
        Integer,
    ),

    Column(
        "avg_cluster_size",
        Float,
    ),
)


# ---------------------------------------------------------
# Create database
# ---------------------------------------------------------

def create_database():
    metadata.create_all(engine)

    # Automatically create a bee row whenever a new bee_id
    # appears in bee_frame_observation.
    with engine.begin() as connection:
        connection.exec_driver_sql("""
            CREATE TRIGGER IF NOT EXISTS create_bee_before_observation
            BEFORE INSERT ON bee_frame_observation
            FOR EACH ROW
            BEGIN
                INSERT OR IGNORE INTO bees (bee_id)
                VALUES (NEW.bee_id);
            END;
        """)

    print("Database created successfully.")
    print(f"Location: {DB_PATH}")


if __name__ == "__main__":
    create_database()